"""Maps for the Fuchs video (approximate, for orientation only). Run: python3 make_maps.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
M.PLACES.update({"Rüsselsheim": (49.99, 8.41), "Kiel": (54.32, 10.14), "Berlin": (52.52, 13.40), "Leipzig": (51.34, 12.37),
  "Bristol": (51.45, -2.59), "Edinburgh": (55.95, -3.19), "Birmingham": (52.48, -1.90), "London": (51.51, -0.13),
  "Harwell": (51.58, -1.31), "Banbury": (52.06, -1.34),
  "New York": (40.71, -74.0), "Los Alamos": (35.88, -106.30), "Santa Fe": (35.69, -105.94), "Albuquerque": (35.08, -106.65),
  "Trinity site": (33.68, -106.48), "Philadelphia": (39.95, -75.17), "Cambridge, Mass.": (42.37, -71.11)})
out = sys.argv[1]
# 1. Germany to Britain
f, ax = M.fig()
m = M.base(ax, res="l", projection="merc", llcrnrlat=48.5, urcrnrlat=57.5, llcrnrlon=-6.5, urcrnrlon=16)
M.path(m, ["Rüsselsheim", "Kiel", "Berlin"], M.BLUE, style="--")
M.route(m, "Berlin", "London", M.RED, style="--")
for n, dx, dy, ha in [("Rüsselsheim", 0.3, -0.5, "left"), ("Kiel", 0.3, 0.3, "left"), ("Berlin", 0.3, 0.3, "left"),
                      ("London", 0.3, -0.5, "left"), ("Bristol", -0.3, -0.5, "right"), ("Edinburgh", -0.3, 0.3, "right"),
                      ("Birmingham", -0.3, 0.3, "right"), ("Harwell", -0.3, 0.25, "right")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-6, 48.8); ax.text(x, y, "1911 RÜSSELSHEIM · 1933 FLIGHT TO ENGLAND · 1946 HARWELL · positions approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_europe.png")
# 2. New Mexico
f, ax = M.fig()
m = M.base(ax, res="l", projection="merc", llcrnrlat=32.8, urcrnrlat=36.6, llcrnrlon=-108.6, urcrnrlon=-104.0)
m.drawstates(color=M.COAST, linewidth=1.2)
M.route(m, "Los Alamos", "Santa Fe", M.RED, style="--")
M.route(m, "Santa Fe", "Albuquerque", M.BLUE, style=":")
for n, dx, dy, ha in [("Los Alamos", -0.08, 0.1, "right"), ("Santa Fe", 0.1, 0.05, "left"), ("Albuquerque", -0.1, -0.15, "right"),
                      ("Trinity site", 0.1, -0.05, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-108.5, 32.9); ax.text(x, y, "JUNE 2–3, 1945 · SANTA FE AND ALBUQUERQUE · JULY 16 TRINITY · approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_nm.png")
