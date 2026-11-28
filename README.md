# 3D Print Defect Detection (YOLOv8)

Real-time detection of common 3D-printing defects from a live camera feed, using a YOLOv8 model.

> **Project status:** This repository is an **early prototype** from my six-month R&D internship at Yeşilyurt Arge (Karabük Teknokent). The final production version was developed for the company and is proprietary, so it is not included here.

![Demo](assets/demo.gif)
<!-- TODO: add a short GIF or screenshot of a detection running (assets/demo.gif). -->

## What it does

- Reads frames from a webcam (or any OpenCV-compatible video source)
- Runs YOLOv8 inference in real time
- Draws bounding boxes and class labels for each detected print state

## Classes

| Class | Meaning |
|---|---|
| `good_print` | Print is progressing normally |
| `spaghetti` | Print has detached and extruded filament is tangled |
| `stringing` | Thin filament strands between separate parts of the print |
| `layer_shift` | Layers are misaligned along the X or Y axis |

## Data and results (prototype)

<!-- Fill in with your real numbers. Delete any line you cannot support. -->

| Item | Value |
|---|---|
| Dataset size | [N] images, labelled by [how: e.g. self-labelled in Roboflow / LabelImg] |
| Train / val split | [e.g. 80 / 20] |
| Model | YOLOv8[n/s/m], [image size] |
| mAP@0.5 on validation | [X] |
| Inference speed | [X] FPS on [hardware] |

## Practical lessons from live camera feeds

Testing on live feeds showed that image quality matters as much as the model:

- **Reflections** on the print bed and glossy filament triggered false positives.
- **Camera motion and vibration** caused unstable detections between frames.
- Improving **image preprocessing** and **calibrating confidence thresholds** reduced these false positives in the prototype.

These lessons are why I want to study data quality and data pipelines more formally.

## How to run

1. Install dependencies:

   ```bash
   pip install ultralytics opencv-python
   ```

2. Add your trained model: place your own `best.pt` file in the project folder.

3. Run:

   ```bash
   python camera_ai.py
   ```

## Notes

- The trained model (`best.pt`) is not included in this repository.
- This is a research and learning prototype, not a certified industrial quality-control system.
