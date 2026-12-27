"""Maps for the Bentley video (approximate, for orientation only). Run: python3 make_maps.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
out = sys.argv[1]
M.PLACES.update({"Washington": (38.90, -77.04), "New York": (40.71, -74.0), "New Haven": (41.31, -72.92),
  "New Milford": (41.58, -73.41), "Poughkeepsie (Vassar)": (41.69, -73.90), "Ottawa": (45.42, -75.70)})
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=38.3, urcrnrlat=46.0, llcrnrlon=-79.5, urcrnrlon=-70.0)
m.drawstates(color=M.COAST, linewidth=1.0)
M.route(m, "Washington", "New York", M.RED, style="--")
for n, dx, dy, ha in [("Washington", -0.2, -0.35, "right"), ("New York", 0.2, -0.35, "left"), ("New Haven", 0.2, 0.0, "left"),
                      ("New Milford", 0.2, 0.2, "left"), ("Poughkeepsie (Vassar)", -0.25, -0.1, "right"), ("Ottawa", 0.2, 0.15, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-79.3, 38.5); ax.text(x, y, "THE COURIER'S TRAIN · NEW YORK – WASHINGTON · positions approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_route.png")
M.PLACES.update({"Florence": (43.77, 11.26), "London": (51.51, -0.13), "Moscow": (55.75, 37.62)})
f, ax = M.fig()
m = M.base(ax, res="c", projection="merc", llcrnrlat=25, urcrnrlat=64, llcrnrlon=-95, urcrnrlon=50)
M.route(m, "Washington", "London", M.BLUE, style=":")
M.route(m, "London", "Moscow", M.RED, style="--")
M.path(m, ["New York", "Florence"], M.BLUE, style=":")
for n, dx, dy, ha in [("Washington", -1.5, -2.5, "right"), ("New York", 1.5, 1.0, "left"), ("Florence", 1.5, -2.5, "left"),
                      ("London", -1.5, 1.5, "right"), ("Moscow", 1.5, 1.5, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-93, 27); ax.text(x, y, "FLORENCE 1933 · THE WARNING, NOVEMBER 1945: WASHINGTON – LONDON – MOSCOW · approximate", fontsize=17, color=M.DIM, family="serif")
M.save(f, f"{out}/map_warning.png")
