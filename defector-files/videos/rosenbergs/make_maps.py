"""Maps for the Rosenberg video (approximate, for orientation only). Run: python3 make_maps.py <out_dir>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
import maps as M
M.PLACES.update({"New York": (40.71, -74.0), "Oak Ridge": (36.01, -84.27), "Los Alamos": (35.88, -106.30),
  "Albuquerque": (35.08, -106.65), "Fort Monmouth": (40.31, -74.04), "Philadelphia": (39.95, -75.16)})
out = sys.argv[1]
f, ax = M.fig()
m = M.base(ax, res="l", projection="merc", llcrnrlat=27, urcrnrlat=46, llcrnrlon=-114, urcrnrlon=-66)
m.drawstates(color=M.COAST, linewidth=0.8)
M.route(m, "New York", "Los Alamos", M.RED, style="--")
M.path(m, ["New York", "Oak Ridge"], M.BLUE, style=":")
for n, dx, dy, ha in [("New York", 0.6, 0.8, "left"), ("Oak Ridge", 0.6, -1.4, "left"), ("Los Alamos", 0.6, 0.8, "left"),
                      ("Albuquerque", 0.6, -1.4, "left"), ("Fort Monmouth", -0.6, -1.6, "right")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-113, 27.8); ax.text(x, y, "THE ROSENBERG RING AND THE MANHATTAN PROJECT · 1944–1945 · positions approximate", fontsize=18, color=M.DIM, family="serif")
M.save(f, f"{out}/map_project.png")
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=40.15, urcrnrlat=41.35, llcrnrlon=-74.75, urcrnrlon=-73.35)
m.drawstates(color=M.COAST, linewidth=1.2)
M.PLACES.update({"Lower East Side": (40.715, -73.985), "Foley Square (court)": (40.714, -74.003), "Sing Sing, Ossining": (41.15, -73.87)})
M.path(m, ["Foley Square (court)", "Sing Sing, Ossining"], M.RED, style="--")
for n, dx, dy, ha in [("Lower East Side", 0.05, -0.07, "left"), ("Foley Square (court)", -0.05, 0.04, "right"),
                      ("Sing Sing, Ossining", 0.05, 0.03, "left"), ("Fort Monmouth", 0.05, -0.05, "left")]:
    M.place(m, ax, n, dx, dy, size=24, ha=ha)
x, y = m(-74.72, 40.18); ax.text(x, y, "NEW YORK · 1950–1953 · positions approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_ny.png")
