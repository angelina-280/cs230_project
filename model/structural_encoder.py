import json
from pathlib import Path

import numpy as np

from model.data_loader import PROJECT_ROOT


def project_path(value):
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path.resolve()

class StructuralEncoder:
    """Encode raw SMC fields in Guan's saved 39-feature space."""

    def __init__(self, normalization_path):
        self.path = project_path(normalization_path)
        cfg = json.loads(self.path.read_text())

        self.names = cfg["feature_names"]
        self.mean = np.asarray(cfg["mean"], dtype=np.float64)
        self.std = np.asarray(cfg["std"], dtype=np.float64)
        self.categories = cfg["one_hot_categories"]
        self.index = {
            name: index for index, name in enumerate(self.names)
        }

        if int(cfg["max_stories"]) != 30:
            raise ValueError("Expected max_stories=30")

        expected = (
            [
                f"material_{name.lower()}"
                for name in self.categories["Material"]
            ]
            + ["n_stories"]
            + [
                f"story_height_{index:02d}_ft"
                for index in range(1, 31)
            ]
            + ["bay_size_x_ft", "bay_size_y_ft"]
            + [
                f"lfrs_{name.lower().replace(' ', '_')}"
                for name in self.categories["Type of LFRS"]
            ]
        )

        if self.names != expected or len(self.names) != 39:
            raise ValueError("Unexpected Guan feature ordering")

        if self.mean.shape != (39,) or self.std.shape != (39,):
            raise ValueError("Expected 39 normalization statistics")

        if (
            not np.isfinite(self.mean).all()
            or not np.isfinite(self.std).all()
            or np.any(self.std <= 0)
        ):
            raise ValueError("Invalid normalization statistics")

    @staticmethod
    def text(value):
        if value is None:
            return ""
        return " ".join(str(value).strip().casefold().split())

    def encode_category(self, raw, output, field, prefix):
        value = self.text(raw.get(field))
        categories = self.categories[field]

        matches = [
            option
            for option in categories
            if self.text(option) == value
        ]

        # Missing or unrecognized category: entire group stays unknown.
        if not matches:
            return

        chosen = matches[0]

        for option in categories:
            suffix = option.lower().replace(" ", "_")
            name = f"{prefix}_{suffix}"
            output[self.index[name]] = float(option == chosen)

    def __call__(self, raw, sample):
        if sample["dataset_source"] != "SMC":
            raise ValueError(
                "Raw-dictionary encoding is only configured for SMC"
            )

        physical = np.full(39, np.nan, dtype=np.float64)

        self.encode_category(
            raw, physical, "Material", "material"
        )
        self.encode_category(
            raw, physical, "Type of LFRS", "lfrs"
        )

        for field, feature in (
            ("Bay Size (x) - ft", "bay_size_x_ft"),
            ("Bay Size (y) - ft", "bay_size_y_ft"),
        ):
            try:
                value = float(raw.get(field))
            except (TypeError, ValueError):
                continue

            if np.isfinite(value) and value > 0:
                physical[self.index[feature]] = value

        # Intentionally unknown:
        #   n_stories and all 30 individual-story height slots.
        #
        # The supplied SMC dictionary does not establish story count
        # or the assignment of its scalar height to individual stories.
        #
        # Dead loads and bay counts are not part of these 39 inputs.

        normalized = (physical - self.mean) / self.std
        return normalized.astype(np.float32)