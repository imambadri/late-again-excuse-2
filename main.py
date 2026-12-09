import os

LINE = "Sorry I'm late — my GPS said 'recalculating' so confidently that I followed it into a parking lot, then had to escape."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
