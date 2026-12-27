import os
line = "In my defense, you bought me for drizzle, then promoted me to storm duty mid-gust, laptop bag swinging, meeting in nine minutes — my ribs were rated for weather with manners."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line)
