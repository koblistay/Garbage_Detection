# API

## Health

```http
GET /health
```

## Create Detection

```http
POST /detections
Content-Type: multipart/form-data
```

Fields:

- `file`: image file.
- `latitude`: optional float.
- `longitude`: optional float.
- `meters_per_pixel`: optional float. Used to estimate real area and volume from bounding boxes.
- `source`: `upload`, `mobile`, or `drone`.

The backend sends `file` to the Roboflow Workflow input named `image`.

## List Detections

```http
GET /detections
```

## Map Points

```http
GET /detections/map
```
