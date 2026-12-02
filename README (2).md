# Lab 6 — Geometric transformations (variant 5)

Applies a 22° rotation and scale 0.72, then the nonlinear coordinate transform `i = sinh(x′), j = y′`. Coordinates are normalized around the image center and mapped back with `asinh`.

## Run

```text
python -m pip install -r requirements.txt
python main.py --input assets/source.png --output results
```

The program saves `affine.png` after rotation and scaling, and `result.png` after the nonlinear transform.
