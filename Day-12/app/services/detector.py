from ultralytics import YOLO
from pathlib import Path
from threading import Lock

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "yolo11n.pt"

# Load YOLO model
model = YOLO(str(MODEL_PATH))

model_lock = Lock()


# Detect objects in a video frame
def detect_objects(frame):
    with model_lock:
        results = model.predict(
            source=frame,
            conf=0.25,
            verbose=False
        )

        result = results[0]

        # Draw bounding boxes, class names and confidence
        annotated_frame = result.plot()

        # Count detected objects
        detection_count = len(result.boxes)

    return annotated_frame, detection_count