"""Inverse-mapped affine and sinh coordinate transforms, variant 5."""
from pathlib import Path
import argparse, math
from PIL import Image

def transform(source, angle=22.0, scale=0.72, nonlinear=False):
    """Rotate/scale about image center; optionally apply u=sinh(a)."""
    src=source.convert("RGB"); w,h=src.size
    out=Image.new("RGB",(w,h),(245,245,245)); sp=src.load(); dp=out.load()
    phi=math.radians(angle); c=math.cos(phi); s=math.sin(phi)
    for y in range(h):
        v=(y-h/2)/(h/2)
        for x in range(w):
            u=(x-w/2)/(w/2)
            if nonlinear:
                a=math.asinh(u)
                b=v
            else:
                a=u; b=v
            # Inverse of the forward affine map (scale after rotation).
            xr=(c*a+s*b)/scale
            yr=(-s*a+c*b)/scale
            sx=round(xr*w/2+w/2); sy=round(yr*h/2+h/2)
            if 0<=sx<w and 0<=sy<h:
                dp[x,y]=sp[sx,sy]
    return out

def run(input_path, output_dir):
    output_dir.mkdir(parents=True,exist_ok=True)
    src=Image.open(input_path).convert("RGB")
    affine=transform(src,nonlinear=False)
    warped=transform(src,nonlinear=True)
    affine.save(output_dir/"affine.png"); warped.save(output_dir/"result.png")
    return src,affine,warped

def main():
    p=argparse.ArgumentParser(description="ЛР6, вариант 5: поворот, масштабирование, sinh")
    p.add_argument("--input",type=Path,default=Path("assets/source.png"))
    p.add_argument("--output",type=Path,default=Path("results"))
    a=p.parse_args(); run(a.input,a.output)
    print(f"Изображения сохранены в {a.output.resolve()}")
if __name__=="__main__": main()
