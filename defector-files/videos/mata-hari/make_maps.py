"""Maps for the Mata Hari video (approximate, for orientation only). Run: python3 make_maps.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
M.PLACES.update({"Leeuwarden": (53.20, 5.80), "The Hague": (52.08, 4.30), "Paris": (48.86, 2.35),
  "Madrid": (40.42, -3.70), "Falmouth": (50.15, -5.07), "London": (51.51, -0.13), "Berlin": (52.52, 13.40),
  "Vittel": (48.20, 5.95)})
out = sys.argv[1]
f, ax = M.fig()
m = M.base(ax, res="l", projection="merc", llcrnrlat=35.5, urcrnrlat=56, llcrnrlon=-11, urcrnrlon=16)
M.path(m, ["Madrid", "Falmouth", "London"], M.BLUE, style=":")
M.route(m, "Madrid", "Berlin", M.RED, style="--")
for n, dx, dy, ha in [("Leeuwarden", 0.4, 0.3, "left"), ("The Hague", 0.5, -0.4, "left"), ("Paris", 0.4, -0.6, "left"),
                      ("Madrid", 0.4, -0.7, "left"), ("Falmouth", -0.4, -0.6, "right"), ("London", -0.4, 0.3, "right"),
                      ("Berlin", 0.4, 0.3, "left"), ("Vittel", 0.4, -0.5, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-10.5, 36.0); ax.text(x, y, "MATA HARI · 1915–1917 · red: the Madrid–Berlin radio traffic · positions approximate", fontsize=17, color=M.DIM, family="serif")
M.save(f, f"{out}/map_europe.png")
