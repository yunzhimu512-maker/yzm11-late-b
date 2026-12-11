entry = (
    "My elevator got stuck with a life coach, so I arrived late with a five-year plan "
    "and no ride."
)

assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
assert len(entry) <= 200, "entry too long"

import os

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(entry)
