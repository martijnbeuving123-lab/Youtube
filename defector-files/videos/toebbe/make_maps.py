"""Maps for the Toebbe video (approximate, for orientation only). Run: python3 make_maps.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
M.PLACES.update({"Annapolis": (38.98, -76.49), "Washington": (38.90, -77.04), "Arlington": (38.88, -77.10),
  "Jefferson County, W.Va.": (39.30, -77.86), "Martinsburg": (39.46, -77.96), "Pittsburgh": (40.44, -80.00),
  "South-central Pa.": (39.90, -77.30), "Eastern Va.": (37.55, -76.70)})
out = sys.argv[1]
# 1. Annapolis and the drops, 2021
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=36.6, urcrnrlat=41.2, llcrnrlon=-81.0, urcrnrlon=-74.8)
m.drawstates(color=M.COAST, linewidth=0.9)
M.route(m, "Annapolis", "Jefferson County, W.Va.", M.RED, style="--")
M.route(m, "Annapolis", "South-central Pa.", M.RED, style="--")
M.route(m, "Annapolis", "Eastern Va.", M.RED, style="--")
for n, dx, dy, ha in [("Annapolis", 0.12, -0.18, "left"), ("Washington", -0.12, -0.2, "right"),
                      ("Jefferson County, W.Va.", -0.12, 0.1, "right"), ("South-central Pa.", 0.12, 0.1, "left"),
                      ("Eastern Va.", 0.12, -0.18, "left"), ("Martinsburg", 0.1, 0.15, "left"), ("Pittsburgh", 0.12, 0.1, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-80.9, 36.75); ax.text(x, y, "THE DEAD DROPS, JUNE–OCTOBER 2021 · regions only, exact sites not public · approximate", fontsize=18, color=M.DIM, family="serif")
M.save(f, f"{out}/map_drops.png")
# 2. Annapolis, Washington, Arlington
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=38.55, urcrnrlat=39.35, llcrnrlon=-77.55, urcrnrlon=-76.2)
m.drawstates(color=M.COAST, linewidth=0.9)
for n, dx, dy, ha in [("Annapolis", 0.03, -0.05, "left"), ("Washington", 0.03, 0.03, "left"), ("Arlington", -0.03, -0.05, "right")]:
    M.place(m, ax, n, dx, dy, size=26, ha=ha)
x, y = m(-77.5, 38.6); ax.text(x, y, "HOME AND WORK · ANNAPOLIS, WASHINGTON, ARLINGTON · approximate", fontsize=18, color=M.DIM, family="serif")
M.save(f, f"{out}/map_home.png")
print("maps done")
