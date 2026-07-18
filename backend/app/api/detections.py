from typing import Annotated

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.db.models import Detection
from backend.app.schemas.detection import DetectionCreateResponse, DetectionMapPoint, DetectionRead
from backend.app.services.detector import (
    RoboflowConfigurationError,
    RoboflowInferenceError,
    RoboflowResponseError,
    detector,
)
from backend.app.services.estimator import estimate_waste
from backend.app.services.storage import save_upload_file

router = APIRouter(prefix="/detections", tags=["detections"])


@router.post("", response_model=DetectionCreateResponse)
async def create_detection(
    file: Annotated[UploadFile, File()],
    latitude: Annotated[float | None, Form()] = None,
    longitude: Annotated[float | None, Form()] = None,
    meters_per_pixel: Annotated[float | None, Form()] = None,
    source: Annotated[str, Form()] = "upload",
    db: Session = Depends(get_db),
) -> DetectionCreateResponse:
    image_path = await save_upload_file(file)
    try:
        predictions = detector.predict(image_path)
    except RoboflowConfigurationError as error:
        raise HTTPException(status_code=500, detail=str(error)) from error
    except RoboflowInferenceError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error
    except RoboflowResponseError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error

    records: list[Detection] = []
    for prediction in predictions:
        estimate = estimate_waste(prediction, meters_per_pixel)
        record = Detection(
            image_path=str(image_path),
            latitude=latitude,
            longitude=longitude,
            source=source,
            detected_class=prediction.detected_class,
            confidence=prediction.confidence,
            bbox_x1=prediction.bbox[0],
            bbox_y1=prediction.bbox[1],
            bbox_x2=prediction.bbox[2],
            bbox_y2=prediction.bbox[3],
            pixel_area=estimate.pixel_area,
            estimated_area_m2=estimate.estimated_area_m2,
            estimated_volume_m3=estimate.estimated_volume_m3,
            priority_score=estimate.priority_score,
            priority_level=estimate.priority_level,
        )
        db.add(record)
        records.append(record)

    db.commit()
    for record in records:
        db.refresh(record)

    return DetectionCreateResponse(
        image_path=str(image_path),
        detections=[DetectionRead.model_validate(record) for record in records],
    )


@router.get("", response_model=list[DetectionRead])
def list_detections(db: Session = Depends(get_db)) -> list[DetectionRead]:
    records = db.query(Detection).order_by(Detection.created_at.desc()).limit(200).all()
    return [DetectionRead.model_validate(record) for record in records]


@router.get("/map", response_model=list[DetectionMapPoint])
def list_detection_map_points(db: Session = Depends(get_db)) -> list[DetectionMapPoint]:
    records = (
        db.query(Detection)
        .filter(Detection.latitude.isnot(None), Detection.longitude.isnot(None))
        .order_by(Detection.created_at.desc())
        .limit(500)
        .all()
    )
    return [DetectionMapPoint.model_validate(record) for record in records]
