"""Schematic map of north-west Essex and London (ours; positions approximate, not to scale)."""
from gfx_lib import *

PLACES = {"Clavering": (0.140, 51.965), "Saffron Walden": (0.243, 52.023), "Stansted": (0.200, 51.900), "Newport": (0.215, 51.985),
          "Chelmsford": (0.470, 51.735), "London": (-0.083, 51.518), "Quendon": (0.195, 51.950), "Bishop's Stortford": (0.159, 51.872)}


def xy(lon, lat):
    return 300 + (lon + 0.25) / 0.85 * 1300, 960 - (lat - 51.45) / 0.65 * 800


def map_card(name, show, route=None, title="", hi=None, foot="schematic · positions approximate"):
    img, d = canvas()
    if title:
        label(d, title, 70)
    d.text(xy(0.30, 51.62), "ESSEX", font=font(MONO_B, 40), fill=DIM)
    d.text(xy(-0.22, 51.95), "HERTFORDSHIRE", font=font(MONO_B, 32), fill=DIM)
    if route:
        d.line([xy(*PLACES[r]) for r in route], fill=ACCENT, width=8)
    for n in show:
        x, y = xy(*PLACES[n])
        col = ACCENT if n == hi else INK
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=col)
        d.text((x + 26, y - 30), n, font=font(SERIF_B, 48), fill=col)
    centered(d, 1010, foot, font(SERIF_I, 30), DIM)
    save(img, name)
