from pathlib import Path

from ultralytics import YOLO


def train(data_yaml: str = "ai/datasets/data.yaml", base_model: str = "yolov8n.pt") -> None:
    model = YOLO(base_model)
    model.train(
        data=data_yaml,
        epochs=50,
        imgsz=640,
        project="ai/runs",
        name="dumpvision-detector",
    )


if __name__ == "__main__":
    if not Path("ai/datasets/data.yaml").exists():
        raise SystemExit("Create ai/datasets/data.yaml before training.")
    train()
