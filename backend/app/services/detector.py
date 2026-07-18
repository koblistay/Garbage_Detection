from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeoutError
from pathlib import Path
from time import sleep
from typing import Any

from backend.app.core.config import settings


class RoboflowConfigurationError(RuntimeError):
    pass


class RoboflowInferenceError(RuntimeError):
    pass


class RoboflowResponseError(RuntimeError):
    pass


@dataclass(frozen=True)
class WastePrediction:
    detected_class: str
    confidence: float
    bbox: tuple[float, float, float, float]


class WasteDetector:
    def __init__(self) -> None:
        self._client = None

    def _load_client(self):
        if not settings.roboflow_api_key:
            raise RoboflowConfigurationError("ROBOFLOW_API_KEY is not configured.")

        if self._client is None:
            from inference_sdk import InferenceHTTPClient

            self._client = InferenceHTTPClient(
                api_url=settings.roboflow_api_url,
                api_key=settings.roboflow_api_key,
            )
        return self._client

    def predict(self, image_path: Path) -> list[WastePrediction]:
        workflow_result = self._run_workflow(image_path)
        return self._parse_predictions(workflow_result)

    def _run_workflow(self, image_path: Path) -> Any:
        client = self._load_client()
        last_error: Exception | None = None

        for attempt in range(settings.roboflow_max_retries + 1):
            try:
                return self._run_workflow_with_timeout(client, image_path)
            except Exception as error:  # noqa: BLE001
                last_error = error
                if attempt >= settings.roboflow_max_retries:
                    break
                sleep(2**attempt)

        raise RoboflowInferenceError(f"Roboflow workflow inference failed: {last_error}") from last_error

    def _run_workflow_with_timeout(self, client: Any, image_path: Path) -> Any:
        executor = ThreadPoolExecutor(max_workers=1)
        future = executor.submit(
            client.run_workflow,
            workspace_name=settings.roboflow_workspace_name,
            workflow_id=settings.roboflow_workflow_id,
            images={"image": str(image_path)},
            parameters={},
        )
        try:
            return future.result(timeout=settings.roboflow_timeout_seconds)
        except FutureTimeoutError as error:
            raise RoboflowInferenceError(
                f"Roboflow workflow inference timed out after {settings.roboflow_timeout_seconds} seconds."
            ) from error
        finally:
            executor.shutdown(wait=False, cancel_futures=True)

    def _parse_predictions(self, workflow_result: Any) -> list[WastePrediction]:
        output_payload = self._extract_output_payload(workflow_result)
        raw_predictions = self._extract_prediction_items(output_payload)

        predictions: list[WastePrediction] = []
        for item in raw_predictions:
            if not isinstance(item, dict):
                continue

            bbox = self._parse_bbox(item)
            if bbox is None:
                continue

            detected_class = str(item.get("class") or item.get("class_name") or item.get("label") or "waste")
            confidence = float(item.get("confidence") or item.get("conf") or item.get("score") or 0.0)
            predictions.append(WastePrediction(detected_class=detected_class, confidence=confidence, bbox=bbox))
        return predictions

    def _extract_output_payload(self, workflow_result: Any) -> Any:
        if not isinstance(workflow_result, list) or not workflow_result:
            raise RoboflowResponseError("Roboflow workflow response must be a non-empty list.")

        first_result = workflow_result[0]
        if not isinstance(first_result, dict):
            raise RoboflowResponseError("Roboflow workflow list entries must be dictionaries.")

        if settings.roboflow_predictions_output in first_result:
            return first_result[settings.roboflow_predictions_output]

        for payload in first_result.values():
            if isinstance(payload, (list, dict)):
                return payload

        raise RoboflowResponseError("Roboflow workflow response does not contain a prediction payload.")

    def _extract_prediction_items(self, payload: Any) -> list[Any]:
        if isinstance(payload, list):
            return payload

        if isinstance(payload, dict):
            for key in ("predictions", "detections", "objects"):
                value = payload.get(key)
                if isinstance(value, list):
                    return value

        raise RoboflowResponseError("Roboflow prediction payload does not contain a predictions list.")

    def _parse_bbox(self, item: dict[str, Any]) -> tuple[float, float, float, float] | None:
        if all(key in item for key in ("x1", "y1", "x2", "y2")):
            return float(item["x1"]), float(item["y1"]), float(item["x2"]), float(item["y2"])

        if all(key in item for key in ("x", "y", "width", "height")):
            x = float(item["x"])
            y = float(item["y"])
            width = float(item["width"])
            height = float(item["height"])
            return x - width / 2, y - height / 2, x + width / 2, y + height / 2

        bbox = item.get("bbox") or item.get("box")
        if isinstance(bbox, list) and len(bbox) == 4:
            return float(bbox[0]), float(bbox[1]), float(bbox[2]), float(bbox[3])

        return None


detector = WasteDetector()
