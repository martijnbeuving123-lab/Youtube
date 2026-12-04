#!/usr/bin/env python3
"""Maps for the Road Hill House video (~/mvenv/bin/python). Coordinates approximate, for orientation only."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import maps as M

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "maps")
M.PLACES.update({"London": (51.51, -0.13), "Road": (51.285, -2.33), "Trowbridge": (51.32, -2.21),
                 "Frome": (51.23, -2.32), "Bath": (51.38, -2.36), "Devizes": (51.35, -1.99),
                 "Brighton": (50.82, -0.14), "Salisbury": (51.07, -1.79)})

def england(path, route=True):
    f, ax = M.fig()
    m = M.base(ax, projection="merc", llcrnrlat=50.3, urcrnrlat=52.2, llcrnrlon=-3.6, urcrnrlon=0.9, res="h")
    if route:
        M.path(m, ["London", "Road"], M.RED, style="--")
    for n, dx, dy, ha in [("London", 0.05, 0.06, "left"), ("Road", -0.06, -0.12, "right"), ("Bath", -0.05, 0.05, "right"),
                          ("Devizes", 0.05, 0.04, "left"), ("Brighton", 0.05, -0.12, "left")]:
        M.place(m, ax, n, dx, dy, size=24, ha=ha)
    ax.text(0.03, 0.05, "Road, on the Wiltshire–Somerset border  ·  about 100 miles from Scotland Yard", transform=ax.transAxes,
            fontsize=22, color=M.INK, family="serif")
    M.save(f, path)

def local(path):
    f, ax = M.fig()
    m = M.base(ax, projection="merc", llcrnrlat=51.18, urcrnrlat=51.42, llcrnrlon=-2.55, urcrnrlon=-1.90, res="h")
    for n, dx, dy, ha in [("Road", 0.01, -0.02, "left"), ("Trowbridge", 0.01, 0.01, "left"), ("Frome", 0.01, -0.02, "left"),
                          ("Bath", 0.01, 0.01, "left"), ("Devizes", -0.01, 0.01, "right")]:
        M.place(m, ax, n, dx, dy, size=26, ha=ha)
    ax.text(0.03, 0.05, "Road Hill House  ·  magistrates sat at Trowbridge  ·  assizes at Devizes", transform=ax.transAxes,
            fontsize=22, color=M.INK, family="serif")
    M.save(f, path)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    england(f"{OUT}/map_england.png")
    local(f"{OUT}/map_local.png")
