import cv2
import time
from app.services.detector import detect_objects


def process_video(input_path, output_path, update_progress=None):

    start_time = time.perf_counter()

    # Open input video
    cap = cv2.VideoCapture(str(input_path))
    writer = None

    try:
        if not cap.isOpened():
            raise ValueError("Unable to open video file")

        # Get video properties
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        if fps <= 0 or width <= 0 or height <= 0:
            raise ValueError("Invalid or corrupted video")

        # Read first frame
        ret, frame = cap.read()

        if not ret:
            raise ValueError("Video is empty or corrupted")

        # Create output video
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        writer = cv2.VideoWriter(
            str(output_path),
            fourcc,
            fps,
            (width, height)
        )

        if not writer.isOpened():
            raise RuntimeError("Unable to create output video")

        processed_frames = 0
        total_detections = 0

        # Process every frame
        while ret:

            annotated_frame, detection_count = detect_objects(frame)

            processed_frames += 1
            total_detections += detection_count

            # Display frame number
            cv2.putText(
                annotated_frame,
                f"Frame: {processed_frames}/{total_frames}",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            # Save processed frame
            writer.write(annotated_frame)

            # Update processing progress
            if update_progress and total_frames > 0:
                progress = min(
                    99,
                    int(processed_frames / total_frames * 100)
                )

                update_progress(progress)

            # Read next frame
            ret, frame = cap.read()

    finally:
        # Release resources
        cap.release()

        if writer is not None:
            writer.release()

    # Calculate statistics
    processing_time = time.perf_counter() - start_time

    average_fps = (
        processed_frames / processing_time
        if processing_time > 0 else 0
    )

    return {
        "total_frames": total_frames,
        "processed_frames": processed_frames,
        "total_detections": total_detections,
        "average_fps": round(average_fps, 2),
        "processing_time": round(processing_time, 2)
    }