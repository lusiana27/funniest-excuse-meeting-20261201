import os

LINE = "Can't make it — my dog ate my charger, then looked me dead in the eye and ate the backup too."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
