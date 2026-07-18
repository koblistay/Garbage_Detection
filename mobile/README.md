# Mobile App

Recommended implementation: Flutter.

Minimum screens:

- Camera/upload screen.
- Current GPS location permission flow.
- Detection result screen.
- Map screen with dump site points and cleanup priority.
- Detection history list.

The app should send images to:

```text
POST /detections
```

Form fields:

- `file` - image file.
- `latitude` - optional GPS latitude.
- `longitude` - optional GPS longitude.
- `meters_per_pixel` - optional image scale for area/volume estimates.
- `source` - `mobile`.
