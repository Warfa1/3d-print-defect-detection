# 3D Print Defect Detection (YOLOv8)

This project detects 3D printing defects in real-time using a webcam and a YOLOv8 model.

## Classes
- good_print
- spaghetti
- stringing
- layer_shift

## How to Run

1. Install dependencies:
pip install ultralytics opencv-python

2. Add your trained model:
Place your own `best.pt` file in the project folder.

3. Run:
python camera_ai.py

## Note
The trained model (best.pt) is not included in this repository.
