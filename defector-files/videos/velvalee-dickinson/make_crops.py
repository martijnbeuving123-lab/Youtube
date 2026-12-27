"""Our crops of archive images for the Velvalee Dickinson video (percent boxes x, y, w, h). Run from anywhere."""
import os
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)) + "/assets/img/"
CROPS = {
    "x_face": ("mugshot", (5, 3, 70, 58)),        # her face, FBI photograph
    "x_placard": ("mugshot", (52, 64, 48, 36)),    # the FBI NYC placard, January 24 1944
    "x_sign": ("dollshop", (0, 0, 100, 45)),       # the VELVALEE DICKINSON sign, 718
    "x_window": ("dollshop", (2, 38, 70, 62)),     # the shop window
    "x_sacramento": ("sacramento", (8, 8, 42, 84)),  # left half of the stereo card
    "x_yard": ("pugetsound_yard", (27, 12, 58, 78)),  # the photo board, Puget Sound Navy Yard
    "x_shaw_fire": ("shaw_ablaze", (20, 15, 70, 60)),
}
for out, (src, (x, y, w, h)) in CROPS.items():
    if not os.path.exists(D + src + ".jpg"):
        print("missing", src); continue
    im = Image.open(D + src + ".jpg").convert("RGB")
    W, H = im.size
    c = im.crop((int(W * x / 100), int(H * y / 100), int(W * (x + w) / 100), int(H * (y + h) / 100)))
    if c.width < 1280:
        c = c.resize((1280, int(c.height * 1280 / c.width)), Image.LANCZOS)
    c.save(D + out + ".jpg", quality=92)
    print(out, c.size)
