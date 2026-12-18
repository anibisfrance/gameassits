from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
import math
OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

def save(name, size, draw_fn):
    im = Image.new("RGBA", size, (27,16,53,255))
    d = ImageDraw.Draw(im)
    draw_fn(d, *size)
    im = im.filter(ImageFilter.UnsharpMask(radius=1, percent=140, threshold=3))
    im.save(OUT/name, "PNG", optimize=True)

def rook(d,w,h):
    cx,cy=w//2,h//2
    d.ellipse((cx-90,cy+80,cx+90,cy+130), fill=(37,244,238), outline=(255,210,63), width=8)
    d.rounded_rectangle((cx-70,cy-110,cx+70,cy+70), 28, fill=(255,210,63), outline=(255,62,165), width=8)
    d.ellipse((cx-62,cy-175,cx+62,cy-45), fill=(244,241,232), outline=(37,244,238), width=8)
    d.ellipse((cx-105,cy-155,cx-55,cy-100), fill=(37,244,238), outline=(255,62,165), width=7)
    d.ellipse((cx+55,cy-155,cx+105,cy-100), fill=(37,244,238), outline=(255,62,165), width=7)
    d.rectangle((cx-36,cy-120,cx+36,cy-105), fill=(27,16,53))
    d.line((cx-35,cy-20,cx-105,cy+110), fill=(244,241,232), width=18)
    d.line((cx+35,cy-20,cx+105,cy+110), fill=(244,241,232), width=18)

def docks(d,w,h):
    for y in range(0,h,70):
        d.rectangle((0,y,w,y+65), fill=((45+y//3)%120,40,100), outline=(37,244,238), width=3)
    d.rectangle((w//2-30,80,w//2+30,h-60), fill=(255,62,165), outline=(255,210,63), width=7)
    d.line((w//2-260,100,w//2+260,100), fill=(37,244,238), width=20)
    d.line((w//2-260,100,w//2-190,250), fill=(37,244,238), width=14)
    d.line((w//2+260,100,w//2+190,250), fill=(37,244,238), width=14)
    d.rectangle((0,h-100,w,h), fill=(34,27,65))
    for i in range(12):
        x=i*w//12; d.line((x,h-100,x+40,h), fill=(255,210,63), width=3)

def props(d,w,h):
    cx,cy=w//2,h//2
    d.ellipse((cx-170,cy+50,cx+170,cy+105), fill=(37,244,238), outline=(255,62,165), width=10)
    d.rectangle((cx-105,cy-65,cx+105,cy+50), fill=(255,210,63), outline=(255,62,165), width=8)
    d.ellipse((cx-55,cy-170,cx+55,cy-65), fill=(61,220,132), outline=(244,241,232), width=7)
    d.polygon([(cx+180,cy-40),(cx+280,cy-40),(cx+280,cy+40),(cx+180,cy+40)], fill=(255,62,165))
    d.polygon([(cx+280,cy-75),(cx+360,cy),(cx+280,cy+75)], fill=(255,210,63))

save("rook.png",(512,512),rook)
save("neon_docks.png",(1024,576),docks)
save("props.png",(768,512),props)
