"""Maps for the Ames video (approximate, for orientation only). Run: python3 make_maps.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
M.PLACES.update({"Washington": (38.90, -77.04), "New York": (40.71, -74.0), "Mexico City": (19.43, -99.13),
  "Ankara": (39.93, 32.86), "Rome": (41.90, 12.50), "Moscow": (55.75, 37.62), "Bogotá": (4.71, -74.07)})
out = sys.argv[1]
f, ax = M.fig()
m = M.base(ax, res="c", projection="merc", llcrnrlat=0, urcrnrlat=62, llcrnrlon=-110, urcrnrlon=62)
M.path(m, ["Washington", "Ankara"], M.BLUE, style=":")
M.path(m, ["Washington", "Mexico City"], M.BLUE, style=":")
M.path(m, ["Washington", "Rome"], M.BLUE, style=":")
M.route(m, "Washington", "Moscow", M.RED, style="--")
for n, dx, dy, ha in [("Washington", -1.5, -2.5, "right"), ("New York", 1.5, 1.5, "left"), ("Mexico City", 1.5, -2, "left"),
                      ("Ankara", 1.5, -2.5, "left"), ("Rome", -1.5, -3, "right"), ("Moscow", 1.5, 1.5, "left"), ("Bogotá", 1.5, 0, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-108, 2); ax.text(x, y, "ALDRICH AMES · POSTINGS 1969–1989 · positions approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_career.png")
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=37.6, urcrnrlat=39.6, llcrnrlon=-78.8, urcrnrlon=-76.2)
m.drawstates(color=M.COAST, linewidth=1.2)
M.PLACES.update({"Langley (CIA)": (38.95, -77.15), "Arlington": (38.88, -77.10), "Warrenton": (38.71, -77.80), "Alexandria": (38.80, -77.05)})
for n, dx, dy, ha in [("Washington", 0.06, 0.06, "left"), ("Langley (CIA)", -0.06, 0.08, "right"), ("Arlington", 0.06, -0.08, "left"),
                      ("Warrenton", -0.06, 0.06, "right"), ("Alexandria", 0.06, -0.12, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-78.7, 37.7); ax.text(x, y, "WASHINGTON AND NORTHERN VIRGINIA · positions approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_dc.png")
