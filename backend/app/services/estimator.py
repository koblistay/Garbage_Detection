from dataclasses import dataclass

from backend.app.services.detector import WastePrediction


HEIGHT_FACTORS_M = {
    "dump_site": 0.8,
    "mixed_waste": 0.7,
    "construction_waste": 0.9,
    "tires": 0.6,
    "plastic": 0.35,
    "metal": 0.45,
    "glass": 0.25,
    "organic": 0.4,
}

CLASS_RISK_WEIGHTS = {
    "dump_site": 1.0,
    "mixed_waste": 0.9,
    "construction_waste": 0.85,
    "tires": 0.8,
    "metal": 0.65,
    "plastic": 0.6,
    "glass": 0.55,
    "organic": 0.45,
}


@dataclass(frozen=True)
class WasteEstimate:
    pixel_area: float
    estimated_area_m2: float | None
    estimated_volume_m3: float | None
    priority_score: float
    priority_level: str


def estimate_waste(prediction: WastePrediction, meters_per_pixel: float | None) -> WasteEstimate:
    x1, y1, x2, y2 = prediction.bbox
    pixel_area = max(0.0, x2 - x1) * max(0.0, y2 - y1)

    estimated_area_m2 = None
    estimated_volume_m3 = None
    if meters_per_pixel and meters_per_pixel > 0:
        estimated_area_m2 = pixel_area * meters_per_pixel * meters_per_pixel
        height_factor = HEIGHT_FACTORS_M.get(prediction.detected_class, 0.5)
        estimated_volume_m3 = estimated_area_m2 * height_factor

    priority_score = _priority_score(
        detected_class=prediction.detected_class,
        confidence=prediction.confidence,
        estimated_area_m2=estimated_area_m2,
        estimated_volume_m3=estimated_volume_m3,
    )

    return WasteEstimate(
        pixel_area=pixel_area,
        estimated_area_m2=estimated_area_m2,
        estimated_volume_m3=estimated_volume_m3,
        priority_score=priority_score,
        priority_level=_priority_level(priority_score),
    )


def _priority_score(
    detected_class: str,
    confidence: float,
    estimated_area_m2: float | None,
    estimated_volume_m3: float | None,
) -> float:
    class_weight = CLASS_RISK_WEIGHTS.get(detected_class, 0.5)
    area_component = min((estimated_area_m2 or 0.0) / 100.0, 1.0)
    volume_component = min((estimated_volume_m3 or 0.0) / 80.0, 1.0)
    score = (0.35 * class_weight) + (0.25 * confidence) + (0.2 * area_component) + (0.2 * volume_component)
    return round(score * 100.0, 2)


def _priority_level(score: float) -> str:
    if score >= 75:
        return "critical"
    if score >= 55:
        return "high"
    if score >= 35:
        return "medium"
    return "low"
