# DumpVision

AI system for detecting illegal dump sites, classifying waste, estimating occupied area and approximate volume, and prioritizing cleanup.

The project is split into four parts:

- `ai/` - model training, validation, and local prediction scripts.
- `backend/` - FastAPI server for image upload, inference, storage, and map data.
- `drone/` - future drone telemetry and image upload clients.
- `mobile/` - mobile application notes and API contract.

## Main Stack

- Python 3.11+
- FastAPI
- Roboflow Workflows
- Roboflow `inference-sdk`
- PostgreSQL + PostGIS
- SQLAlchemy
- Docker Compose
- Flutter for the mobile app
- MAVSDK-Python for future drone integration

## Quick Start

Create a local environment:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
```

Copy environment settings:

```bash
copy .env.example .env
```

Run the backend:

```bash
uvicorn backend.app.main:app --reload
```

Open API docs:

```text
http://127.0.0.1:8000/docs
```

## First Milestone

1. Collect images of dump sites, construction waste, plastic, tires, metal, glass, organic waste, and mixed waste.
2. Annotate images with classes like `dump_site`, `plastic`, `tires`, `construction_waste`, `metal`, `glass`, and `organic`.
3. Publish the Roboflow Workflow.
4. Put `ROBOFLOW_API_KEY` into `.env`.
5. Start the backend and send images to `POST /detections`.

## Roboflow Workflow

The backend runs this Roboflow Workflow:

```text
waste-dump-vwaste-dump-davju-1-rfdetr-small-t1-logic
```

Required `.env` values:

```env
ROBOFLOW_API_KEY=your_roboflow_api_key
ROBOFLOW_API_URL=https://serverless.roboflow.com
ROBOFLOW_WORKSPACE_NAME=vladimirs-workspace-siake
ROBOFLOW_WORKFLOW_ID=waste-dump-vwaste-dump-davju-1-rfdetr-small-t1-logic
ROBOFLOW_PREDICTIONS_OUTPUT=predictions
```

The workflow input is `image`. The published workflow output is `predictions`.

During integration, the published workflow failed on Roboflow with this external configuration issue: the `model` step binds `model_id`, but the child workflow accepts only `class_agnostic_nms`, `confidence`, `image`, `iou_threshold`, and `max_detections`. Fix and publish the workflow in Roboflow if live calls still fail.

## Estimation Logic

The backend stores:

- detected waste class;
- model confidence;
- bounding box;
- pixel area;
- estimated real area in square meters when `meters_per_pixel` is provided;
- estimated volume in cubic meters;
- cleanup priority score and level.
