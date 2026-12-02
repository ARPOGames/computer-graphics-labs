# Lab 5 — Pixel transformations (variant 5)

Raises contrast for pixels whose HSV brightness is above 20%, then combines the image and a second layer with the Multiply blend mode.

## Run

From this folder, install dependencies and start the GUI:

```text
python -m pip install -r requirements.txt
python main.py --gui
```

The command line version is also available:

```text
python main.py --input assets/source.png --overlay assets/overlay.png --output results
```

The program saves `contrast.png` and `result.png` to the output folder.
