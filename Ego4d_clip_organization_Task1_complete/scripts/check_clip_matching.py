import json
import os

BASE_DIR = r"D:\Ego4D\v2"
CLIPS_DIR = os.path.join(BASE_DIR, "clips")
ANNOTATIONS_DIR = os.path.join(BASE_DIR, "annotations")

SPLITS = {
    "TRAIN": "av_train.json",
    "VALIDATION": "av_val.json",
    "TEST": "av_test_unannotated.json",
}

# This script is intended to run BEFORE organization, when the MP4 files
# are directly inside CLIPS_DIR.
actual_files = {
    name for name in os.listdir(CLIPS_DIR)
    if name.lower().endswith(".mp4")
}

for split, filename in SPLITS.items():
    annotation_path = os.path.join(ANNOTATIONS_DIR, filename)

    with open(annotation_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    expected_files = {
        clip["clip_uid"] + ".mp4"
        for video in data["videos"]
        for clip in video.get("clips", [])
    }

    matched = expected_files.intersection(actual_files)
    missing = expected_files - actual_files

    print(f"\n{split}")
    print("Expected clips:", len(expected_files))
    print("Matched files:", len(matched))
    print("Missing files:", len(missing))

print("\nMatching verification completed!")
