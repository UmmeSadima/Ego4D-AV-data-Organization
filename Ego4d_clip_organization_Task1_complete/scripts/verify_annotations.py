import json
import os

BASE_DIR = r"D:\Ego4D\v2"
ANNOTATIONS_DIR = os.path.join(BASE_DIR, "annotations")

SPLITS = {
    "TRAIN": "av_train.json",
    "VALIDATION": "av_val.json",
    "TEST": "av_test_unannotated.json",
}

for split, filename in SPLITS.items():
    path = os.path.join(ANNOTATIONS_DIR, filename)

    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    videos = data["videos"]
    clips = [
        clip
        for video in videos
        for clip in video.get("clips", [])
    ]

    print(f"\n{split}")
    print("Unique videos:", len(videos))
    print("Total clips:", len(clips))
    print("First clip UID:", clips[0]["clip_uid"] if clips else "None")

print("\nVerification completed!")
