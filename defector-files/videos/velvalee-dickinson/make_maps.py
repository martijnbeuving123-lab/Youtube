"""Maps for the Velvalee Dickinson video (approximate, for orientation only). Run: python3 make_maps.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
M.PLACES.update({"Seattle": (47.61, -122.33), "Bremerton": (47.57, -122.63), "Portland": (45.52, -122.68),
  "San Francisco": (37.77, -122.42), "Mare Island": (38.09, -122.27), "Oakland": (37.80, -122.27),
  "San Diego": (32.72, -117.16), "New York": (40.77, -73.97), "Buenos Aires": (-34.60, -58.38),
  "Springfield, Ohio": (39.92, -83.81), "Spokane": (47.66, -117.43), "Colorado Springs": (38.83, -104.82),
  "Portland, Oregon": (45.52, -122.68), "Tokyo": (35.68, 139.69)})
out = sys.argv[1]
# 1. West Coast Navy towns, early 1942
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=31.8, urcrnrlat=49.2, llcrnrlon=-131.0, urcrnrlon=-112.0)
m.drawstates(color=M.COAST, linewidth=0.8)
M.path(m, ["Seattle", "Portland", "San Francisco"], M.RED, style="--")
for n, dx, dy, ha in [("Seattle", 0.4, 0.2, "left"), ("Bremerton", -0.4, 0.0, "right"), ("Portland", 0.4, -0.2, "left"),
                      ("San Francisco", -0.4, -0.4, "right"), ("Mare Island", 0.4, 0.2, "left"), ("San Diego", 0.4, -0.3, "left")]:
    M.place(m, ax, n, dx, dy, size=26, ha=ha)
x, y = m(-130.6, 32.2); ax.text(x, y, "EARLY 1942 · THE DICKINSONS' WEST COAST TRIP · NAVY YARDS AT BREMERTON AND MARE ISLAND · approximate", fontsize=17, color=M.DIM, family="serif")
M.save(f, f"{out}/map_coast.png")
# 2. The route of the letters
f, ax = M.fig()
m = M.base(ax, res="c", projection="merc", llcrnrlat=-45, urcrnrlat=52, llcrnrlon=-130, urcrnrlon=-35)
M.route(m, "Seattle", "Buenos Aires", M.RED, style="--")
M.route(m, "San Francisco", "Buenos Aires", M.RED, style="--")
M.route(m, "New York", "Buenos Aires", M.RED, style="--")
for n, dx, dy, ha in [("Seattle", 1.5, 0.5, "left"), ("San Francisco", 1.5, -1.5, "left"), ("New York", 1.5, 0.5, "left"),
                      ("Buenos Aires", 1.5, -1.5, "left")]:
    M.place(m, ax, n, dx, dy, size=26, ha=ha)
x, y = m(-127, -42); ax.text(x, y, "1942 · LETTERS TO \"SEÑORA INEZ LOPEZ DE MOLINALI\", O'HIGGINS, BUENOS AIRES · lines are not mail routes", fontsize=17, color=M.DIM, family="serif")
M.save(f, f"{out}/map_route.png")
# 3. Where the letters came home
f, ax = M.fig()
m = M.base(ax, res="l", projection="merc", llcrnrlat=24.5, urcrnrlat=50.5, llcrnrlon=-126.0, urcrnrlon=-66.0)
m.drawstates(color=M.COAST, linewidth=0.6)
for n in ["Springfield, Ohio", "Portland, Oregon", "Spokane", "Colorado Springs"]:
    M.route(m, "New York", n, M.BLUE, style=":")
for n, dx, dy, ha in [("New York", 0.6, 0.4, "left"), ("Springfield, Ohio", -0.6, -1.0, "right"), ("Portland, Oregon", 0.6, -0.9, "left"),
                      ("Spokane", 0.6, 0.4, "left"), ("Colorado Springs", 0.6, -0.9, "left")]:
    M.place(m, ax, n, dx, dy, size=26, ha=ha)
x, y = m(-125.3, 25.3); ax.text(x, y, "WHERE THE LETTERS CAME HOME · EVERY \"SENDER\" A CUSTOMER OR CORRESPONDENT OF ONE SHOP ON MADISON AVENUE · approximate", fontsize=16, color=M.DIM, family="serif")
M.save(f, f"{out}/map_senders.png")
print("maps done")
