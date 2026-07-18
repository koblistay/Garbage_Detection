# Backend

FastAPI service for receiving images, running the Roboflow dump-site Workflow, estimating area/volume, and storing geolocated cleanup priorities.

## Run Locally

```bash
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload
```

Set `ROBOFLOW_API_KEY` in `.env` before sending images to `/detections`.

## API

- `GET /health` - server status.
- `POST /detections` - upload image with optional GPS coordinates and scale.
- `GET /detections` - list stored detections.
- `GET /detections/map` - return map-friendly cleanup points.
