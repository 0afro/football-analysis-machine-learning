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

## Phase 1, Sprint 2

**What I built**
- Downloaded the Roboflow football players dataset (YOLOv5 format) into Colab using the API snippet.
- Used `shutil.move` to nest the `train`, `valid` and `test` folders inside the dataset folder, so the paths in `data.yaml` point at real images.

**Problems and fixes**
- **Colab "Too many sessions":** The free tier limits how many notebooks can run at once. Fix: terminate the old session, and use Disconnect and delete runtime when I finish with one.
- **API key in the notebook:** The Roboflow snippet contains a private key. Fix: store it in Colab Secrets and a gitignored `.env` file, and read it with `userdata.get(...)`.

**What I learned**
- The process: download the dataset from Roboflow, then fine-tune the pretrained YOLO model on it.
- The dataset has 4 classes (ball, goalkeeper, player, referee) with 612 training and 38 validation images. The licence is CC BY 4.0, so it needs crediting.
- 612 images is small for training from scratch, but fine for fine-tuning, because the pretrained model already knows general shapes and only has to adapt to my four classes.
- The training code lives in a notebook (`.ipynb`) in a `training` folder. It installs ultralytics and roboflow, then downloads the dataset.
- `train` is what the model learns from, `valid` checks progress during training, and `test` is held back to judge the final result.
- `data.yaml` tells YOLO where the images are and what the classes are. Its paths have to match the real folders.
- Each label file has one line per object: class number, then the box centre x and y, width and height, as fractions of the image size.
- `shutil` is Python's built-in module for copying, moving and deleting files and folders.

## Phase 1, Sprint 3

**What I built**
- Ran a 1-epoch test first to check the paths and setup, then the full 100-epoch run with `project=` and `name=` set so results save straight to Google Drive.

**Problems and fixes**
- **Underestimated the time:** The 1-epoch test took about a minute, so I expected around 70 minutes. The full run took 2 hours 10 minutes. I didn't allow for per-epoch overhead and saving to Drive.

**What I learned**
- An epoch is one full pass through the whole training set. 612 images in batches of 16 is 39 steps per epoch, which matches the `39/39` in my training log. 100 epochs means 100 passes.
- Fine-tuning means starting from pretrained weights and training on my own data, instead of starting from nothing.
- Zero scores after 1 epoch are normal, because the model has only just started adapting to the new classes.
- Colab deletes its files when the session ends, so training output has to go to Drive.
- `best.pt` is the version that scored highest on validation and is the one I use. `last.pt` is the final epoch and is used to resume an interrupted run.
- Ultralytics swapped `yolov5x.pt` for `yolov5xu.pt` automatically. The newer "u" version is trained with the Ultralytics library.

**Keywords:** class, confidence, tensor, pretrained, fine-tuning, epoch, batch, `data.yaml`

**Next:** Phase 2, video and tracking. Switch `yolo_inference.py` to the trained `models/best.pt`.

## Phase 2
- Video position reached:
- What I built:
- What broke and how I fixed it: