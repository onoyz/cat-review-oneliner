import os

LINE = "He traded his twenties for a job title, his thirties for a mortgage, and his lap for a laptop — and still acts surprised when I sit on the keyboard."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
