# Ego4D AV Clip Organization

A reproducible Python workflow for separating downloaded Ego4D Audio-Visual (AV) clips into `train`, `validation` and `test` folders using the official annotation JSON files.

See [`docs/PROJECT.md`](docs/PROJECT.md) for the full project description, design decisions and troubleshooting.

## Dataset summary

| Split      | Annotation file             | Source videos | Clips |
|------------|-----------------------------|--------------:|------:|
| Train      | `av_train.json`             | 153           | 389   |
| Validation | `av_val.json`               | 13            | 50    |
| Test       | `av_test_unannotated.json`  | 28            | 133   |
| **Total**  |                             | **194**       | **572** |

The split is based on each clip's `clip_uid`, not `video_uid`. One source video can contain several clips, so unique video counts differ from clip counts.

## Repository layout

```text
.
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── docs/
│   └── PROJECT.md
└── scripts/
    ├── verify_annotations.py
    ├── check_clip_matching.py
    ├── organize_clips.py
    └── verify_organized.py
```

## Expected data layout (not included in this repo)

Before organizing:

```text
D:\Ego4D\v2\
├── annotations\
│   ├── av_train.json
│   ├── av_val.json
│   └── av_test_unannotated.json
└── clips\
    ├── <clip_uid_1>.mp4
    ├── <clip_uid_2>.mp4
    └── ...   (all 572 MP4 files, flat)
```

After organizing:

```text
D:\Ego4D\v2\clips\
├── train\        # 389 MP4 files
├── validation\   # 50 MP4 files
└── test\         # 133 MP4 files
```

Filenames are preserved. Video content and annotation JSON files are never modified.

## Requirements

- Windows (commands below use Command Prompt; the scripts also work on Linux/macOS if you change `BASE_DIR`)
- Python 3.8+
- The three Ego4D annotation JSON files
- The 572 downloaded MP4 clips

Only the Python standard library is used; there is nothing to `pip install`.

## Workflow

### 1. Set up

Copy the `scripts` folder to `D:\Ego4D\scripts`. The scripts assume the dataset root `D:\Ego4D\v2`. If yours is elsewhere, edit `BASE_DIR` at the top of each script.

### 2. Count clips in the annotations

```cmd
cd /d D:\Ego4D
python scripts\verify_annotations.py
```

Expected: TRAIN 153 videos / 389 clips, VALIDATION 13 / 50, TEST 28 / 133.

### 3. Verify annotation-to-file matching

With all MP4s still directly inside `D:\Ego4D\v2\clips`:

```cmd
python scripts\check_clip_matching.py
```

Expected: for every split, `Missing files: 0`. **Do not continue if any file is missing.**

### 4. Organize the clips

```cmd
python scripts\organize_clips.py
```

The script:

1. Loads all three annotation files.
2. Builds the set of `<clip_uid>.mp4` names for each split.
3. Stops if a clip ID appears in more than one split.
4. Stops if any expected source MP4 is missing.
5. Stops if a destination folder already contains MP4 files.
6. Creates `train`, `validation`, `test` if needed.
7. Moves each MP4 with `shutil.move`.

Expected output:

```text
train: 389 clips moved.
validation: 50 clips moved.
test: 133 clips moved.

Organization completed successfully!
```

> **Important:** files are *moved*, not copied. Back up the clips first if you want a second copy, and do not re-run the script expecting the original flat folder.

### 5. Verify the result

```cmd
python scripts\verify_organized.py
```

Expected: train 389, validation 50, test 133, total 572.

## Scripts

| Script                    | Purpose                                                        |
|---------------------------|----------------------------------------------------------------|
| `verify_annotations.py`   | Counts source videos and nested clips in each annotation JSON  |
| `check_clip_matching.py`  | Checks every annotation `clip_uid` has a matching MP4          |
| `organize_clips.py`       | Moves clips into split folders after safety checks             |
| `verify_organized.py`     | Counts MP4 files in the three final folders                    |

## Data handling and licensing

- Keep the original annotation JSON files and video filenames unchanged.
- **Do not commit Ego4D videos or annotations to GitHub** unless the Ego4D license explicitly allows redistribution. `.gitignore` already excludes `*.mp4`, `*.json`, `*.wav` and `*.mp3`.
- Counts reflect the downloaded dataset snapshot used here and may differ for other Ego4D versions or selections.
- The code in this repository is released under the MIT License (see `LICENSE`). The Ego4D data remains under its own license and terms.

## Result

- 389 training clips
- 50 validation clips
- 133 unannotated test clips
- 572 clips total, with 0 missing matches in pre-move verification

This prepares the local AV clip collection for frame extraction, audio processing, diarization, transcription and visual annotation experiments.
