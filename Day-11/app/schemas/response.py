from pydantic import BaseModel, Field
from typing import List


# Schema for individual object detection
class Detection(BaseModel):
    class_name: str = Field(alias="class")
    confidence: float
    bbox: List[float]


# Schema for complete prediction response
class PredictionResponse(BaseModel):
    detections: List[Detection]
    total: int