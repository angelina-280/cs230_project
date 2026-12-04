"""
Download CESMD building records, parse CGS/CSMIP V2 data, and compile
ground-motion / instrumented-interval drift samples.

Dependencies:
    pip install requests beautifulsoup4 pandas openpyxl numpy

Workflow:
    python build_cesmd_dataset.py discover
    # Review download_sources.csv: earthquake event_id and verified=yes.

    python build_cesmd_dataset.py inventory
    # Review sensor_map.csv: elevations, axes, signs, stacks, usage.

    python build_cesmd_dataset.py build

Important:
- Buildings with blank Story Heights - ft are excluded before downloads.
- Only corrected V2-format records are parsed.
- Peak drift uses simultaneous displacement differences, not peak differences.
- Sensor elevations and compatibility require review.
- struct is a dictionary of workbook fields, NOT Guan's encoded feature vector.
"""

import argparse
import hashlib
import io
import json
import pickle
import random
import re
import time
import zipfile
from datetime import datetime
from pathlib import Path
from urllib.parse import (
    parse_qs, urldefrag, urljoin, urlparse, parse_qsl, urlencode
)

import numpy as np
import pandas as pd
from bs4 import BeautifulSoup

import common


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data" / "processed" / "CESMD"
RAW = ROOT / "data" / "raw" / "CESMD"
SOURCES = ROOT / "download_sources.csv"
MAP = ROOT / "sensor_map.csv"

NUMBER = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[EeDd][+-]?\d+)?"

SOURCE_COLS = [
    "identifier", "station_id", "event_id",
    "url", "local_path", "verified",
]

MAP_COLS = [
    "identifier", "channel", "location",
    "elevation_ft", "axis", "sign", "stack",
    "use_for_drift", "ground_input", "verified",
]

STRUCT_COLS = [
    "Material",
    "Story Heights - ft",
    "Bay Size (x) - ft",
    "Bay Size (y) - ft",
    "Number of Bays (x)",
    "Number of Bays (y)",
    "Roof Dead Load - psf",
    "Floor Dead Load - psf",
    "Type of LFRS",
]


def yes(value):
    return str(value).strip().lower() in {"yes", "true", "1", "y"}


def clean(value):
    return "" if pd.isna(value) else str(value).strip()


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()[:16]


def read_csv(path, columns):
    if path.exists():
        return pd.read_csv(path, dtype=str, keep_default_na=False)
    return pd.DataFrame(columns=columns)


def eligible_buildings(path, sheet):
    """Filter before any station or motion downloads."""
    df = pd.read_excel(path, sheet_name=sheet, dtype=object)

    required = {"Identifier", "Story Heights - ft"}
    if not required.issubset(df.columns):
        raise ValueError(f"Workbook must contain: {sorted(required)}")

    heights = df["Story Heights - ft"].map(clean)
    skipped = df[heights.eq("")].copy()

    OUT.mkdir(parents=True, exist_ok=True)
    skipped.to_csv(OUT / "skipped_blank_story_heights.csv", index=False)

    df = df[heights.ne("")].copy()
    df["Identifier"] = df["Identifier"].map(clean)

    if df["Identifier"].duplicated().any():
        raise ValueError("Duplicate building Identifiers in workbook")

    return df.set_index("Identifier", drop=False)


def station_for(identifier, row):
    """Return the mapped CESMD ID, never infer it from the SMC number."""
    station = clean(row.get("Original station ID", "")).upper()

    if not re.fullmatch(r"[A-Z]+\d+", station):
        raise ValueError(
            f"{identifier}: missing or invalid Original station ID"
        )

    return station


def cesmd_event_selections(html, page_url, station_id):
    """
    Find event/station selections such as:
        SouthNapa_24Aug2014_72282711/CE58390
    """
    soup = BeautifulSoup(html, "html.parser")
    selections = set()

    def add(value):
        value = str(value).strip()
        if "/" not in value:
            return

        event, station = value.rsplit("/", 1)
        if (
            event
            and station.upper() == station_id.upper()
            and not event.lower().endswith(".zip")
        ):
            selections.add(f"{event}/{station}")

    for control in soup.select("input[name]"):
        if control.get("type", "").lower() == "checkbox":
            add(control["name"])

    for anchor in soup.select("a[href]"):
        linked = urljoin(page_url, anchor["href"])
        if urlparse(linked).path.lower().endswith("/selectpage.pl"):
            for key, value in parse_qsl(
                urlparse(linked).query, keep_blank_values=True
            ):
                if value.lower() == "on":
                    add(key)

    return sorted(selections)


def cesmd_processed_downloads(html, page_url, station_id):
    """
    Find the processed package's actual login/download entry point.

    Supports CESMD's:
        onclick="url_login('login_DM1.pl?...p.zip=on')"

    Returns stable login/download URLs, not temporary generated ZIP links.
    """
    soup = BeautifulSoup(html, "html.parser")
    candidates = []

    for anchor in soup.select("a[href]"):
        candidates.append(urljoin(page_url, anchor["href"]))

    for element in soup.select("[onclick]"):
        onclick = element.get("onclick", "")

        for match in re.finditer(
            r"""(?:url_login|url|window\.open)\s*\(\s*(['"])(.*?)\1""",
            onclick,
            flags=re.I,
        ):
            candidates.append(urljoin(page_url, match.group(2)))

    results = []

    for candidate in dict.fromkeys(candidates):
        parsed = urlparse(candidate)

        if parsed.hostname != urlparse(common.BASE).hostname:
            continue

        if not parsed.path.lower().endswith(
            ("/login_dm1.pl", "/download_zip.pl")
        ):
            continue

        pairs = parse_qsl(parsed.query, keep_blank_values=True)

        if any(
            key.lower().endswith(f"/{station_id.lower()}p.zip")
            and value.lower() == "on"
            for key, value in pairs
        ):
            results.append(candidate)

    return results

def follow_processed_selection(html, page_url):
    """
    Follow CESMD's JavaScript Processed Data radio option using HTTP.
    Returns the processed-selection HTML and its URL.
    """
    soup = BeautifulSoup(html, "html.parser")
    candidates = []

    # CESMD uses onclick="url('selectpage.pl?...&Processed=on')".
    for element in soup.select("[onclick]"):
        onclick = element.get("onclick", "")

        match = re.search(
            r"""\burl\s*\(\s*(['"])(.*?)\1\s*\)""",
            onclick,
            flags=re.I,
        )
        if match:
            candidates.append(urljoin(page_url, match.group(2)))

    # Also support ordinary links if CESMD uses them on another page.
    for anchor in soup.select("a[href]"):
        candidates.append(urljoin(page_url, anchor["href"]))

    for candidate in dict.fromkeys(candidates):
        parsed = urlparse(candidate)

        # Follow only CESMD's selection handler.
        if (
            parsed.hostname != urlparse(common.BASE).hostname
            or not parsed.path.lower().endswith("/selectpage.pl")
        ):
            continue

        query = parse_qsl(parsed.query, keep_blank_values=True)
        processed = any(
            key.lower() == "processed"
            and value.lower() == "on"
            for key, value in query
        )

        if processed:
            print(
                "    Following Processed Data selection...",
                flush=True,
            )
            return common.fetch(candidate), candidate

    # The page may already contain package controls.
    return html, page_url

def discover(buildings, max_pages):
    """
    Automatically discover CESMD processed-package download URLs.

    The generated source rows are immediately eligible for inventory().
    No manual package download or source-verification step is required.
    """
    existing = read_csv(SOURCES, SOURCE_COLS)
    rows = existing.to_dict("records")
    issues = []

    diagnostics = OUT / "discovery_html"
    diagnostics.mkdir(parents=True, exist_ok=True)

    for identifier, building in buildings.iterrows():
        station = station_for(identifier, building)

        # Preserve support for an existing explicit station association.
        if not station:
            previous = existing[
                existing["identifier"].eq(identifier)
            ]
            if not previous.empty:
                station = clean(previous.iloc[0]["station_id"])

        # The supplied scraper's fallback identifier can be the bare
        # station number. Do NOT assume its network is CE.
        if not station:
            issues.append({
                "identifier": identifier,
                "issue": (
                    "Cannot resolve network-prefixed CESMD station ID. "
                    "Retain the original station URL or station ID in the "
                    "building workbook."
                ),
            })
            print(f"{identifier}: unresolved station ID")
            continue

        match = re.fullmatch(r"([A-Za-z]+)(\d+)", station)
        if not match:
            issues.append({
                "identifier": identifier,
                "issue": f"Invalid station ID: {station}",
            })
            continue

        network, station_number = match.groups()
        print(f"\n{identifier}: finding events for {station}")

        try:
            # Search recordings for this station, using common.py's
            # existing CESMD search configuration.
            params = dict(common.SEARCH_PARAMS)
            params.update({
                "network": network,
                "sta_number": station_number,
                "type": "Any",
            })

            search_url = (
                common.SEARCH_URL + "?" + urlencode(params)
            )
            html = common.fetch(search_url)
            (diagnostics / f"{station}_events.html").write_text(
                html, encoding="utf-8"
            )

            selections = cesmd_event_selections(
                html, search_url, station
            )

            # Follow result pagination links if present.
            soup = BeautifulSoup(html, "html.parser")
            pagination = []
            for anchor in soup.select("a[href]"):
                linked = urljoin(search_url, anchor["href"])
                label = anchor.get_text(" ", strip=True).lower()
                parsed = urlparse(linked)

                if (
                    parsed.hostname == urlparse(common.BASE).hostname
                    and parsed.path == urlparse(search_url).path
                    and (
                        label.isdigit()
                        or label in {"next", "next >", ">", ">>"}
                    )
                ):
                    pagination.append(linked)

            for index, linked in enumerate(
                list(dict.fromkeys(pagination))[:max_pages - 1], start=1
            ):
                extra = common.fetch(linked)
                (diagnostics / f"{station}_events_{index}.html").write_text(
                    extra, encoding="utf-8"
                )
                selections.extend(
                    cesmd_event_selections(extra, linked, station)
                )

            selections = sorted(set(selections))
            print(f"  Found {len(selections)} event/station selections")

            if not selections:
                issues.append({
                    "identifier": identifier,
                    "issue": (
                        "No event/station selections found. "
                        f"Inspect discovery_html/{station}_events.html"
                    ),
                })
                continue

            for selection in selections:
                event = selection.rsplit("/", 1)[0]
                select_url = (
                    common.BASE
                    + "/cgi-bin/CESMD/selectpage.pl?"
                    + urlencode({selection: "on"})
                )

                try:
                    selected_html = common.fetch(select_url)

                    # Save the initial page for troubleshooting.
                    initial_name = f"{station}_{digest(selection)}_initial.html"
                    (diagnostics / initial_name).write_text(
                        selected_html, encoding="utf-8"
                    )

                    # Explicitly follow the Processed Data radio-button navigation.
                    processed_html, processed_url = follow_processed_selection(
                        selected_html, select_url
                    )

                    saved_name = f"{station}_{digest(selection)}_select.html"
                    (diagnostics / saved_name).write_text(
                        processed_html, encoding="utf-8"
                    )

                    # Find ZIP controls on the processed page, not the initial choice page.
                    urls = cesmd_processed_downloads(
                        processed_html, processed_url, station
                    )

                    if not urls:
                        issues.append({
                            "identifier": identifier,
                            "event_id": event,
                            "issue": (
                                "Processed ZIP selection not found. "
                                f"Inspect discovery_html/{saved_name}"
                            ),
                        })
                        print(f"  {event}: no processed-package selection")
                        continue

                    for url in urls:
                        # Replace an earlier row for the same download.
                        rows = [
                            row for row in rows
                            if not (
                                row["identifier"] == identifier
                                and row["url"] == url
                            )
                        ]
                        rows.append({
                            "identifier": identifier,
                            "station_id": station,
                            # Same event-folder key across stations.
                            "event_id": event.lower(),
                            "url": url,
                            "local_path": "",
                            # Eligible automatically: no manual gate.
                            "verified": "yes",
                        })

                    print(f"  {event}: {len(urls)} processed download(s)")

                except Exception as exc:
                    issues.append({
                        "identifier": identifier,
                        "event_id": event,
                        "issue": str(exc),
                    })
                    print(f"  {event}: {exc}")

        except Exception as exc:
            issues.append({
                "identifier": identifier,
                "issue": str(exc),
            })
            print(f"  ERROR: {exc}")

        # Save progress after each building.
        pd.DataFrame(rows, columns=SOURCE_COLS).to_csv(
            SOURCES, index=False
        )

    pd.DataFrame(rows, columns=SOURCE_COLS).to_csv(
        SOURCES, index=False
    )
    pd.DataFrame(
        issues, columns=["identifier", "event_id", "issue"]
    ).to_csv(OUT / "discovery_issues.csv", index=False)

    eligible_ids = set(buildings.index)
    ready = sum(
        row["identifier"] in eligible_ids
        and yes(row["verified"])
        and bool(clean(row["event_id"]))
        and bool(clean(row["url"]) or clean(row["local_path"]))
        for row in rows
    )

    print(f"\nDiscovery complete: {ready} eligible source rows.")
    print("Run inventory to download and parse the packages.")


CESMD_EMAIL = "valhope@stanford.edu"


def _cesmd_safe_url(base_url, target):
    """Resolve navigation only within the configured CESMD host."""
    url = urljoin(base_url, target)
    parsed = urlparse(url)

    if (
        parsed.scheme not in {"http", "https"}
        or parsed.hostname != urlparse(common.BASE).hostname
    ):
        raise ValueError(f"Unexpected CESMD navigation URL: {url}")

    return url


def _cesmd_request(method, url, data=None):
    """
    Make a live request using common.py's session.

    Do not use common.fetch(): cached HTML cannot recreate login cookies
    or generate a fresh temporary download.
    """
    method = method.upper()
    print(f"    {method} {url}", flush=True)

    try:
        if method == "POST":
            response = common._session.post(
                url,
                data=data or [],
                timeout=120,
            )
        elif method == "GET":
            response = common._session.get(
                url,
                params=data or None,
                timeout=120,
            )
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")

        response.raise_for_status()

        # Check the final URL after HTTP redirects, too.
        _cesmd_safe_url(url, response.url)
        return response
    finally:
        time.sleep(common.DELAY_SECONDS)


def _cesmd_form_request(form, page_url, login=False):
    """
    Build a request from actual HTML form fields.

    Preserves hidden fields and checked controls. Supplies the authorized
    email address only when submitting the email-login form.
    """
    action = form.get("action") or page_url
    url = _cesmd_safe_url(page_url, action)
    method = form.get("method", "get").upper()

    payload = []
    submit_added = False

    for control in form.select("input[name]"):
        if control.has_attr("disabled"):
            continue

        name = control["name"]
        kind = control.get("type", "text").lower()

        if kind in {"button", "reset", "file", "image"}:
            continue

        if kind in {"checkbox", "radio"} and not control.has_attr("checked"):
            continue

        if kind == "submit":
            if submit_added:
                continue
            submit_added = True

        value = control.get("value", "")

        if login and name.lower() == "email":
            value = CESMD_EMAIL

        payload.append((name, value))

    for select in form.select("select[name]"):
        if select.has_attr("disabled"):
            continue

        options = select.find_all("option")
        selected = [
            option for option in options
            if option.has_attr("selected")
        ]

        if not selected and options and not select.has_attr("multiple"):
            selected = options[:1]

        for option in selected:
            payload.append((
                select["name"],
                option.get("value", option.get_text()),
            ))

    # HTML GET forms submit their fields as the query string.
    # Preserve existing query parameters as well: CESMD uses the
    # action URL's query to identify the selected package.
    if method == "GET":
        parsed = urlparse(url)
        pairs = parse_qsl(parsed.query, keep_blank_values=True)
        pairs.extend(payload)
        url = parsed._replace(query=urlencode(pairs)).geturl()
        payload = None

    return method, url, payload


def _cesmd_navigation_urls(soup, page_url):
    """Extract links and common JavaScript navigation destinations."""
    candidates = []

    for anchor in soup.select("a[href]"):
        candidates.append(anchor["href"])

    for element in soup.select("[onclick], [onchange], [onload]"):
        for attribute in ("onclick", "onchange", "onload"):
            script = element.get(attribute, "")

            # url(...), url_login(...), window.open(...), location.assign(...)
            for match in re.finditer(
                r"""(?:url_login|url|window\.open|"""
                r"""(?:window\.)?location\.(?:assign|replace))"""
                r"""\s*\(\s*(['"])(.*?)\1""",
                script,
                flags=re.I,
            ):
                candidates.append(match.group(2))

            # location='...', location.href='...', window.location='...'
            for match in re.finditer(
                r"""(?:window\.|document\.)?location(?:\.href)?"""
                r"""\s*=\s*(['"])(.*?)\1""",
                script,
                flags=re.I,
            ):
                candidates.append(match.group(2))

    urls = []
    for candidate in candidates:
        if not candidate or candidate.startswith(
            ("#", "javascript:", "mailto:")
        ):
            continue

        try:
            urls.append(_cesmd_safe_url(page_url, candidate))
        except ValueError:
            continue

    return list(dict.fromkeys(urls))


def package_path(source):
    """
    Download a CESMD processed package automatically.

    Handles:
        login_DM1.pl
        -> POST email
        -> login-success navigation
        -> download_zip.pl
        -> generated /tmp/...zip link
        -> ZIP bytes

    All web steps use the same live requests.Session.
    """
    local = clean(source["local_path"])

    # Retain optional local-file support, but it is not required.
    if local:
        path = Path(local).expanduser()
        if not path.is_absolute():
            path = ROOT / path

        if not path.is_file():
            raise FileNotFoundError(path)
        return path

    entry_url = clean(source["url"])
    if not entry_url:
        raise ValueError("Source has no download entry URL")

    entry_url = _cesmd_safe_url(common.BASE, entry_url)

    RAW.mkdir(parents=True, exist_ok=True)
    diagnostics = OUT / "download_responses"
    diagnostics.mkdir(parents=True, exist_ok=True)

    cache_key = digest(entry_url)
    path = RAW / f"{cache_key}.bin"

    if path.exists():
        existing = path.read_bytes()
        if zipfile.is_zipfile(io.BytesIO(existing)):
            print(f"    Using cached ZIP: {path.name}", flush=True)
            return path

        # Remove invalid HTML cached by an earlier implementation.
        print(
            f"    Removing invalid cached package: {path.name}",
            flush=True,
        )
        path.unlink()

    method, url, data = "GET", entry_url, None
    visited = set()

    for step in range(1, 13):
        request_key = (
            method,
            url,
            tuple(data or []),
        )

        if request_key in visited:
            raise ValueError(
                "CESMD download navigation repeated a request. "
                "Login may not have succeeded. Inspect "
                f"{diagnostics / (cache_key + '_*.html')}"
            )

        visited.add(request_key)
        response = _cesmd_request(method, url, data)
        payload = response.content

        if zipfile.is_zipfile(io.BytesIO(payload)):
            temporary = path.with_suffix(".part")
            temporary.write_bytes(payload)
            temporary.replace(path)

            print(
                f"    Saved ZIP: {path} ({len(payload):,} bytes)",
                flush=True,
            )
            return path

        response.encoding = response.apparent_encoding
        html = response.text
        page_url = response.url

        saved = diagnostics / f"{cache_key}_{step:02d}.html"
        saved.write_text(html, encoding="utf-8")

        soup = BeautifulSoup(html, "html.parser")

        # 1. Submit the email-login form.
        login_form = next(
            (
                form
                for form in soup.find_all("form")
                if any(
                    control.get("name", "").lower() == "email"
                    for control in form.select("input[name]")
                )
            ),
            None,
        )

        if login_form is not None:
            print("    Submitting CESMD email login...", flush=True)
            method, url, data = _cesmd_form_request(
                login_form, page_url, login=True
            )
            continue

        navigation = _cesmd_navigation_urls(soup, page_url)

        # 2. Follow the final generated ZIP link.
        zip_urls = [
            candidate
            for candidate in navigation
            if urlparse(candidate).path.lower().endswith(".zip")
        ]

        if len(zip_urls) == 1:
            print("    Following generated ZIP link...", flush=True)
            method, url, data = "GET", zip_urls[0], None
            continue

        if len(zip_urls) > 1:
            raise ValueError(
                f"Multiple ZIP links found; refusing to guess. See {saved}"
            )

        # 3. Follow Proceed / Go to download page JavaScript or links.
        handler_urls = [
            candidate
            for candidate in navigation
            if urlparse(candidate).path.lower().endswith(
                ("/download_zip.pl", "/login_dm1.pl")
            )
            and candidate != page_url
        ]

        # Prefer the download handler over another login link.
        handler_urls.sort(
            key=lambda candidate: (
                not urlparse(candidate).path.lower().endswith(
                    "/download_zip.pl"
                )
            )
        )

        if handler_urls:
            method, url, data = "GET", handler_urls[0], None
            continue

        # 4. Handle a success page whose navigation is an HTML form.
        download_form = None

        for form in soup.find_all("form"):
            action = urljoin(
                page_url, form.get("action") or page_url
            )
            action_path = urlparse(action).path.lower()

            controls = " ".join(
                control.get("value", "")
                + " "
                + control.get_text(" ", strip=True)
                for control in form.select(
                    'input[type="submit"], button'
                )
            ).lower()

            if (
                action_path.endswith("/download_zip.pl")
                or "go to download" in controls
                or "proceed to download" in controls
            ):
                download_form = form
                break

        if download_form is not None:
            method, url, data = _cesmd_form_request(
                download_form, page_url
            )
            continue

        raise ValueError(
            "No recognized next step on CESMD download page. "
            f"URL: {page_url}. Saved HTML: {saved}"
        )

    raise ValueError(
        "CESMD exceeded 12 download-navigation steps. "
        f"Inspect saved pages in {diagnostics}"
    )


def text_members(path):
    """
    Read V2 text files from downloaded packages, including nested ZIPs.

    Archives are opened in memory, not extracted to disk.
    Recognizes V2 files by their contents as well as their filenames.
    """
    max_depth = 5
    max_member_bytes = 100_000_000
    max_total_bytes = 1_000_000_000

    total_bytes = 0

    def walk(payload, name, depth):
        nonlocal total_bytes

        if zipfile.is_zipfile(io.BytesIO(payload)):
            if depth >= max_depth:
                raise ValueError(
                    f"Archive nesting exceeds {max_depth} levels: {name}"
                )

            with zipfile.ZipFile(io.BytesIO(payload)) as archive:
                for info in archive.infolist():
                    if info.is_dir():
                        continue

                    if info.file_size > max_member_bytes:
                        raise ValueError(
                            f"Archive member exceeds size limit: "
                            f"{name}!{info.filename}"
                        )

                    total_bytes += info.file_size
                    if total_bytes > max_total_bytes:
                        raise ValueError(
                            f"Package exceeds decompression size limit: {path}"
                        )

                    member_name = f"{name}!{info.filename}"
                    member_bytes = archive.read(info)

                    yield from walk(
                        member_bytes,
                        member_name,
                        depth + 1,
                    )
            return

        # Some CGS V2 channel files have numeric extensions rather than .V2.
        text = payload.decode("ascii", errors="replace")

        has_acceleration = re.search(
            r"\bpoints of\s+accel\s+data\b", text, re.I
        )
        has_displacement = re.search(
            r"\bpoints of\s+displ\s+data\b", text, re.I
        )
        # Added to handle differences in data types between different buildings, depending on origin
        if name.lower().endswith(".smc"):
            yield name, text
        elif has_acceleration and has_displacement:
            yield name, text

    yield from walk(path.read_bytes(), path.name, 0)

BLOCK = re.compile(
    rf"^\s*(\d+)\s+points of\s+(accel|veloc|displ)\s+data"
    rf"\s+equally spaced at\s+({NUMBER})\s+sec,\s+in\s+"
    rf"(.+?)\s*\((\d+)[fFeE](\d+)\.\d+\)\s*$",
    re.I | re.M,
)


def parse_v2(text):
    """Parse one or more channel records in the supplied CGS V2 layout."""
    for record in re.split(
        r"/&[^\n]*End of data for channel[^\n]*", text, flags=re.I
    ):
        if not record.strip():
            continue

        channel = re.search(
            r"Chan\s+(\d+):\s*(.*?)\s+Location:\s*([^\r\n]+)",
            record, re.I,
        )
        blocks = list(BLOCK.finditer(record))
        if not channel or not blocks:
            continue

        arrays, intervals = {}, {}
        for block in blocks:
            n = int(block.group(1))
            kind = block.group(2).lower()
            dt = float(block.group(3))
            # V2 headers often end units with punctuation:
            # "cm/sec2.", "cm/sec.", and "cm."
            unit = block.group(4).strip().lower().rstrip(".").strip()
            width = int(block.group(6))

            expected = {
                "accel": {"cm/sec2", "cm/sec/sec", "cm/sec^2"},
                "veloc": {"cm/sec"},
                "displ": {"cm"},
            }
            if unit not in expected[kind]:
                raise ValueError(f"Unsupported {kind} unit: {unit}")
            if not np.isfinite(dt) or dt <= 0:
                raise ValueError("Invalid sampling interval")

            values = []
            for line in record[block.end():].splitlines():
                if not line.strip():
                    continue
                if len(values) >= n:
                    break

                # Fixed-width parsing handles adjacent negative numbers.
                fields = [
                    line[i:i + width].strip()
                    for i in range(0, len(line), width)
                ]
                for field in fields:
                    if not field:
                        continue
                    if not re.fullmatch(NUMBER, field):
                        raise ValueError(
                            f"Malformed/truncated {kind} data near {field!r}"
                        )
                    values.append(float(field.replace("D", "E").replace("d", "e")))

            if len(values) != n:
                raise ValueError(f"{kind}: expected {n}, found {len(values)}")
            array = np.asarray(values, dtype=np.float64)
            if not np.isfinite(array).all():
                raise ValueError("Nonfinite time-history values")
            arrays[kind], intervals[kind] = array, dt

        if not {"accel", "displ"}.issubset(arrays):
            raise ValueError("V2 record lacks acceleration or displacement")

        if (
            len(arrays["accel"]) != len(arrays["displ"])
            or not np.isclose(intervals["accel"], intervals["displ"])
        ):
            raise ValueError("Acceleration/displacement grids differ")

        start = re.search(
            r"Start time:\s*"
            r"(\d{1,2}/\d{1,2}/(?:\d{4}|\d{2})),\s*"
            r"(\d{1,2}:\d{2}(?::\d{2}(?:\.\d+)?)?)\s+"
            r"(UTC|GMT)\b",
            record,
            re.I,
        )

        if not start:
            raise ValueError(
                "Unsupported or missing UTC/GMT start timestamp"
            )

        date_text = start.group(1)
        time_text = start.group(2)

        year_format = (
            "%Y" if len(date_text.rsplit("/", 1)[1]) == 4 else "%y"
        )

        if time_text.count(":") == 1:
            time_format = "%H:%M"
        elif "." in time_text:
            time_format = "%H:%M:%S.%f"
        else:
            time_format = "%H:%M:%S"

        start_utc = datetime.strptime(
            f"{date_text} {time_text}",
            f"%m/%d/{year_format} {time_format}",
        ).isoformat()

        peak = re.search(
            rf"Peak displacement\s*=\s*({NUMBER})\s+cm",
            record, re.I,
        )
        index = int(np.argmax(np.abs(arrays["displ"])))

        yield {
            "channel": str(int(channel.group(1))),
            "orientation": channel.group(2).strip(),
            "location": channel.group(3).strip(),
            "start_utc": start_utc,
            "dt": intervals["displ"],
            "n": len(arrays["displ"]),
            "peak_displacement_cm": float(arrays["displ"][index]),
            "max_abs_displacement_cm": float(abs(arrays["displ"][index])),
            "peak_time_from_start_s": index * intervals["displ"],
            "header_peak_displacement_cm": (
                float(peak.group(1)) if peak else None
            ),
            "accel": arrays["accel"],
            "displ": arrays["displ"],
        }

def read_usgs_smc_samples(member, text):
    """
    Read the USGS SMC layout shown in the supplied NP example.

    Returns:
        values, dt, start_utc

    Rejects unsupported layouts rather than guessing.
    """
    from obspy import UTCDateTime

    lines = text.splitlines()

    if len(lines) < 27:
        raise ValueError(f"SMC file is too short: {member}")

    # This layout has:
    #   lines 0:11  -> text header
    #   lines 11:17 -> 48 integers, 8 per line
    #   lines 17:27 -> 50 reals, 5 per line
    integer_text = "\n".join(lines[11:17])
    real_text = "\n".join(lines[17:27])

    integers = [
        int(value)
        for value in re.findall(r"[+-]?\d+", integer_text)
    ]

    reals = [
        float(value.replace("D", "E").replace("d", "e"))
        for value in re.findall(NUMBER, real_text)
    ]

    if len(integers) != 48 or len(reals) != 50:
        raise ValueError(
            f"Unsupported SMC header layout in {member}: "
            f"{len(integers)} integers, {len(reals)} reals"
        )

    # Zero-based indexes in this USGS SMC header layout.
    comment_count = integers[15]
    sample_count = integers[16]
    sample_rate = reals[1]

    if not 0 <= comment_count <= 10000:
        raise ValueError(
            f"Invalid SMC comment count {comment_count}: {member}"
        )

    if sample_count <= 0:
        raise ValueError(
            f"Invalid SMC sample count {sample_count}: {member}"
        )

    if (
        not np.isfinite(sample_rate)
        or sample_rate <= 0
        or sample_rate >= 1e6
    ):
        raise ValueError(
            f"Invalid SMC sample rate {sample_rate}: {member}"
        )

    data_start = 27 + comment_count

    if data_start >= len(lines):
        raise ValueError(
            f"SMC data section is missing: {member}"
        )

    comments = lines[27:data_start]
    if any(
        line.strip() and not line.lstrip().startswith("|")
        for line in comments
    ):
        raise ValueError(
            f"Unexpected SMC comment/header boundary: {member}"
        )

    values = []

    for line_number, line in enumerate(
        lines[data_start:], start=data_start + 1
    ):
        if not line.strip():
            continue

        matches = list(re.finditer(NUMBER, line))

        # Reject text or punctuation not consumed as numeric samples.
        remainder = re.sub(NUMBER, "", line)
        if remainder.strip():
            raise ValueError(
                f"Unexpected content in SMC data at line "
                f"{line_number}: {member}"
            )

        values.extend(
            float(
                match.group().replace("D", "E").replace("d", "e")
            )
            for match in matches
        )

    if len(values) != sample_count:
        raise ValueError(
            f"SMC sample-count mismatch in {member}: "
            f"header={sample_count}, parsed={len(values)}"
        )

    values = np.asarray(values, dtype=np.float64)

    if not np.isfinite(values).all():
        raise ValueError(f"Nonfinite SMC samples: {member}")

    # Numeric record-start header: year, Julian day, hour, minute,
    # second, followed by the fractional-time field.
    year, julday, hour, minute, second = integers[1:6]
    milliseconds = integers[6]

    # -32768 is the SMC missing-integer sentinel.
    if milliseconds == -32768 or milliseconds < 0:
        raise ValueError(
            f"Missing or invalid SMC start-time milliseconds "
            f"({milliseconds}): {member}"
        )

    try:
        # Build the start of the minute, then add seconds and milliseconds.
        # Arithmetic correctly handles rollover, including milliseconds=1000.
        start_utc = UTCDateTime(
            year=year,
            julday=julday,
            hour=hour,
            minute=minute,
            second=0,
        ) + second + milliseconds / 1000.0

    except Exception as exc:
        raise ValueError(
            f"Invalid SMC numeric start timestamp: {member}"
        ) from exc

    return values, 1.0 / sample_rate, start_utc

def read_smc_component(member, text):
    """Read one corrected acceleration or displacement SMC file."""

    first_line = text.splitlines()[0].strip().upper()

    if first_line.startswith("2 ") and "ACCELEROGRAM" in first_line:
        kind = "a"
    elif first_line.startswith("4 ") and "DISPLACEMENT" in first_line:
        kind = "d"
    else:
        raise ValueError(
            f"Unsupported SMC record type in {member}: {first_line}"
        )

    values, dt, start_utc = read_usgs_smc_samples(member, text)

    scnl_match = re.search(
        r"<SCNL>\s*([^\s<]+)", text, re.I
    )
    location_match = re.search(
        r"<loclbl=>(.*?)<end>", text, re.I
    )

    if not scnl_match or not location_match:
        raise ValueError(
            f"Missing SCNL or sensor-location metadata: {member}"
        )

    scnl = scnl_match.group(1).strip()
    location = location_match.group(1).strip()

    if not location:
        raise ValueError(f"Blank sensor location: {member}")

    scnl_parts = scnl.split(".")
    if len(scnl_parts) != 4:
        raise ValueError(f"Unexpected SCNL identifier: {scnl}")

    station, component_code, network, location_code = scnl_parts

    # Use the header's explicit component angle for horizontal records.
    if component_code.upper().endswith("Z"):
        orientation = "Up"
    else:
        component_match = re.search(
            rf"\bcomponent\s*=\s*({NUMBER})",
            text,
            re.I,
        )

        if not component_match:
            raise ValueError(
                f"Missing horizontal orientation: {member}"
            )

        angle = float(component_match.group(1))
        if not np.isfinite(angle) or not 0 <= angle <= 360:
            raise ValueError(
                f"Unknown horizontal orientation {angle}: {member}"
            )

        orientation = f"{angle:g} Deg"

    event_match = re.search(
        r"\|EventID:\s*(\S+)", text, re.I
    )

    return {
        "kind": kind,
        "scnl": scnl,
        "location": location,
        "orientation": orientation,
        "start_utc": start_utc,
        "dt": dt,
        "n": len(values),
        "values": values,
        "smc_event_id": (
            event_match.group(1) if event_match else ""
        ),
    }


def iter_package_sensors(package):
    """
    Yield (member_identifier, sensor_dictionary).

    CGS:
        Read acceleration/displacement from each combined V2 record.

    USGS SMC:
        Pair separate _a.smc and _d.smc files.
    """
    pairs = {}

    for member, text in text_members(package):
        if not member.lower().endswith(".smc"):
            for sensor in parse_v2(text):
                yield member, sensor
            continue

        match = re.fullmatch(
            r"(.+)_([adv])\.smc",
            member,
            flags=re.I,
        )
        if not match:
            raise ValueError(
                f"Unrecognized SMC filename convention: {member}"
            )

        identity = match.group(1)
        kind = match.group(2).lower()

        # Velocity is unnecessary for this dataset.
        if kind == "v":
            continue

        component = read_smc_component(member, text)

        if component["kind"] != kind:
            raise ValueError(
                f"SMC filename/header type mismatch: {member}"
            )

        pair = pairs.setdefault(identity, {})
        if kind in pair:
            raise ValueError(f"Duplicate SMC component: {member}")

        pair[kind] = component

    for identity, pair in pairs.items():
        if not {"a", "d"}.issubset(pair):
            raise ValueError(
                f"Missing acceleration/displacement companion: {identity}"
            )

        acceleration = pair["a"]
        displacement = pair["d"]

        for key in (
            "scnl", "location", "orientation", "smc_event_id"
        ):
            if acceleration[key] != displacement[key]:
                raise ValueError(
                    f"SMC companion metadata mismatch ({key}): {identity}"
                )

        if (
            acceleration["n"] != displacement["n"]
            or abs(
                acceleration["start_utc"]
                - displacement["start_utc"]
            ) > 1e-6
            or not np.isclose(
                acceleration["dt"],
                displacement["dt"],
                rtol=0,
                atol=1e-9,
            )
        ):
            raise ValueError(
                f"SMC companion time grids differ: {identity}"
            )

        # Standard corrected USGS SMC physical units:
        # acceleration: cm/s²; displacement: cm.
        # ObsPy decodes the samples; do not apply an additional
        # instrument calibration factor here.
        accel = acceleration["values"]
        displ = displacement["values"]
        index = int(np.argmax(np.abs(displ)))

        sensor = {
            # Preserve full identity; NP location codes can include D1,
            # and are not necessarily recorder channel numbers.
            "channel": acceleration["scnl"],
            "orientation": acceleration["orientation"],
            "location": acceleration["location"],
            "start_utc": (
                acceleration["start_utc"].datetime.isoformat()
            ),
            "dt": acceleration["dt"],
            "n": acceleration["n"],
            "peak_displacement_cm": float(displ[index]),
            "max_abs_displacement_cm": float(abs(displ[index])),
            "peak_time_from_start_s": (
                index * acceleration["dt"]
            ),
            "header_peak_displacement_cm": None,
            "smc_event_id": acceleration["smc_event_id"],
            "record_format": "USGS_SMC",
            "accel": accel,
            "displ": displ,
        }

        yield identity, sensor

def inventory(buildings):
    sources = read_csv(SOURCES, SOURCE_COLS)
    rows, errors = [], []
    sensor_rows = {}
    channel_dir = OUT / "channels"
    channel_dir.mkdir(parents=True, exist_ok=True)

    for source in sources.to_dict("records"):
        identifier = source["identifier"]

        if identifier not in buildings.index:
            continue
        if not yes(source["verified"]) or not clean(source["event_id"]):
            continue

        try:
            package = package_path(source)
            parsed_channels = 0
            for member, sensor in iter_package_sensors(package):
                parsed_channels += 1
                uid = digest(
                    json.dumps([
                        identifier, source["event_id"],
                        str(package), member, sensor["channel"],
                        sensor["start_utc"],
                    ])
                )
                array_path = channel_dir / f"{uid}.npz"
                np.savez_compressed(
                    array_path,
                    acceleration_g=sensor["accel"] / 980.665,
                    displacement_cm=sensor["displ"],
                )

                metadata = {
                    k: v for k, v in sensor.items()
                    if k not in {"accel", "displ"}
                }
                metadata.update({
                    "identifier": identifier,
                    "event_id": source["event_id"],
                    "station_id": source["station_id"],
                    "member": member,
                    "array_path": str(array_path.relative_to(OUT)),
                })
                rows.append(metadata)

                key = (
                    identifier, sensor["channel"], sensor["location"]
                )
                sensor_rows[key] = {
                    **dict(zip(
                        ["identifier", "channel", "location"], key
                    )),
                    **{c: "" for c in MAP_COLS[3:]},
                }
        
        except Exception as exc:
            errors.append({
                "identifier": identifier,
                "event_id": source["event_id"],
                "url": source["url"],
                "error": str(exc),
            })

    old_map = read_csv(MAP, MAP_COLS)
    for entry in old_map.to_dict("records"):
        key = tuple(entry[c] for c in ("identifier", "channel", "location"))
        sensor_rows[key] = entry

    pd.DataFrame(sensor_rows.values(), columns=MAP_COLS).to_csv(MAP, index=False)
    pd.DataFrame(rows).to_csv(OUT / "sensors.csv", index=False)
    pd.DataFrame(errors).to_csv(OUT / "download_parse_errors.csv", index=False)
    print(f"Inventoried {len(rows)} channel records. Review {MAP}")


def aligned(a, b):
    return (
        a["start_utc"] == b["start_utc"]
        and int(a["n"]) == int(b["n"])
        and np.isclose(float(a["dt"]), float(b["dt"]), rtol=0, atol=1e-9)
    )


def build(buildings, seed):
    sensors = pd.read_csv(
        OUT / "sensors.csv", dtype={"channel": str},
        keep_default_na=False,
    )
    mapping = read_csv(MAP, MAP_COLS)
    keys = ["identifier", "channel", "location"]
    if mapping.duplicated(keys).any():
        raise ValueError("Duplicate sensor-map keys")

    mapping = mapping[mapping["verified"].map(yes)]
    data = sensors.merge(mapping, on=keys, validate="many_to_one")
    data = data[data["identifier"].isin(buildings.index)].copy()

    samples, interval_rows, issues = [], [], []
    motions = OUT / "motions"
    motions.mkdir(exist_ok=True)

    for group_key, group in data.groupby(
        ["identifier", "event_id", "axis", "stack"]
    ):
        identifier, event_id, axis, stack = group_key
        try:
            if not axis or not stack:
                continue

            used = group[
                group["use_for_drift"].map(yes)
                | group["ground_input"].map(yes)
            ].copy()
            if used.empty:
                continue

            used["sign"] = pd.to_numeric(used["sign"], errors="raise")
            if not used["sign"].isin([-1, 1]).all():
                raise ValueError("sign must be +1 or -1")

            for orientation in used["orientation"]:
                if re.search(r"\b(up|down|vert(?:ical)?)\b", orientation, re.I):
                    raise ValueError("Vertical channel selected for horizontal dataset")

            ground = used[used["ground_input"].map(yes)]
            drift_sensors = used[used["use_for_drift"].map(yes)].copy()
            if len(ground) != 1 or len(drift_sensors) < 2:
                raise ValueError("Need one input channel and at least two drift sensors")

            drift_sensors["elevation_ft"] = pd.to_numeric(
                drift_sensors["elevation_ft"], errors="raise"
            )
            if not np.isfinite(drift_sensors["elevation_ft"]).all():
                raise ValueError("Nonfinite elevation")
            drift_sensors = drift_sensors.sort_values("elevation_ft")
            if drift_sensors["elevation_ft"].duplicated().any():
                raise ValueError("Multiple drift sensors at same elevation in stack")

            ground = ground.iloc[0]
            reference = drift_sensors.iloc[0]
            if not all(
                aligned(reference, row) for _, row in used.iterrows()
            ):
                raise ValueError(
                    "Channels not on identical UTC/time grids; manual alignment needed"
                )

            drifts = []
            entries = list(drift_sensors.to_dict("records"))
            for lower, upper in zip(entries[:-1], entries[1:]):
                height_cm = (
                    upper["elevation_ft"] - lower["elevation_ft"]
                ) * 30.48
                with np.load(OUT / lower["array_path"]) as arr:
                    lower_u = arr["displacement_cm"] * lower["sign"]
                with np.load(OUT / upper["array_path"]) as arr:
                    upper_u = arr["displacement_cm"] * upper["sign"]

                ratio = float(np.max(np.abs(upper_u - lower_u)) / height_cm)
                drifts.append(ratio)
                interval_rows.append({
                    "identifier": identifier,
                    "event_id": event_id,
                    "axis": axis,
                    "stack": stack,
                    "lower_channel": lower["channel"],
                    "upper_channel": upper["channel"],
                    "lower_elevation_ft": lower["elevation_ft"],
                    "upper_elevation_ft": upper["elevation_ft"],
                    "peak_interval_average_drift_ratio": ratio,
                })

            record_id = "CESMD-" + digest(
                json.dumps([identifier, event_id, axis, stack])
            )
            motion_path = motions / f"{record_id}.npy"
            with np.load(OUT / ground["array_path"]) as arr:
                acceleration = arr["acceleration_g"] * ground["sign"]
            np.save(motion_path, acceleration.astype(np.float32))

            building = buildings.loc[identifier]
            struct = {
                col: (
                    None if pd.isna(building.get(col))
                    else building.get(col)
                )
                for col in STRUCT_COLS
            }
            samples.append({
                "source_id": "CESMD",
                "building_id": identifier,
                "station_id": str(ground["station_id"]),
                "record_id": record_id,
                "event_id": event_id,
                "axis": axis,
                "stack": stack,
                "motion_path": str(motion_path.relative_to(OUT)),
                "dt": float(ground["dt"]),
                "struct": struct,
                "drift": max(drifts),
                "target_type": "max_peak_instrumented_interval_average_drift",
            })
        except Exception as exc:
            issues.append({
                "group": str(group_key),
                "error": str(exc),
            })

    # Earthquake-level split shared across all buildings/components.
    events = sorted({sample["event_id"] for sample in samples})
    random.Random(seed).shuffle(events)
    n = len(events)
    train_end, dev_end = int(0.70 * n), int(0.85 * n)
    event_split = {
        event: (
            "train" if i < train_end else
            "dev" if i < dev_end else "test"
        )
        for i, event in enumerate(events)
    }

    counts = {}
    for split in ("train", "dev", "test"):
        subset = [
            sample for sample in samples
            if event_split[sample["event_id"]] == split
        ]
        with (OUT / f"{split}.pkl").open("wb") as stream:
            pickle.dump(subset, stream, protocol=pickle.HIGHEST_PROTOCOL)
        counts[split] = len(subset)

    pd.DataFrame(interval_rows).to_csv(OUT / "interval_drifts.csv", index=False)
    pd.DataFrame(issues).to_csv(OUT / "build_issues.csv", index=False)
    pd.DataFrame([
        {k: v for k, v in sample.items() if k != "struct"}
        for sample in samples
    ]).to_csv(OUT / "records.csv", index=False)
    buildings.to_csv(OUT / "buildings.csv", index=False)

    manifest = {
        "source": "CESMD",
        "target": (
            "Maximum across reviewed sensor intervals of peak absolute "
            "simultaneous relative displacement / interval height"
        ),
        "target_units": "unitless",
        "ground_motion_units": "g",
        "time_step": "Native V2 dt, stored per sample",
        "struct_encoding": "Raw workbook-field dictionary; no normalization",
        "split_unit": "reviewed canonical earthquake event_id",
        "split_seed": seed,
        "event_splits": event_split,
        "cases": counts,
        "warning": (
            "Sparse instrumentation does not establish maximum individual-story IDR. "
            "Small event counts can produce empty splits."
        ),
    }
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print(json.dumps(manifest, indent=2))

def attach_station_mapping(buildings, mapping_path, mapping_sheet):
    """
    Attach CESMD station IDs to eligible buildings.

    buildings.index: dataset IDs such as SMC-1
    mapping:
        SMC Identifier | Original station ID
    """
    mapping = pd.read_excel(
        mapping_path,
        sheet_name=mapping_sheet,
        dtype=str,
        keep_default_na=False,
    )
    mapping.columns = mapping.columns.str.strip()

    required = {"SMC Identifier", "Original station ID"}
    missing = required - set(mapping.columns)

    if missing:
        raise ValueError(
            f"Mapping sheet is missing columns: {sorted(missing)}"
        )

    mapping = mapping[
        ["SMC Identifier", "Original station ID"]
    ].copy()

    mapping["SMC Identifier"] = (
        mapping["SMC Identifier"].str.strip()
    )
    mapping["Original station ID"] = (
        mapping["Original station ID"].str.strip().str.upper()
    )

    # Ignore completely empty mapping rows.
    mapping = mapping[
        mapping["SMC Identifier"].ne("")
        | mapping["Original station ID"].ne("")
    ]

    if mapping["SMC Identifier"].duplicated().any():
        raise ValueError("Duplicate SMC identifiers in mapping sheet")

    if not mapping["SMC Identifier"].str.fullmatch(r"SMC-\d+").all():
        raise ValueError("Invalid or blank SMC Identifier in mapping sheet")

    if not mapping["Original station ID"].str.fullmatch(
        r"[A-Z]+\d+"
    ).all():
        raise ValueError(
            "Original station IDs must include their network prefix, "
            "for example CE01699"
        )

    if mapping["Original station ID"].duplicated().any():
        raise ValueError(
            "A CESMD station maps to multiple SMC identifiers. "
            "Review this before creating duplicate building samples."
        )

    lookup = mapping.set_index("SMC Identifier")["Original station ID"]

    missing_ids = buildings.index.difference(lookup.index)
    if len(missing_ids):
        raise ValueError(
            "Eligible building Identifiers are missing from SMC Mapping: "
            + ", ".join(map(str, missing_ids[:20]))
            + ". The building sheet Identifier must match SMC Identifier."
        )

    buildings = buildings.copy()
    buildings["Original station ID"] = buildings.index.map(lookup)

    return buildings

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["discover", "inventory", "build"])
    parser.add_argument(
        "--buildings",
        type=Path,
        default=ROOT / "SMC_building_parameters_combined.xlsx",
    )
    parser.add_argument("--sheet", default="Combined")
    parser.add_argument("--max-pages", type=int, default=20)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--mapping",
        type=Path,
        default=None,
        help="Mapping workbook; defaults to the building workbook",
    )
    parser.add_argument(
        "--mapping-sheet",
    default="SMC Mapping",
)
    args = parser.parse_args()

    buildings = eligible_buildings(args.buildings, args.sheet)
    buildings = attach_station_mapping(
        buildings,
        mapping_path=args.mapping or args.buildings,
        mapping_sheet=args.mapping_sheet,
    )
    print(f"{len(buildings)} buildings have nonblank story heights")

    if args.stage == "discover":
        discover(buildings, args.max_pages)
    elif args.stage == "inventory":
        inventory(buildings)
    else:
        build(buildings, args.seed)


if __name__ == "__main__":
    main()