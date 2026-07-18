import argparse
from pathlib import Path

from ultralytics import YOLO


def export_model(model_path: str, export_format: str) -> None:
    model = YOLO(model_path)
    model.export(format=export_format)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Export YOLO model for deployment.")
    parser.add_argument("--model", default="ai/models/best.pt")
    parser.add_argument("--format", default="onnx", choices=["onnx", "torchscript", "engine"])
    args = parser.parse_args()

    if not Path(args.model).exists():
        raise SystemExit(f"Model not found: {args.model}")

    export_model(args.model, args.format)

