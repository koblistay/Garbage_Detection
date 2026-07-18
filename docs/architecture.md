# Architecture

```text
Mobile app / Drone
        |
        v
FastAPI backend
        |
        +--> Roboflow Workflow dump and waste detector
        |
        +--> area, volume, and pickup priority estimator
        |
        +--> PostgreSQL/PostGIS
        |
        +--> image storage
```

## Data Flow

1. Client captures image and GPS location.
2. Client uploads image to backend.
3. Backend saves the image.
4. Backend runs Roboflow Workflow inference.
5. Backend estimates pixel area, real area, approximate volume, and cleanup priority.
6. Backend stores bounding boxes, class names, confidence, source, location, and estimates.
7. Mobile app requests map points from `/detections/map`.
