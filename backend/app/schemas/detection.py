from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DetectionRead(BaseModel):
    id: int
    image_path: str
    latitude: float | None
    longitude: float | None
    source: str
    detected_class: str
    confidence: float
    bbox_x1: float
    bbox_y1: float
    bbox_x2: float
    bbox_y2: float
    pixel_area: float
    estimated_area_m2: float | None
    estimated_volume_m3: float | None
    priority_score: float
    priority_level: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DetectionCreateResponse(BaseModel):
    image_path: str
    detections: list[DetectionRead]


class DetectionMapPoint(BaseModel):
    id: int
    latitude: float
    longitude: float
    detected_class: str
    confidence: float
    estimated_area_m2: float | None
    estimated_volume_m3: float | None
    priority_score: float
    priority_level: str
    source: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
