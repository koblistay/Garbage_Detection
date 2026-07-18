# Datasets

Place dataset configuration and downloaded datasets here.

Expected YOLO dataset layout:

```text
ai/datasets/
  data.yaml
  train/
    images/
    labels/
  valid/
    images/
    labels/
  test/
    images/
    labels/
```

Example `data.yaml`:

```yaml
path: ai/datasets
train: train/images
val: valid/images
test: test/images

names:
  0: dump_site
  1: mixed_waste
  2: construction_waste
  3: plastic
  4: tires
  5: metal
  6: glass
  7: organic
```
