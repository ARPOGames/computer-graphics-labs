# Lab 7 — Image filtering (variant 5)

Calculates the difference between Gaussian low-pass results with σ = 1.0 and σ = 2.2. The final image uses the Roberts high-pass filter on the left half and Sobel on the right half.

## Run

```text
python -m pip install -r requirements.txt
python main.py --input assets/source.png --output results
```

Intermediate Gaussian images, their difference, individual Roberts and Sobel results, and the final comparison are saved to the output folder.
