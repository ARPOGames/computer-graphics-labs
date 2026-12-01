from pathlib import Path
import math
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
source = Image.open(HERE / "source_photo.png").convert("RGB")
W, H, R = 1600, 900, 180
out = Image.new("RGB", (W, H), "white")
src_px, dst_px = source.load(), out.load()
sx, sy, dx, dy = source.width // 2, source.height // 2, W // 2, H // 2
for oy in range(-R, R + 1):
    for ox in range(-R, R + 1):
        if ox * ox + oy * oy <= R * R:
            ix, iy = sx + ox, sy + oy
            if 0 <= ix < source.width and 0 <= iy < source.height:
                dst_px[dx + ox, dy + oy] = src_px[ix, iy]

d = ImageDraw.Draw(out)
d.ellipse((dx - R, dy - R, dx + R, dy + R), outline=(30, 95, 150), width=2)
ox, oy = 1200, 450
d.line((ox - 220, oy, ox + 220, oy), fill=(80, 80, 80), width=2)
d.line((ox, oy + 190, ox, oy - 250), fill=(80, 80, 80), width=2)
points = [(ox + i, oy - round(math.exp(i / 100) * 30)) for i in range(-220, 221)]
d.line(points, fill=(190, 55, 55), width=3)
d.text((ox - 210, oy + 18), "-2", fill=(50, 50, 50))
d.text((ox + 195, oy + 18), "2", fill=(50, 50, 50))
d.text((ox + 12, oy - 245), "y = exp(x)", fill=(150, 40, 40))
out.save(HERE / "result.png")
print("Saved result.png (1600x900)")
