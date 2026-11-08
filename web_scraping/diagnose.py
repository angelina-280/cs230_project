"""Inspect the CESMD search results page so the scraper can be configured."""
from bs4 import BeautifulSoup

from common import OUTPUT_DIR, SEARCH_PARAMS, SEARCH_URL, fetch


def main():
    html = fetch(SEARCH_URL, SEARCH_PARAMS)
    (OUTPUT_DIR / "search_page.html").write_text(html, encoding="utf-8")

    soup = BeautifulSoup(html, "lxml")
    lines = []
    tables = soup.find_all("table")
    lines.append(f"Found {len(tables)} tables\n")

    for i, table in enumerate(tables):
        rows = table.find_all("tr")
        if len(rows) < 3:
            continue
        lines.append(f"=== Table {i}: {len(rows)} rows ===")
        for row in rows[:4]:
            cells = [c.get_text(" ", strip=True) for c in row.find_all(["th", "td"])]
            lines.append(str(cells))
        lines.append("")

    lines.append("=== Sample links ===")
    for a in soup.find_all("a", href=True)[:40]:
        lines.append(f"{a.get_text(strip=True)[:40]} -> {a['href']}")

    report = "\n".join(lines)
    print(report)
    out = OUTPUT_DIR / "diagnostic.txt"
    out.write_text(report, encoding="utf-8")
    print(f"\nSaved report to {out}")
    print(f"Saved raw HTML to {OUTPUT_DIR / 'search_page.html'}")


if __name__ == "__main__":
    main()