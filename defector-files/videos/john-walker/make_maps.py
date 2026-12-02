"""Maps for the John Walker video (approximate, for orientation only). Run: python3 make_maps.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
M.PLACES.update({"Washington": (38.90, -77.04), "Norfolk": (36.85, -76.29), "Charleston": (32.78, -79.93),
  "Scranton": (41.41, -75.66), "Boston": (42.36, -71.06), "Poolesville": (39.15, -77.42), "Rockville": (39.08, -77.15),
  "San Diego": (32.72, -117.16), "Alameda": (37.77, -122.27), "Stockton": (37.96, -121.29), "Sacramento": (38.58, -121.49),
  "Diego Garcia": (-7.31, 72.41), "Moscow": (55.75, 37.62), "Wonsan": (39.15, 127.44)})
out = sys.argv[1]
# 1. East coast: the Walker years
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=31.0, urcrnrlat=43.8, llcrnrlon=-84.5, urcrnrlon=-66.5)
m.drawstates(color=M.COAST, linewidth=0.8)
M.path(m, ["Charleston", "Norfolk"], M.BLUE, style=":")
M.route(m, "Norfolk", "Washington", M.RED, style="--")
for n, dx, dy, ha in [("Washington", -0.3, 0.25, "right"), ("Norfolk", 0.3, -0.35, "left"), ("Charleston", 0.3, -0.35, "left"),
                      ("Scranton", 0.3, 0.2, "left"), ("Boston", 0.3, 0.2, "left")]:
    M.place(m, ax, n, dx, dy, size=26, ha=ha)
x, y = m(-84.2, 31.4); ax.text(x, y, "JOHN WALKER · EAST COAST, 1955–1985 · positions approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_east.png")
# 2. Whitworth's world: San Diego to Diego Garcia
f, ax = M.fig()
m = M.base(ax, res="c", projection="merc", llcrnrlat=-30, urcrnrlat=62, llcrnrlon=-135, urcrnrlon=150)
M.route(m, "Norfolk", "Moscow", M.RED, style="--")
for n, dx, dy, ha in [("San Diego", 2, -5, "left"), ("Alameda", 2, 2, "left"), ("Norfolk", 2, -4, "left"),
                      ("Diego Garcia", 2, -4, "left"), ("Moscow", 2, 2, "left"), ("Wonsan", 2, 1, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-127, -27); ax.text(x, y, "THE WALKER RING · KEY PLACES, 1967–1985 · positions approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_world.png")
# 3. San Diego and the California postings
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=31.5, urcrnrlat=39.8, llcrnrlon=-125.5, urcrnrlon=-112.5)
m.drawstates(color=M.COAST, linewidth=0.8)
for n, dx, dy, ha in [("San Diego", 0.2, -0.3, "left"), ("Alameda", -0.2, 0.15, "right"), ("Stockton", 0.2, 0.1, "left"), ("Sacramento", 0.2, 0.15, "left")]:
    M.place(m, ax, n, dx, dy, size=26, ha=ha)
x, y = m(-125.2, 31.8); ax.text(x, y, "CALIFORNIA · NAVAL TRAINING CENTER SAN DIEGO AND WHITWORTH'S POSTINGS · approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_ca.png")
# 4. May 19, 1985: Norfolk to Montgomery County
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=36.6, urcrnrlat=39.6, llcrnrlon=-78.9, urcrnrlon=-75.4)
m.drawstates(color=M.COAST, linewidth=1.0)
M.path(m, ["Norfolk", "Washington", "Poolesville"], M.RED, style="--")
M.route(m, "Poolesville", "Rockville", M.BLUE, style=":")
for n, dx, dy, ha in [("Norfolk", 0.08, -0.12, "left"), ("Washington", 0.08, -0.12, "left"), ("Poolesville", -0.08, 0.06, "right"),
                      ("Rockville", 0.08, 0.06, "left")]:
    M.place(m, ax, n, dx, dy, size=26, ha=ha)
x, y = m(-78.8, 36.7); ax.text(x, y, "MAY 19–20, 1985 · NORFOLK TO MONTGOMERY COUNTY, MARYLAND · route and positions approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_drive.png")
print("maps done")
