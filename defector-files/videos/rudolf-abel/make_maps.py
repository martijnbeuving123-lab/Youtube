"""Maps for the Abel video (approximate, for orientation only)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
M.PLACES.update({"Moscow": (55.75, 37.62), "Warsaw": (52.23, 21.01), "Paris": (48.86, 2.35),
  "Le Havre": (49.49, 0.11), "Quebec": (46.81, -71.21), "New York": (40.71, -74.0),
  "_channel": (49.9, -3.0), "_atl1": (48.0, -30.0), "_cabot": (47.0, -59.5), "_gaspe": (49.0, -64.0),
  "McAllen": (26.2, -98.23), "Atlanta": (33.75, -84.39),
  "Glienicke Bridge": (52.413, 13.090), "Checkpoint Charlie": (52.507, 13.390), "Potsdam": (52.39, 13.06),
  "West Berlin": (52.47, 13.27), "East Berlin": (52.52, 13.45)})
out = sys.argv[1]
# 1. Into America, 1948
f, ax = M.fig()
m = M.base(ax, projection="merc", llcrnrlat=33, urcrnrlat=62, llcrnrlon=-80, urcrnrlon=42)
M.path(m, ["Moscow", "Warsaw", "Paris", "Le Havre"], M.BLUE, style="--")
M.path(m, ["Le Havre", "_channel", "_atl1", "_cabot", "_gaspe", "Quebec"], M.RED)
M.path(m, ["Quebec", "New York"], M.BLUE, style="--")
for n, dx, dy, ha in [("Moscow", -1, 1.2, "right"), ("Warsaw", 1, 0.8, "left"), ("Paris", 1, -2.0, "left"),
                      ("Le Havre", -1, 0.8, "right"), ("Quebec", 1, 0.8, "left"), ("New York", 1, -2.0, "left")]:
    M.place(m, ax, n, dx, dy, size=22, ha=ha)
x, y = m(-75, 35); ax.text(x, y, "FISHER AS \"ANDREW KAYOTIS\" · OCT–NOV 17, 1948 · route approximate", fontsize=20, color=M.DIM, family="serif")
M.save(f, f"{out}/map_route.png")
# 2. USA: New York, McAllen, Atlanta
f, ax = M.fig()
m = M.base(ax, projection="merc", llcrnrlat=22, urcrnrlat=46, llcrnrlon=-106, urcrnrlon=-66)
M.route(m, "New York", "McAllen", M.RED, style="--")
for n, dx, dy, ha in [("New York", 0.6, 0.6, "left"), ("McAllen", 0.6, -1.4, "left"), ("Atlanta", 0.6, 0.4, "left")]:
    M.place(m, ax, n, dx, dy, size=22, ha=ha)
x, y = m(-104, 23); ax.text(x, y, "1957: ARRESTED IN NEW YORK · HELD IN McALLEN, TEXAS · PRISON IN ATLANTA", fontsize=20, color=M.DIM, family="serif")
M.save(f, f"{out}/map_usa.png")
# 3. Berlin, February 10, 1962
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=52.33, urcrnrlat=52.62, llcrnrlon=12.95, urcrnrlon=13.62)
for n, dx, dy, ha in [("Glienicke Bridge", 0.01, 0.012, "left"), ("Checkpoint Charlie", 0.01, 0.01, "left"),
                      ("Potsdam", -0.01, -0.02, "right")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
M.route(m, "Glienicke Bridge", "Checkpoint Charlie", M.RED, style=":")
for n in ("West Berlin", "East Berlin"):
    lat, lon = M.PLACES[n]; x, y = m(lon, lat); ax.text(x, y, n.upper(), fontsize=26, color=M.BLUE, family="serif", ha="center", style="italic")
x, y = m(12.97, 52.34); ax.text(x, y, "FEBRUARY 10, 1962 · two releases at the same hour · positions approximate", fontsize=20, color=M.DIM, family="serif")
M.save(f, f"{out}/map_berlin.png")
