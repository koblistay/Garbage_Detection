# Drone

Future drone integration lives here.

Planned flow:

1. Drone captures image frames.
2. Companion computer reads GPS telemetry.
3. Client sends image + latitude + longitude + scale to `POST /detections`.
4. Backend stores dump detections, waste classes, area, volume, and cleanup priority.

Recommended stack:

- MAVSDK-Python
- MAVLink
- PX4 or ArduPilot
- Raspberry Pi, Jetson Nano, or Jetson Orin Nano
