import json
import os
import shutil

BASE_DIR = r"D:\Ego4D\v2"
CLIPS_DIR = os.path.join(BASE_DIR, "clips")
ANNOTATIONS_DIR = os.path.join(BASE_DIR, "annotations")

SPLITS = {
    "train": "av_train.json",
    "validation": "av_val.json",
    "test": "av_test_unannotated.json",
}

# Read the annotation files and collect expected MP4 filenames.
split_files = {}

for split, filename in SPLITS.items():
    annotation_path = os.path.join(ANNOTATIONS_DIR, filename)

    with open(annotation_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    split_files[split] = {
        clip["clip_uid"] + ".mp4"
        for video in data["videos"]
        for clip in video.get("clips", [])
    }

# Stop if any clip ID is assigned to more than one split.
all_expected = [
    filename
    for filenames in split_files.values()
    for filename in filenames
]

if len(all_expected) != len(set(all_expected)):
    raise ValueError(
        "Duplicate clip IDs found across splits. No files were moved."
    )

# Confirm that every expected source MP4 exists before moving anything.
for split, filenames in split_files.items():
    missing = [
        filename for filename in filenames
        if not os.path.isfile(os.path.join(CLIPS_DIR, filename))
    ]

    if missing:
        raise FileNotFoundError(
            f"{split}: {len(missing)} files are missing. No files were moved."
        )

# Avoid accidentally mixing with existing organized datasets.
for split in SPLITS:
    destination = os.path.join(CLIPS_DIR, split)

    if os.path.isdir(destination):
        existing_mp4 = [
            name for name in os.listdir(destination)
            if name.lower().endswith(".mp4")
        ]

        if existing_mp4:
            raise FileExistsError(
                f"{destination} already contains MP4 files. "
                "No files were moved."
            )

# Move files into their corresponding split directories.
for split, filenames in split_files.items():
    destination = os.path.join(CLIPS_DIR, split)
    os.makedirs(destination, exist_ok=True)

    for filename in filenames:
        source_path = os.path.join(CLIPS_DIR, filename)
        destination_path = os.path.join(destination, filename)
        shutil.move(source_path, destination_path)

    print(f"{split}: {len(filenames)} clips moved.")

print("\nOrganization completed successfully!")
