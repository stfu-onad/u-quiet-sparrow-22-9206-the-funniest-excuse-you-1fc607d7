import os

LINE = "Sorry I'm late — my 6:40 alarm and I agreed on one snooze, then I slept straight through ratification."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
