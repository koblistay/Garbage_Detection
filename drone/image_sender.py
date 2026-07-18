import argparse
from pathlib import Path

import requests


def send_image(api_url: str, image_path: Path, latitude: float | None, longitude: float | None) -> None:
    data = {"source": "drone"}
    if latitude is not None:
        data["latitude"] = str(latitude)
    if longitude is not None:
        data["longitude"] = str(longitude)

    with image_path.open("rb") as image_file:
        response = requests.post(
            f"{api_url.rstrip('/')}/detections",
            files={"file": (image_path.name, image_file, "image/jpeg")},
            data=data,
            timeout=30,
        )
    response.raise_for_status()
    print(response.json())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Send a drone image to the wildfire detection API.")
    parser.add_argument("--api-url", default="http://127.0.0.1:8000")
    parser.add_argument("--image", required=True)
    parser.add_argument("--lat", type=float)
    parser.add_argument("--lon", type=float)
    args = parser.parse_args()

    send_image(args.api_url, Path(args.image), args.lat, args.lon)

