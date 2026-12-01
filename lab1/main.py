from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
source = Image.open(HERE / "source_photo.png").convert("RGB")
w, h = source.size
pixels = source.load()
marks = [((0, 0), (255, 255, 127)),
         ((w // 2, 0), (255, 127, 255)),
         ((w // 2, h - 1), (127, 255, 255))]
for (x, y), color in marks:
    pixels[x, y] = color

source.save(HERE / "result.png")
# PBM P1 is a plain-text, one-bit format: 1 is black and 0 is white.
rows = []
for y in range(h):
    row = []
    for x in range(w):
        r, g, b = pixels[x, y]
        row.append("1" if (r * 299 + g * 587 + b * 114) // 1000 < 128 else "0")
    rows.append(" ".join(row))
for (x, y), _ in marks:
    row = rows[y].split()
    row[x] = "1"  # Render each assigned pixel as black in monochrome PBM.
    rows[y] = " ".join(row)
with (HERE / "result.pbm").open("w", encoding="ascii", newline="\n") as f:
    f.write(f"P1\n# Variant 5, text PBM\n{w} {h}\n")
    f.write("\n".join(rows) + "\n")
print(f"Saved result.png and result.pbm ({w}x{h})")
