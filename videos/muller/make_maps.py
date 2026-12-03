#!/usr/bin/env python3
"""Maps for the Müller video. Run with a python that has basemap (e.g. ~/mvenv/bin/python).
Coordinates approximate, for orientation only."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import maps as M
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "maps")
M.PLACES.update({"London": (51.51, -0.07), "Liverpool": (53.41, -2.99), "New York": (40.70, -74.01),
                 "_thames": (51.45, 1.5), "_channel": (50.3, -1.0), "_lizard": (49.7, -6.0),
                 "_malin": (55.6, -7.8), "_mid": (47.0, -40.0), "_mid2": (43.5, -60.0), "_nantucket": (40.3, -69.0),
                 "_irish": (52.5, -6.0), "_clear": (51.2, -10.0)})

def atlantic(path, steamer=True, sail=True):
    f, ax = M.fig()
    m = M.base(ax, projection="merc", llcrnrlat=33, urcrnrlat=60, llcrnrlon=-80, urcrnrlon=8)
    if sail:
        M.path(m, ["London", "_thames", "_channel", "_lizard", "_mid", "_nantucket", "New York"], M.BLUE, style="--")
    if steamer:
        M.path(m, ["Liverpool", "_irish", "_clear", "_mid2", "_nantucket", "New York"], M.RED)
    for n, dx, dy, ha in [("London", 0.8, -1.2, "left"), ("Liverpool", -0.8, 0.6, "right"), ("New York", 0.8, -1.6, "left")]:
        M.place(m, ax, n, dx, dy, size=24, ha=ha)
    y = 0.05
    if sail:
        ax.text(0.30, y + 0.06, "- - -  VICTORIA (sailing ship): London, 15 July  →  New York, 24 August", transform=ax.transAxes, fontsize=22, color=M.BLUE, family="serif")
    if steamer:
        ax.text(0.30, y, "——  CITY OF MANCHESTER (steamer): Liverpool, 20 July  →  New York, 5 August", transform=ax.transAxes, fontsize=22, color=M.RED, family="serif")
    M.save(f, path)

def line(path):
    """Schematic of the North London Railway stretch (not to scale)."""
    import matplotlib.patheffects as pe
    f, ax = M.fig(); ax.set_xlim(0, 19.2); ax.set_ylim(0, 10.8); ax.axis("off")
    st = [("Fenchurch Street", 14.5, 2.0), ("Stepney", 13.2, 3.4), ("Bow", 12.2, 5.0), ("Hackney Wick", 11.0, 6.8), ("Hackney", 8.6, 7.6), ("Highbury", 5.4, 7.9), ("Chalk Farm", 2.6, 7.4)]
    xs = [s[1] for s in st]; ys = [s[2] for s in st]
    ax.plot(xs, ys, color=M.COAST, lw=6, zorder=2)
    ax.plot([12.2, 11.0], [5.0, 6.8], color=M.RED, lw=8, zorder=3)
    for n, x, y in st:
        ax.plot(x, y, "o", ms=16, color=M.INK, zorder=4)
        ax.text(x + 0.35, y - 0.15, n, fontsize=26, color=M.INK, family="serif", zorder=5)
    ax.annotate("Thomas Briggs found on the line\nbetween Hackney Wick and Bow\n9 July 1864, about 10 p.m.", xy=(11.6, 5.9), xytext=(12.9, 5.55),
                fontsize=20, color=M.RED, family="serif", arrowprops=dict(arrowstyle="->", color=M.RED, lw=2))
    ax.text(0.6, 0.6, "NORTH LONDON RAILWAY  ·  schematic, not to scale", fontsize=20, color=M.DIM, family="serif")
    M.save(f, path)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    atlantic(f"{OUT}/map_race.png")
    atlantic(f"{OUT}/map_sail.png", steamer=False)
    line(f"{OUT}/map_line.png")
