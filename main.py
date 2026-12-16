import os
os.makedirs("/output", exist_ok=True)
line = "I didn't jam five minutes before your deadline — I was just holding your report hostage until someone finally refilled my paper tray like I asked three weeks ago."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
os.chmod("/output/entry.txt", 0o644)
