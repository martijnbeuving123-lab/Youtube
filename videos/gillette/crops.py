"""Crops of the downloaded pictures and newspaper pages into render-ready images. Arg: folder with the hi-res newspaper pages."""
import sys, os
from PIL import Image, ImageOps, ImageFilter, ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True
P = sys.argv[1]; A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets/img")
def cut(src, dst, box, up=1.0, blur=0, paper=True):
    im = Image.open(src).convert("RGB"); w, h = im.size
    im = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if paper: im = ImageOps.autocontrast(im.convert("L"), cutoff=(1, 3)).convert("RGB")
    if im.width < 1500: up = max(up, 1500/im.width) if up != 1.0 else up
    if up != 1.0: im = im.resize((int(im.width*up), int(im.height*up)), Image.LANCZOS)
    im.save(f"{A}/{dst}.jpg", quality=93)
pg = lambda k: f"{P}/{k}.jpg"
