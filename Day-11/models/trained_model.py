from ultralytics import YOLO
from pathlib import Path
import torch
import cv2
import shutil
import gc

# Models directory
MODEL_DIR = Path(__file__).resolve().parent

if __name__ == "__main__":

    # Limit CPU threads
    torch.set_num_threads(2)
    cv2.setNumThreads(1)

    gc.collect()

    # Load previously trained custom model
    model = YOLO(str(MODEL_DIR / "best.pt"))

    # Further train custom model
    model.train(
        data="signature.yaml",
        epochs=10,
        imgsz=256,
        batch=1,
        device="cpu",
        workers=0,
        cache=False,
        freeze=10,
        mosaic=0.0,
        optimizer="AdamW",
        lr0=0.001,
        patience=5,
        plots=False,
        val=True,
        save=True,
        project=str(MODEL_DIR / "training"),
        name="signature_improved"
    )

    # Save improved model separately
    shutil.copy2(
        model.trainer.best,
        MODEL_DIR / "best_improved.pt"
    )

    print("Custom model training completed!")
    print("Improved model saved successfully!")