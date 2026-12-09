"""Write one line to /output/entry.txt: the review a cat would write about its human's life choices."""

import os

LINE = "He traded his twenties for a job title, his thirties for a mortgage, and his lap for a laptop — and still acts surprised when I sit on the keyboard."

if not 1 <= len(LINE) <= 199:
    raise SystemExit(f"entry line must be 1-199 characters, got {len(LINE)}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
