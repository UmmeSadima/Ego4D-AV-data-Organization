# Project Description: Ego4D AV Clip Organization (Task 1)

## Goal

Organize the downloaded Ego4D Audio-Visual (AV) benchmark clips into train / validation / test folders so later tasks (frame extraction, audio processing, diarization, transcription, visual annotation) can read each split from a predictable location.

## Scope

Task 1 covers only file organization and verification. It does not decode video, extract frames or alter annotations.

## Inputs

| Input | Description |
|-------|-------------|
| `av_train.json` | Official AV train annotations (153 videos, 389 clips) |
| `av_val.json` | Official AV validation annotations (13 videos, 50 clips) |
| `av_test_unannotated.json` | AV test set without annotations (28 videos, 133 clips) |
| `clips/*.mp4` | 572 downloaded clips named `<clip_uid>.mp4` |

## Method

1. **Count** videos and clips per annotation file (`verify_annotations.py`).
2. **Match** annotation `clip_uid` values against filenames on disk (`check_clip_matching.py`).
3. **Move** files into split folders, with pre-flight safety checks (`organize_clips.py`).
4. **Verify** final per-folder counts (`verify_organized.py`).

## Design decisions

- **Split by `clip_uid`, not `video_uid`.** Each MP4 is one clip; a video can hold many clips.
- **Fail before moving.** Duplicate IDs across splits, missing files, or non-empty destination folders abort the script before any file is touched.
- **Standard library only.** No dependency or environment setup.
- **Non-destructive to data content.** Filenames, videos and JSON files are never edited.

## Results

| Split | Expected | Matched | Missing | Moved |
|-------|---------:|--------:|--------:|------:|
| train | 389 | 389 | 0 | 389 |
| validation | 50 | 50 | 0 | 50 |
| test | 133 | 133 | 0 | 133 |
| **Total** | **572** | **572** | **0** | **572** |

## Troubleshooting

| Symptom | Likely cause / fix |
|---------|--------------------|
| `FileNotFoundError` for a JSON file | `BASE_DIR` is wrong or annotations are not in `annotations\` |
| `Missing files` > 0 | Download incomplete, or MP4s are not named `<clip_uid>.mp4` |
| `FileExistsError ... already contains MP4 files` | Organization was already run; do not re-run |
| `Duplicate clip IDs found across splits` | Mixed annotation versions; re-download matching JSON files |

## Limitations and next steps

- Paths are hard-coded to `D:\Ego4D\v2`; edit `BASE_DIR` for other machines.
- `organize_clips.py` moves rather than copies; keep a backup if needed.
- Next: frame extraction, audio extraction, diarization/transcription, annotation of the test set.

## Data licensing

Ego4D is distributed under its own license agreement. Do not redistribute videos or annotation files in this repository.
