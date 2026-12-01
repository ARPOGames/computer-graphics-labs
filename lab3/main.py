from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent

def dda(p0, p1):
    x0, y0 = p0; x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    n = max(abs(dx), abs(dy))
    if n == 0: return [(round(x0), round(y0))]
    return [(round(x0 + i * dx / n), round(y0 + i * dy / n)) for i in range(n + 1)]

def bresenham(p0, p1, integer=False):
    x0, y0 = p0; x1, y1 = p1
    steep = abs(y1 - y0) > abs(x1 - x0)
    if steep: x0, y0, x1, y1 = y0, x0, y1, x1
    if x0 > x1: x0, y0, x1, y1 = x1, y1, x0, y0
    dx, dy = x1 - x0, abs(y1 - y0)
    step = 1 if y0 < y1 else -1
    err = 2 * dy - dx if integer else dx / 2
    x, y, pts = x0, y0, []
    for _ in range(dx + 1):
        pts.append((y, x) if steep else (x, y))
        if integer:
            if err >= 0: y += step; err -= 2 * dx
            err += 2 * dy
        else:
            err -= dy
            if err < 0: y += step; err += dx
        x += 1
    return pts

im = Image.new("RGB", (1200, 390), "white")
methods = [(dda, "DDA"),
           (lambda a, b: bresenham(a, b), "Bresenham (float)"),
           (lambda a, b: bresenham(a, b, True), "Bresenham (integer)"),
           (None, "Built-in")]
color, radius, cy = (55, 105, 155), 100, 205
for index, (algorithm, label) in enumerate(methods):
    cx = 150 + 300 * index
    d = ImageDraw.Draw(im)
    d.ellipse((cx-radius, cy-radius, cx+radius, cy+radius), outline=color, width=2)
    ends = [(cx, cy-radius), (cx-round(radius*.866), cy+round(radius*.5)),
            (cx+round(radius*.866), cy+round(radius*.5))]
    for end in ends:
        if algorithm is None: d.line(((cx, cy), end), fill=color, width=1)
        else:
            for x, y in algorithm((cx, cy), end):
                if 0 <= x < im.width and 0 <= y < im.height: im.putpixel((x, y), color)
    d.text((cx-85, 350), label, fill=(35, 35, 35))
im.save(HERE / "result.png")
print("Saved result.png")
