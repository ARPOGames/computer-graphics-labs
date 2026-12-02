"""Difference of Gaussians, Roberts and Sobel high-pass filters, variant 5."""
from pathlib import Path
import argparse
from PIL import Image, ImageFilter, ImageChops, ImageEnhance

def convolve(gray, kernel):
    # Pillow's native convolution keeps the pixel loops in optimized code.
    flat=[value for row in kernel for value in row]
    scale=max(1, sum(abs(value) for value in flat)//2)
    positive=gray.filter(ImageFilter.Kernel(
        (3,3),flat,scale=scale,offset=128))
    reverse=[-value for value in flat]
    negative=gray.filter(ImageFilter.Kernel(
        (3,3),reverse,scale=scale,offset=128))
    return ImageChops.difference(positive,negative)

def magnitude(a,b):
    # The clipped sum is an efficient approximation to Euclidean magnitude.
    return ImageChops.add(a,b)

def roberts(gray):
    gx=convolve(gray,[[1,0,0],[0,-1,0],[0,0,0]])
    gy=convolve(gray,[[0,1,0],[-1,0,0],[0,0,0]])
    return magnitude(gx,gy)

def sobel(gray):
    gx=convolve(gray,[[-1,0,1],[-2,0,2],[-1,0,1]])
    gy=convolve(gray,[[-1,-2,-1],[0,0,0],[1,2,1]])
    return magnitude(gx,gy)

def run(input_path, output_dir):
    output_dir.mkdir(parents=True,exist_ok=True)
    source=Image.open(input_path).convert("RGB")
    gray=source.convert("L")
    g1=gray.filter(ImageFilter.GaussianBlur(radius=1.0))
    g2=gray.filter(ImageFilter.GaussianBlur(radius=2.2))
    dog=ImageChops.difference(g1,g2)
    if dog.getbbox(): dog=ImageEnhance.Contrast(dog).enhance(3.0)
    edges_r=roberts(gray); edges_s=sobel(gray)
    g1.save(output_dir/"gaussian_sigma_1.png")
    g2.save(output_dir/"gaussian_sigma_2_2.png")
    dog.save(output_dir/"gaussian_difference.png")
    edges_r.save(output_dir/"roberts.png"); edges_s.save(output_dir/"sobel.png")
    # Required spatial comparison: Roberts on left half, Sobel on right half.
    combined=Image.new("L",gray.size,0)
    cp=combined.load(); rp=edges_r.load(); sp=edges_s.load()
    mid=gray.width//2
    for y in range(gray.height):
        for x in range(gray.width): cp[x,y]=rp[x,y] if x<mid else sp[x,y]
    combined.convert("RGB").save(output_dir/"result.png")
    return source,g1,g2,dog,edges_r,edges_s,combined

def main():
    p=argparse.ArgumentParser(description="ЛР7, вариант 5: гауссианы, Робертс, Собел")
    p.add_argument("--input",type=Path,default=Path("assets/source.png"))
    p.add_argument("--output",type=Path,default=Path("results"))
    a=p.parse_args(); run(a.input,a.output)
    print(f"Изображения сохранены в {a.output.resolve()}")
if __name__=="__main__": main()
