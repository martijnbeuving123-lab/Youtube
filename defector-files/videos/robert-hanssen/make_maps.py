"""Maps for the Hanssen video (approximate, for orientation only). Run: python3 make_maps.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
M.PLACES.update({"FBI headquarters": (38.8951, -77.0247), "Soviet embassy (1977–)": (38.9245, -77.0727),
  "CIA, Langley": (38.9517, -77.1467), "Vienna": (38.9012, -77.2653), "Foxstone Park": (38.9108, -77.2508),
  "Dulles Airport": (38.9531, -77.4565), "Washington": (38.9072, -77.0369), "Chicago": (41.88, -87.63),
  "New York": (40.71, -74.0), "Moscow": (55.75, 37.62), "Florence, Colorado": (38.39, -105.12)})
out = sys.argv[1]
# 1. Washington area
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=38.78, urcrnrlat=39.03, llcrnrlon=-77.52, urcrnrlon=-76.93)
for n, dx, dy, ha in [("FBI headquarters", -0.006, -0.012, "right"), ("Soviet embassy (1977–)", -0.006, 0.006, "right"),
                      ("CIA, Langley", 0.0, 0.008, "center"), ("Vienna", -0.006, -0.014, "right"),
                      ("Foxstone Park", 0.006, 0.006, "left"), ("Dulles Airport", 0.0, 0.009, "center")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
m.drawrivers(color=M.COAST, linewidth=1.2)
M.route(m, "Dulles Airport", "Foxstone Park", M.RED, style="--")
x, y = m(-77.5, 38.795); ax.text(x, y, "FEBRUARY 18, 2001 · AIRPORT TO FOXSTONE PARK · positions approximate", fontsize=20, color=M.DIM, family="serif")
M.save(f, f"{out}/map_dc.png")
# 2. USA: Chicago, New York, Washington, Florence
f, ax = M.fig()
m = M.base(ax, projection="merc", llcrnrlat=28, urcrnrlat=48, llcrnrlon=-112, urcrnrlon=-68)
M.path(m, ["Chicago", "New York", "Washington"], M.BLUE, style="--")
M.route(m, "Washington", "Florence, Colorado", M.RED, style=":")
for n, dx, dy, ha in [("Chicago", 0.6, 0.6, "left"), ("New York", 0.6, 0.6, "left"), ("Washington", 0.6, -1.2, "left"),
                      ("Florence, Colorado", 0.6, 0.8, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-110, 29); ax.text(x, y, "CHICAGO 1944 · NEW YORK 1978 · WASHINGTON 1981 · ADX FLORENCE 2002", fontsize=20, color=M.DIM, family="serif")
M.save(f, f"{out}/map_usa.png")
