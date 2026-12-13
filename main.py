import os

LINE = "My alarm clock filed for divorce, and this morning it took the snooze button in the settlement."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
