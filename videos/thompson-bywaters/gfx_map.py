"""Schematic map of Ilford and East London (ours; positions approximate, not to scale)."""
from gfx_lib import *

PLACES = {"Ilford station": (0.070, 51.559), "Belgrave Road": (0.058, 51.565), "41 Kensington Gardens": (0.052, 51.569),
          "Upper Norwood": (-0.088, 51.418), "Tilbury": (0.360, 51.462), "City of London": (-0.092, 51.515),
          "Shaftesbury Avenue": (-0.130, 51.512), "Holloway": (-0.120, 51.556), "Pentonville": (-0.117, 51.545),
          "Old Bailey": (-0.102, 51.515), "Manor Park": (0.045, 51.553), "Fenchurch Street": (-0.079, 51.511),
          "Liverpool Street": (-0.081, 51.518)}


def xy(lon, lat):
    return 260 + (lon + 0.20) / 0.62 * 1400, 960 - (lat - 51.40) / 0.20 * 820


def map_card(name, show, route=None, title="", hi=None, foot="schematic · positions approximate", places=None, regions=True):
    P_ = dict(PLACES, **(places or {}))
    img, d = canvas()
    if title:
        label(d, title, 70)
    if regions: d.text(xy(0.20, 51.59), "ESSEX", font=font(MONO_B, 40), fill=DIM)
    if regions: d.text(xy(-0.19, 51.45), "LONDON", font=font(MONO_B, 40), fill=DIM)
    if route:
        d.line([xy(*P_[r]) for r in route], fill=ACCENT, width=8)
    for n in show:
        x, y = xy(*P_[n])
        col = ACCENT if n == hi else INK
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=col)
        d.text((x + 26, y - 30), n, font=font(SERIF_B, 44), fill=col)
    centered(d, 1010, foot, font(SERIF_I, 30), DIM)
    save(img, name)
