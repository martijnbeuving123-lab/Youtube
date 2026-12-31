#!/usr/bin/env python3
"""Maps for the Kate Webster video (~/mvenv/bin/python). Coordinates approximate, for orientation only."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import maps as M

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "maps")
M.PLACES.update({"London": (51.46, -0.30), "Liverpool": (53.41, -2.99), "Wexford": (52.34, -6.46),
                 "Enniscorthy": (52.50, -6.56), "Killanne": (52.53, -6.75), "Dublin": (53.35, -6.26),
                 "Kingstown": (53.29, -6.13), "Holyhead": (53.31, -4.63),
                 "_mersey": (53.5, -3.6), "_irish": (53.0, -5.4), "_tuskar": (52.2, -6.2)})

def route(path):
    f, ax = M.fig()
    m = M.base(ax, projection="merc", llcrnrlat=50.9, urcrnrlat=54.6, llcrnrlon=-9.6, urcrnrlon=0.6, res="i")
    M.path(m, ["London", "Liverpool"], M.RED)
    M.path(m, ["Liverpool", "_mersey", "_irish", "_tuskar", "Wexford"], M.RED, style="--")
    M.path(m, ["Kingstown", "Holyhead", "London"], M.BLUE, style=":")
    for n, dx, dy, ha in [("London", 0.12, -0.18, "left"), ("Liverpool", 0.12, 0.08, "left"), ("Wexford", 0.12, -0.18, "left"),
                          ("Killanne", -0.12, 0.08, "right"), ("Kingstown", 0.12, 0.08, "left"), ("Holyhead", 0.1, 0.1, "left")]:
        M.place(m, ax, n, dx, dy, size=24, ha=ha)
    ax.text(0.04, 0.10, "——  18 March 1879: train to Liverpool, coal steamer to Wexford", transform=ax.transAxes, fontsize=22, color=M.RED, family="serif")
    ax.text(0.04, 0.05, "·······  after 29 March: back under arrest by Kingstown and Holyhead", transform=ax.transAxes, fontsize=22, color=M.BLUE, family="serif")
    M.save(f, path)

def wexford(path):
    f, ax = M.fig()
    m = M.base(ax, projection="merc", llcrnrlat=52.15, urcrnrlat=52.75, llcrnrlon=-7.3, urcrnrlon=-6.0, res="h")
    for n, dx, dy, ha in [("Killanne", -0.03, 0.02, "right"), ("Enniscorthy", 0.03, 0.01, "left"), ("Wexford", 0.03, -0.03, "left")]:
        M.place(m, ax, n, dx, dy, size=28, ha=ha)
    ax.text(0.04, 0.05, "County Wexford  ·  born Kate Lawler, Killanne, about 1849", transform=ax.transAxes, fontsize=22, color=M.INK, family="serif")
    M.save(f, path)

def thames(path, hi=None):
    """Schematic of the Thames from Twickenham to Hammersmith (not to scale)."""
    import numpy as np
    f, ax = M.fig(); ax.set_xlim(0, 19.2); ax.set_ylim(0, 10.8); ax.axis("off")
    xs = [1.0, 2.5, 4.0, 5.2, 6.8, 8.6, 10.2, 11.8, 13.4, 15.0, 16.6, 18.2]
    ys = [3.0, 3.6, 4.6, 6.0, 7.0, 6.6, 5.4, 4.4, 4.6, 6.0, 7.2, 7.6]
    ax.plot(xs, ys, color="#3a4a55", lw=40, solid_capstyle="round", zorder=1)
    pts = [("Twickenham", 1.6, 3.2, "above"), ("Richmond Bridge", 4.0, 4.6, "below"), ("Park Road, Richmond", 4.6, 6.6, "above"),
           ("Kew", 8.6, 6.6, "above"), ("Barnes railway bridge", 12.2, 4.4, "below"), ("Barnes", 13.4, 4.6, "above"), ("Hammersmith", 17.2, 7.45, "above")]
    for n, x, y, pos in pts:
        col = M.RED if hi and n in hi else M.INK
        ax.plot(x, y, "o", ms=16, color=col, zorder=4)
        ax.text(x, y + (0.7 if pos == "above" else -1.0), n, fontsize=26, color=col, family="serif", ha="center", zorder=5)
    if hi and "Richmond Bridge" in hi and "Barnes railway bridge" in hi:
        ax.annotate("", xy=(11.9, 4.9), xytext=(4.4, 5.2), arrowprops=dict(arrowstyle="->", color=M.RED, lw=3, connectionstyle="arc3,rad=-0.35"))
        ax.text(9.6, 1.7, "4 March: a box into the river  ·  5 March: a box found, about five miles downstream", fontsize=22, color=M.RED, family="serif", ha="center")
    ax.text(0.6, 0.6, "THE THAMES, TWICKENHAM TO HAMMERSMITH  ·  schematic, not to scale", fontsize=20, color=M.DIM, family="serif")
    M.save(f, path)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    thames(f"{OUT}/map_thames.png")
    thames(f"{OUT}/map_thames_box.png", hi={"Richmond Bridge", "Barnes railway bridge"})
    route(f"{OUT}/map_route.png")
    wexford(f"{OUT}/map_wexford.png")
