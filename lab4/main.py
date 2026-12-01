from pathlib import Path
import math
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
im = Image.new("RGB", (800, 700), "white")
cx, base, R, r = 400, 330, 240, 80
colors = [(60, 120, 190), (195, 80, 80), (65, 150, 105), (110, 110, 110)]

def semicircle(xc, yc, radius, upper, color, method):
    px = Image.new("RGB", im.size, "white").load()
    if method == "equation":
        for x in range(-radius, radius + 1):
            y = round(math.sqrt(max(0, radius*radius - x*x)))
            for yy in {y, -y}:
                if 0 <= xc+x < im.width and 0 <= yc+yy < im.height: px[xc+x, yc+yy] = color
    elif method == "parametric":
        n = max(360, round(4*math.pi*radius))
        for i in range(n):
            a = 2*math.pi*i/n
            x, y = round(xc+radius*math.cos(a)), round(yc+radius*math.sin(a))
            if 0 <= x < im.width and 0 <= y < im.height: px[x,y] = color
    else:
        x, y, d = 0, radius, 3-2*radius
        while x <= y:
            for a,b in ((x,y),(y,x),(-x,y),(-y,x),(x,-y),(y,-x),(-x,-y),(-y,-x)):
                xx, yy = xc+a, yc+b
                if 0 <= xx < im.width and 0 <= yy < im.height: px[xx,yy] = color
            if d < 0: d += 4*x+6
            else: d += 4*(x-y)+10; y -= 1
            x += 1
    dst = im.load()
    for yy in range(max(0, yc-radius), min(im.height, yc+radius+1)):
        if (yy < yc if upper else yy > yc):
            for xx in range(max(0, xc-radius), min(im.width, xc+radius+1)):
                if px[xx,yy] != (255,255,255): dst[xx,yy] = color

side = (R-r)//2
semicircle(cx, base, R, True, colors[0], "equation")
semicircle(cx-(R+r)//2, base, side, True, colors[1], "parametric")
semicircle(cx+(R+r)//2, base, side, True, colors[2], "bresenham")
ImageDraw.Draw(im).arc((cx-r,base-r,cx+r,base+r), 0, 180, fill=colors[3], width=2)
im.save(HERE / "result.png")
print("Saved result.png")
