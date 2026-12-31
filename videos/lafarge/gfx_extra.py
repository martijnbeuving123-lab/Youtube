"""Our own diagrams for the Lafarge video: Marsh apparatus (schematic) and France map (schematic)."""
from gfx_lib import *
from PIL import ImageDraw

GLASS = (170, 190, 200)
FLAME = (230, 140, 40)
MIRROR = (40, 40, 44)


def marsh(name, stage=3, title="THE MARSH TEST · SCHEMATIC (OURS)"):
    """stage 1: flask only; 2: + gas; 3: + flame and mirror; 4: + second 'mirror' question (contamination)."""
    img, d = canvas()
    label(d, title, 90)
    # flask
    fx, fy = 420, 560
    d.ellipse((fx - 170, fy - 60, fx + 170, fy + 260), outline=GLASS, width=6)
    d.rectangle((fx - 45, fy - 230, fx + 45, fy - 40), outline=GLASS, width=6)
    d.rectangle((fx - 40, fy - 55, fx + 40, fy - 30), fill=BG)
    d.chord((fx - 160, fy + 30, fx + 160, fy + 250), 0, 180, fill=(70, 80, 60))
    for i in range(9):
        x = fx - 110 + i * 27
        d.rectangle((x, fy + 205, x + 16, fy + 221), fill=(150, 150, 150))
    d.text((fx - 150, fy + 280), "zinc + acid + the sample", font=font(SERIF_I, 40), fill=INK)
    if stage >= 2:
        # bubbles
        for i, (bx, by) in enumerate([(-50, 120), (20, 90), (60, 150), (-10, 40), (30, -10)]):
            d.ellipse((fx + bx, fy + by, fx + bx + 22, fy + by + 22), outline=INK, width=3)
        # tube up and across
        d.line((fx, fy - 230, fx, fy - 300), fill=GLASS, width=14)
        d.line((fx, fy - 300, 1700, fy - 300), fill=GLASS, width=14)
        d.line((fx, fy - 300, 1700, fy - 300), fill=BG, width=6)
        d.text((fx + 60, fy - 380), "gas: hydrogen (and arsine, if arsenic is there)", font=font(SERIF_I, 38), fill=DIM)
    if stage >= 3:
        cx = 1000
        # flame under the tube
        d.polygon([(cx - 40, fy - 180), (cx, fy - 280), (cx + 40, fy - 180)], fill=FLAME)
        d.rectangle((cx - 50, fy - 180, cx + 50, fy - 140), fill=(90, 90, 90))
        d.text((cx - 60, fy - 120), "heat", font=font(SERIF_I, 40), fill=INK)
        # mirror deposit beyond the flame
        d.rectangle((cx + 120, fy - 307, cx + 330, fy - 293), fill=MIRROR)
        d.line((cx + 225, fy - 290, cx + 225, fy - 160), fill=ACCENT, width=4)
        centered_x = cx + 225
        d.text((centered_x - 190, fy - 150), "a dark, shining 'mirror'", font=font(SERIF_B, 44), fill=ACCENT)
        d.text((centered_x - 190, fy - 95), "= metallic arsenic", font=font(SERIF, 40), fill=INK)
        # jet
        d.text((1720, fy - 330), "jet", font=font(SERIF_I, 36), fill=DIM)
    if stage >= 4:
        d.text((1100, fy + 120), "But: zinc and acid could carry", font=font(SERIF, 42), fill=INK)
        d.text((1100, fy + 175), "arsenic of their own.", font=font(SERIF, 42), fill=INK)
        d.text((1100, fy + 240), "Raspail's objection", font=font(SERIF_B, 44), fill=ACCENT)
    centered(d, 1010, "schematic, not to scale · after James Marsh, 1836", font(SERIF_I, 30), DIM)
    save(img, name)


# rough outline of mainland France (lon, lat), schematic only
FR = [(2.5, 51.1), (1.6, 50.9), (1.5, 50.2), (0.2, 49.7), (-1.1, 49.4), (-1.6, 49.7), (-1.9, 49.7), (-1.5, 48.7),
      (-3.0, 48.8), (-4.7, 48.5), (-4.3, 47.8), (-2.2, 47.2), (-2.2, 46.8), (-1.2, 46.2), (-1.2, 45.6), (-1.2, 44.6),
      (-1.5, 43.4), (-0.6, 43.0), (1.0, 42.7), (3.1, 42.4), (3.1, 43.1), (4.6, 43.4), (6.2, 43.1), (7.5, 43.8),
      (7.0, 44.3), (6.9, 45.1), (7.0, 45.9), (6.1, 46.2), (6.9, 47.4), (7.6, 47.6), (8.2, 48.9), (6.4, 49.5),
      (4.9, 50.0), (4.2, 49.9), (2.5, 51.1)]
PLACES = {"Paris": (2.35, 48.86), "Limoges": (1.26, 45.83), "Tulle": (1.77, 45.27), "Brive": (1.53, 45.16),
          "Le Glandier": (1.43, 45.40)}


def france(name, show=("Paris", "Le Glandier"), route=None, title="FRANCE · 1839-1840", inset=False):
    img, d = canvas()
    label(d, title, 70)
    if inset:   # zoom to Corrèze
        lo0, lo1, la0, la1 = 0.9, 2.2, 44.95, 46.0
        box = (360, 170, 1560, 1000)
    else:
        lo0, lo1, la0, la1 = -5.2, 8.6, 42.1, 51.4
        box = (560, 150, 1360, 1020)
    def xy(lo, la):
        x = box[0] + (lo - lo0) / (lo1 - lo0) * (box[2] - box[0])
        y = box[3] - (la - la0) / (la1 - la0) * (box[3] - box[1])
        return x, y
    if not inset:
        d.polygon([xy(*p) for p in FR], outline=CREAM, fill=(34, 32, 28), width=4)
    else:
        d.rectangle(box, outline=DIM, width=2)
        d.text((box[0] + 20, box[1] + 14), "CORRÈZE (schematic)", font=font(MONO, 30), fill=DIM)
    if route:
        pts = [xy(*PLACES[p]) for p in route]
        for a, b in zip(pts, pts[1:]):
            d.line((a, b), fill=ACCENT, width=6)
    for p in show:
        x, y = xy(*PLACES[p])
        d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=ACCENT if p == "Le Glandier" else INK)
        f = font(SERIF_B, 44 if inset else 40)
        off = {"Brive": (-150, 10), "Tulle": (24, -10), "Limoges": (-200, -40), "Le Glandier": (24, 0)}.get(p, (24, -30))
        d.text((x + off[0], y + off[1]), p, font=f, fill=INK)
    centered(d, 1030, "schematic map (ours) · positions approximate", font(SERIF_I, 28), DIM)
    save(img, name)
