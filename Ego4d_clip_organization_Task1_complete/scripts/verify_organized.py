import os

BASE_DIR = r"D:\Ego4D\v2"
CLIPS_DIR = os.path.join(BASE_DIR, "clips")

SPLITS = ("train", "validation", "test")

total = 0

for split in SPLITS:
    folder = os.path.join(CLIPS_DIR, split)

    if not os.path.isdir(folder):
        print(f"{split}: folder not found")
        continue

    mp4_files = [
        name for name in os.listdir(folder)
        if name.lower().endswith(".mp4")
    ]

    count = len(mp4_files)
    total += count
    print(f"{split}: {count} MP4 files")

print("Total:", total, "MP4 files")
