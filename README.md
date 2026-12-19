# Football Analysis with Machine Learning

A football analysis system built with YOLO, OpenCV and Python. It detects players, referees and the ball in match footage. Later phases add tracking, team assignment, ball possession and player speed and distance.

I am building this by following a tutorial and then extending it with my own changes. The aim is to learn computer vision and to document the problems I hit along the way.

## Status

Work in progress. Currently on Phase 1.

| Phase | Topic | Status |
|---|---|---|
| 1 | Setup and object detection model | In progress |
| 2 | Video handling and tracking | Not started |
| 3 | Drawing and saving results | Not started |
| 4 | Team colours with K-means | Not started |
| 5 | Ball possession | Not started |
| 6 | Camera movement | Not started |
| 7 | Speed and distance | Not started |
| 8 | My own changes and evaluation | Not started |

## What works so far

- Project set up with a virtual environment and Git.
- A pretrained YOLOv8 model runs on a 30-second match clip and draws boxes around detected people.
- A workflow for running heavy jobs on Google Colab, because my PC is too slow for full runs.

## How it is set up

I write and edit code locally in VS Code. I run full-length jobs in Google Colab on a free GPU. GitHub connects the two: I push from my PC and pull into Colab.

My PC is pretty weak so the smallest YOLO model took about 10 seconds per frame on it, making a 750-frame clip not practical. Colab runs the same script on a GPU, which is infinitely

## Running it

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python yolo_inference.py
```

Put your own clip in `input_videos/` and change the file name in `yolo_inference.py`.

For a faster test on a slow machine, add `vid_stride=10` to the `predict` call. This processes every tenth frame.

## What is not in this repo

Match footage, model weights, datasets and output videos are not included. The footage belongs to its owners and I do not have the rights to publish it. See `.gitignore`.

## Limitations

- I have not yet measured detection accuracy.
- The pretrained model only knows general classes such as "person". It cannot tell players from referees until I train it on the football dataset in Phase 1.

## Credits

- Tutorial: [Build an AI/ML Football Analysis system with YOLO, OpenCV and Python](https://www.youtube.com/watch?v=neBZ6huolkg) by Code in a Jiffy.
- Footage: from the Kaggle Bundesliga competition used in the tutorial(original clip removed so reuplaoded by creator on a drive). [https://drive.google.com/file/d/1t6agoqggZKx6thamUuPAIdN_1zR9v9S_/view]
- Training dataset (Phase 1, Sprint 2): the Roboflow football player detection dataset. [https://universe.roboflow.com/roboflow-jvuqo/football-players-detection-3zvbc/dataset/1]
- Models: [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics).

## Development log

Problems, fixes and questions are recorded in [DEVLOG.md](DEVLOG.md).