"""Maps and diagrams for the Alger Hiss video (made by us; positions approximate).
Run from anywhere: python3 make_maps.py  -> assets/cards/map_*.png, diag_*.png"""
import sys, os
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "../../../tools"))
import maps as M
out = f"{D}/assets/cards"
M.PLACES.update({"Washington": (38.90, -77.04), "Baltimore": (39.29, -76.61), "Westminster": (39.58, -77.00),
  "New York": (40.71, -74.01), "Brooklyn": (40.65, -73.95), "Lewisburg": (40.96, -76.88), "Philadelphia": (39.95, -75.17)})
# 1. The case on the map
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=37.9, urcrnrlat=41.6, llcrnrlon=-78.6, urcrnrlon=-72.6)
m.drawstates(color=M.COAST, linewidth=0.9)
M.path(m, ["Washington", "Baltimore", "Philadelphia", "New York"], M.BLUE, style=":")
M.route(m, "Brooklyn", "Baltimore", M.RED, style="--")
M.route(m, "Baltimore", "Westminster", M.RED, style="--")
for n, dx, dy, ha in [("Washington", -0.08, -0.18, "right"), ("Baltimore", 0.1, -0.15, "left"), ("Westminster", -0.1, 0.08, "right"),
                      ("New York", -0.1, 0.12, "right"), ("Brooklyn", 0.1, -0.18, "left"), ("Lewisburg", 0.1, 0.08, "left")]:
    M.place(m, ax, n, dx, dy, size=26, ha=ha)
x, y = m(-78.5, 38.0); ax.text(x, y, "THE HISS CASE · WASHINGTON, BALTIMORE, WESTMINSTER, NEW YORK, 1938–1951 · approximate", fontsize=19, color=M.DIM, family="serif")
M.save(f, f"{out}/map_case.png")
# 2. Where the evidence was: Brooklyn -> Baltimore deposition / Westminster pumpkin
f, ax = M.fig()
m = M.base(ax, res="i", projection="merc", llcrnrlat=38.6, urcrnrlat=41.2, llcrnrlon=-77.9, urcrnrlon=-73.3)
m.drawstates(color=M.COAST, linewidth=0.9)
M.route(m, "Brooklyn", "Baltimore", M.RED, style="--")
M.route(m, "Brooklyn", "Westminster", M.BLUE, style=":")
for n, dx, dy, ha in [("Brooklyn", 0.08, -0.15, "left"), ("Baltimore", 0.08, -0.15, "left"), ("Westminster", -0.08, 0.08, "right")]:
    M.place(m, ax, n, dx, dy, size=28, ha=ha)
x, y = m(-77.8, 38.7); ax.text(x, y, "NOV.–DEC. 1948 · RED: PAPERS TO THE BALTIMORE DEPOSITION · BLUE: FILM TO THE FARM · approximate", fontsize=18, color=M.DIM, family="serif")
M.save(f, f"{out}/map_evidence.png")

# 3. Diagram: what was in the envelope vs what was in the pumpkin
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
def card_fig():
    f = plt.figure(figsize=(19.2, 10.8), dpi=100); f.patch.set_facecolor("#0e0d0b")
    ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off"); return f, ax
INK, DIM, RED, PAPER, BLUE = "#e8e0d0", "#968c7a", "#b03a2e", "#d9ccaa", "#6f8fa8"
f, ax = card_fig()
ax.text(50, 92, "TWO DELIVERIES, TWO WEEKS APART", ha="center", fontsize=40, color=INK, family="serif", weight="bold")
ax.text(25, 82, "BALTIMORE · NOVEMBER 17, 1948", ha="center", fontsize=24, color=RED, family="monospace", weight="bold")
ax.text(75, 82, "THE PUMPKIN · DECEMBER 2, 1948", ha="center", fontsize=24, color=BLUE, family="monospace", weight="bold")
for i in range(65):  # 65 pages
    r, c = divmod(i, 13)
    ax.add_patch(FancyBboxPatch((6 + c * 3.0, 62 - r * 8.5), 2.3, 6.5, boxstyle="square,pad=0", fc=PAPER, ec="#6b5a3e", lw=0.6))
for i in range(4):
    ax.add_patch(FancyBboxPatch((10 + i * 8, 14), 6, 5, boxstyle="square,pad=0", fc="#efe6cc", ec=RED, lw=1.5))
ax.text(25, 24, "65 typed pages · 4 handwritten notes", ha="center", fontsize=24, color=INK, family="serif")
ax.text(25, 8, "the evidence the juries weighed", ha="center", fontsize=22, color=DIM, family="serif", style="italic")
labels = ["BLANK", "NAVY", "NAVY", "STATE", "STATE"]
for i, lab in enumerate(labels):
    y = 66 - i * 10
    ax.add_patch(FancyBboxPatch((60, y), 30, 6.5, boxstyle="round,pad=0.4", fc="#1d1b18", ec=BLUE if lab != "STATE" else RED, lw=2))
    ax.text(75, y + 3.2, f"ROLL {i+1} · {lab}", ha="center", va="center", fontsize=22, color=INK if lab == "STATE" else DIM, family="monospace")
ax.text(75, 8, "five rolls of film: one blank, two unclassified", ha="center", fontsize=22, color=DIM, family="serif", style="italic")
ax.plot([50, 50], [10, 78], color="#3a352d", lw=2)
ax.text(50, 2, "Diagram made for this video from the record as released in 1975 · not to scale", ha="center", fontsize=15, color=DIM, family="serif")
f.savefig(f"{out}/diag_evidence.png"); plt.close(f)

# 4. Diagram: timeline 1937–1950 with the shifting break date
f, ax = card_fig()
ax.text(50, 90, "THE DATES THAT MATTERED", ha="center", fontsize=40, color=INK, family="serif", weight="bold")
x0, x1 = 8, 92
def X(yr): return x0 + (yr - 1936) / (1939 - 1936) * (x1 - x0)
ax.plot([x0, x1], [50, 50], color=DIM, lw=3)
for yr in (1936, 1937, 1938, 1939):
    ax.plot([X(yr)] * 2, [47, 53], color=DIM, lw=2); ax.text(X(yr), 42, str(yr), ha="center", fontsize=26, color=DIM, family="serif")
ax.add_patch(FancyBboxPatch((X(1938.0), 55), X(1938.25) - X(1938.0), 8, boxstyle="square,pad=0", fc=RED, ec=RED, alpha=0.85))
ax.text(X(1938.12), 66, "the typed pages\nJan.–Apr. 1, 1938", ha="center", fontsize=22, color=INK, family="serif")
ax.annotate("Hiss: last saw \"Crosley\"\nin 1936", xy=(X(1936.6), 50), xytext=(X(1936.6), 22), ha="center", fontsize=22, color=BLUE, family="serif",
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=2))
ax.annotate("Chambers's break, as he dated it:\n1937 → early 1938 → April 15, 1938", xy=(X(1938.29), 50), xytext=(X(1938.3), 22), ha="center", fontsize=22, color=INK, family="serif",
            arrowprops=dict(arrowstyle="-", color=INK, lw=2))
ax.text(50, 4, "Diagram made for this video · positions approximate", ha="center", fontsize=15, color=DIM, family="serif")
f.savefig(f"{out}/diag_dates.png"); plt.close(f)
print("maps and diagrams done")
