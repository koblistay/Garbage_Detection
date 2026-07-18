import argparse
from pathlib import Path

from ultralytics import YOLO


def predict(model_path: str, source: str) -> None:
    model = YOLO(model_path)
    model.predict(source=source, conf=0.25, save=True, project="ai/runs", name="predict")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run wildfire detection on an image or folder.")
    parser.add_argument("--model", default="ai/models/best.pt")
    parser.add_argument("--source", required=True)
    args = parser.parse_args()

    if not Path(args.model).exists():
        raise SystemExit(f"Model not found: {args.model}")

    predict(args.model, args.source)

