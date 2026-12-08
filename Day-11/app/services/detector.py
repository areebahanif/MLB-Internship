from ultralytics import YOLO
from pathlib import Path
from threading import Lock
import gc
import torch

# Models directory
MODEL_DIR = Path(__file__).resolve().parents[2] / "models"

# Available models
MODEL_PATHS = {
    "general": MODEL_DIR / "yolo11n.pt",
    "custom": MODEL_DIR / "best_improved.pt"
}

# Inference resolutions
IMAGE_SIZES = {
    "general": 960,
    "custom": 256
}

# Load general model at startup
model = YOLO(str(MODEL_PATHS["general"]))
active_model = "general"

model_lock = Lock()


# Select requested model
def load_model(model_type):

    global model, active_model

    if active_model != model_type or model is None:

        model = None
        active_model = None
        gc.collect()

        model = YOLO(str(MODEL_PATHS[model_type]))
        active_model = model_type

    return model


# Calculate overlap between bounding boxes
def calculate_overlap(a, b):

    x1 = max(a[0], b[0])
    y1 = max(a[1], b[1])
    x2 = min(a[2], b[2])
    y2 = min(a[3], b[3])

    intersection = max(0, x2 - x1) * max(0, y2 - y1)

    area_a = (a[2] - a[0]) * (a[3] - a[1])
    area_b = (b[2] - b[0]) * (b[3] - b[1])

    return intersection / max(min(area_a, area_b), 1e-6)


# Merge overlapping signature boxes
def merge_signature_boxes(result):

    if result.boxes is None or len(result.boxes) <= 1:
        return result

    boxes = result.boxes.data.cpu().tolist()

    boxes.sort(key=lambda box: box[4], reverse=True)

    merged_boxes = []

    while boxes:

        base = boxes.pop(0)
        group = [base]
        remaining = []

        for box in boxes:

            if box[5] == base[5] and calculate_overlap(base, box) >= 0.80:
                group.append(box)
            else:
                remaining.append(box)

        merged_boxes.append([
            min(box[0] for box in group),
            min(box[1] for box in group),
            max(box[2] for box in group),
            max(box[3] for box in group),
            max(box[4] for box in group),
            base[5]
        ])

        boxes = remaining

    result.update(
        boxes=torch.tensor(merged_boxes, dtype=torch.float32)
    )

    return result


# Shared inference function
def run_inference(image, confidence, model_type):

    selected_model = load_model(model_type)

    result = selected_model.predict(
        source=image,
        conf=confidence,
        imgsz=IMAGE_SIZES[model_type],
        iou=0.70,
        device="cpu",
        verbose=False
    )[0]

    # Merge duplicate boxes only for custom model
    if model_type == "custom":
        result = merge_signature_boxes(result)

    return result


# JSON prediction
def detect_objects(image, confidence=0.25, model_type="general"):

    with model_lock:

        result = run_inference(image, confidence, model_type)

        detections = []

        for box in result.boxes:

            class_id = int(box.cls.item())

            detections.append({
                "class": result.names[class_id],
                "confidence": round(box.conf.item(), 4),
                "bbox": box.xyxy[0].tolist()
            })

        return {
            "detections": detections,
            "total": len(detections)
        }


# Processed image prediction
def detect_image(image, confidence=0.25, model_type="general"):

    with model_lock:

        result = run_inference(image, confidence, model_type)

        return result.plot(line_width=2)


# Check model status
def get_model_status():

    with model_lock:

        return {
            "model_loaded": model is not None,
            "active_model": active_model,
            "available_models": {
                name: path.is_file()
                for name, path in MODEL_PATHS.items()
            }
        }