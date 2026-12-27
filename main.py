import os
line = "I survived 312 drizzles, two flooded curbs, and your 8:10 train sprint; when the gust promoted me to parachute, I took early retirement."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line)
