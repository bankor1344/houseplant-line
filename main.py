import os

# A houseplant that has given up, revised with extra resignation.
LINE = "Water me, don't water me — honestly, I'm only here now for the sunlight and the drama."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.strip())
print(LINE)
