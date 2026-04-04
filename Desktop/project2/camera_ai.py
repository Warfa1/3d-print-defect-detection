import cv2
from ultralytics import YOLO

# Load trained model
model = YOLO("best.pt")

# Open MacBook camera
cap = cv2.VideoCapture(0)

# Confidence threshold
threshold = 0.7  # only consider predictions above 70%

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run prediction
    results = model.predict(frame)

    # Get a writable copy of annotated frame
    annotated = results[0].plot().copy()  # <-- make it writable

    # Get top predicted class and its confidence
    max_class_index = results[0].probs.top1
    max_conf = results[0].probs.top1conf

    # Determine label
    label = results[0].names[max_class_index]

    if max_conf > threshold:
        if label in ["spaghetti", "layer_shift", "stringing"]:
            cv2.putText(
                annotated,
                f"⚠ {label} detected!",
                (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),  # red color
                2,
            )
        else:
            cv2.putText(
                annotated,
                "✅ Print looks good",
                (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),  # green color
                2,
            )
    else:
        cv2.putText(
            annotated,
            "✅ Print looks good",
            (50, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2,
        )

    # Show the video
    cv2.imshow("3D Print Defect Detection", annotated)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
