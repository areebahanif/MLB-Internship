
from collections import Counter
from pathlib import Path
from functools import lru_cache


# Load YOLO only when video processing is requested
@lru_cache(maxsize=1)
def get_model():
    from ultralytics import YOLO

    return YOLO("yolov8n.pt")


def process_video(input_path: str, output_path: str):

    import cv2

    model = get_model()

    cap = cv2.VideoCapture(input_path)
    writer = None
    success = False

    try:

        if not cap.isOpened():
            raise ValueError("Unable to open uploaded video")

        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        if fps <= 0 or width <= 0 or height <= 0:
            raise ValueError("Invalid video properties")

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        writer = cv2.VideoWriter(
            output_path,
            fourcc,
            fps,
            (width, height)
        )

        if not writer.isOpened():
            raise ValueError("Unable to create output video")

        detections = Counter()
        total_frames = 0

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            results = model(frame, verbose=False)

            if results:

                result = results[0]

                if result.boxes is not None:

                    for class_id in result.boxes.cls.tolist():

                        class_name = model.names[int(class_id)]
                        detections[class_name] += 1

                annotated_frame = result.plot()

            else:
                annotated_frame = frame

            writer.write(annotated_frame)
            total_frames += 1

        if total_frames == 0:
            raise ValueError(
                "Uploaded video contains no readable frames"
            )

        success = True

        return {
            "total_frames": total_frames,
            "detected_objects": dict(detections),
            "output_video": output_path
        }

    finally:

        cap.release()

        if writer is not None:
            writer.release()

        # Remove incomplete output after releasing resources
        if not success:
            Path(output_path).unlink(missing_ok=True)
