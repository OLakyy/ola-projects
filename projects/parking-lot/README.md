# Parking-lot layout generator

Generates a dimensioned parking layout as SVG: by default **200 spaces**
(2.5m × 5.0m each), 10 rows × 20, double-loaded blocks with 6.0m aisles,
on a 50m × 74m site — the layout originally delivered as a CAD (DXF)
drawing, reimplemented here as dependency-free Python.

## Run

```bash
python3 parking.py            # writes parking.svg (200 spaces)
python3 parking.py --rows 8 --cols 16 --out small.svg
```

No third-party packages required.
