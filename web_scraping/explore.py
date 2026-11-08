# %% Load results
import json
import pandas as pd
from common import OUTPUT_DIR

df = pd.read_csv(OUTPUT_DIR / "cesmd_buildings.csv")
raw = json.loads((OUTPUT_DIR / "cesmd_raw_fields.json").read_text(encoding="utf-8"))
df.head()

# %% Which template fields are mostly empty? (labels may need fixing)
df.isna().mean().sort_values(ascending=False)

# %% All distinct labels found across station pages, with how often each appears
from collections import Counter
labels = Counter(k for st in raw.values() for k in st["fields"])
pd.Series(labels).sort_values(ascending=False).head(60)

# %% Look at one station's raw fields in full
first_id = next(iter(raw))
raw[first_id]