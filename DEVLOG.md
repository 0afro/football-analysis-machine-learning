# Dev log

## Phase 1, Sprint 1

**What I built**
- Repo, `.gitignore` and virtual environment.
- Ran a pretrained YOLOv8 nano model on the 30-second clip and printed the detected boxes.
- Ran the same script on a free GPU in Google Colab.
- Got a raw working detection system 

**Problems and fixes**
- **YOLO too slow on my PC:** About 10 seconds per frame on my slow pc means the full 750 frames clip would take around two hours. Fix: test with `vid_stride=10` to make sure the code actually works at first then ran full jobs in Colab.

**What I learned**
- VS Code will be for writing code, Colab will be for running it on a GPU, and GitHub will carry the code between them.
- Videos, weights and datasets stay out of the repo through `.gitignore`. Outputs go to Google Drive.
- 'person' is called the class name. The number enxt to class names are called the confidence.
- E.g. A box labelled "person" with 0.92 means the model is fairly sure it's a person. A box with 0.30 is a weak guess.
- The object detection forms the bounding boxes via `(x1, y1, x2, y2)` for two opposite corners or `(x, y, w, h)` for the centre, width and height. I find the corner version easier to work with.

**Next:** Roboflow dataset and training in Colab