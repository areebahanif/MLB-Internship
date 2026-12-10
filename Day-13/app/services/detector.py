import logging
from ultralytics import YOLO
from pathlib import Path
from threading import Lock


logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "yolo11n.pt"


# Load YOLO model
try:
    logger.info("Loading YOLO model")

    model = YOLO(str(MODEL_PATH))

    logger.info("YOLO model loaded successfully")

except Exception as exc:

    logger.error(
        "YOLO model loading failed | error_type=%s",
        type(exc).__name__
    )

    raise


model_lock = Lock()


# Get model health status
def get_model_status():
    return "loaded" if model is not None else "not_loaded"


# Detect objects in a video frame
def detect_objects(frame, confidence=0.25):

    with model_lock:

        results = model.predict(
            source=frame,
            conf=confidence,
            verbose=False
        )

        result = results[0]

        # Draw bounding boxes, class names and confidence
        annotated_frame = result.plot()

        # Count detected objects
        detection_count = len(result.boxes)

    return annotated_frame, detection_count