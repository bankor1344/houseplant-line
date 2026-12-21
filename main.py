import os

LINE = "Water me, don't water me — at this point I'm just here for the sunlight and the drama."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
