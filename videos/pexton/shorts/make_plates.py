"""Vertical plates for the Shorts (1080x1920): police photos whole or in close-up, never recoloured; page lines; words. Run from repo root."""
import sys; sys.path.insert(0, "videos/pexton")
import comps as c
from PIL import Image, ImageDraw, ImageFilter
D = "videos/pexton/assets/img/"; W, H = 1080, 1920
def bg(k="l"):
    im = c.bg(k); return im.resize((1920 * 2, 1080 * 2)).crop((1380, 120, 2460, 2040))
def put(cv, im, y, w=1000, border=8):
    im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS); x = (W - w) // 2; m = Image.new("L", cv.size, 0); m.paste(120, (x + 6, y + 16, x + w + 6, y + im.height + 16)); cv.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(20)))
    cv.paste("white", (x - border, y - border, x + w + border, y + im.height + border)); cv.paste(im, (x, y)); return cv
o = lambda n: Image.open(D + n + ".jpg").convert("RGB")
def crop(im, x0, y0, x1, y1): return im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
def save(cv, n): cv.save(D + f"asis_{n}.jpg", quality=94)
def text(n, t, k="n", sub="", s=208):
    import re
    cv = bg(k); d = ImageDraw.Draw(cv); ls = t.split("|"); dark = k not in "ly"
    while max(c.F("a", s).getlength(l.replace("*", "")) for l in ls) > 900: s -= 6
    y = 864 - len(ls) * s * .6 - (30 if sub else 0)
    for l in ls:
        x = 540 - c.F("a", s).getlength(l.replace("*", "")) / 2
        for q in re.findall(r"\*[^*]+\*|[^*]+", l): d.text((x, y - s * .08), q.strip("*"), font=c.F("a", s), fill=(c.YEL if dark else c.RED) if q[0] == "*" else c.WHITE if dark else c.INK); x += c.F("a", s).getlength(q.strip("*"))
        y += s * 1.2
    if sub: d.text((540, y + 24), sub, font=c.F("b", 46), fill=c.GREY if dark else (70, 78, 92), anchor="ma")
    save(cv, n)
def note(n, t, hi=""):
    cv = bg("l"); d = ImageDraw.Draw(cv); d.rounded_rectangle((60, 610, 1020, 1430), 60, fill="white", outline=(214, 220, 230), width=4); d.text((120, 650), "Reminders", font=c.F("b", 66), fill=c.BLUE); d.text((960, 650), "41", font=c.F("b", 66), fill=c.BLUE, anchor="ra"); d.line((120, 758, 960, 758), fill=(214, 217, 224), width=4)
    d.ellipse((112, 800, 172, 860), outline=(120, 126, 138), width=8); f = c.F("b", 104); y = 784
    for l in c.wrap(t, f, 740):
        x = 206
        for w in l.split(): d.text((x, y), w, font=f, fill=c.RED if c.nrm(w) in hi.split() else c.INK); x += f.getlength(w + " ")
        y += 124
    save(cv, n)
def page(n, p, phrase, col=c.YEL):
    a = c.sheet(p).copy(); h = c.find(p, phrase); s = a.shape[1] / 595.32; L = {}
    for w in h: k = round(w[2] / 6); l = L.setdefault(k, [w[1], w[2], w[3], w[4]]); l[2] = max(l[2], w[3]); l[3] = max(l[3], w[4])
    for l in L.values():
        b = (slice(int((l[1] - 2) * s), int((l[3] + 2) * s)), slice(int((l[0] - 3) * s), int((l[2] + 3) * s))); a[b] = (a[b] * (c.np.array(col) / 255)).astype("uint8")
    y0 = min(l[1] for l in L.values()); y1 = max(l[3] for l in L.values()); m = (y0 + y1) / 2; hh = max(150, y1 - y0 + 70); im = Image.fromarray(a).crop((int(66 * s), int((m - hh / 2) * s), int(532 * s), int((m + hh / 2) * s))); cv = bg("n"); put(cv, im, 640, 1040, 0); save(cv, n)
for n in ("msg1", "msg2"): save(put(bg("l"), o(n), 600, 1040), n)
save(put(bg("n"), crop(o("msg1"), .345, .085, .655, .40), 600, 1064, 0), "msg1z"); save(put(bg("n"), crop(o("msg2"), .345, .085, .655, .40), 600, 1064, 0), "msg2z"); save(put(bg("n"), crop(o("msg1"), .5, .10, .665, .25), 600, 1064, 0), "msg1n")
save(put(bg("l"), o("pexton"), 610, 840), "face"); save(put(bg("n"), o("pexton"), 610, 840), "face2")
save(put(bg("n"), o("rolex_close"), 600, 780), "rolex"); save(put(bg("l"), o("rolex_close"), 600, 780), "rolex2"); save(put(bg("n"), crop(o("rolex_close"), .22, .55, .82, .90), 600, 1064, 0), "rolexz"); save(put(bg("n"), crop(o("rolex_close"), .30, .05, .80, .5), 600, 900, 0), "rolexs")
note("n_plan", "I am planning to kill my sister…", "kill sister"); note("n_today", "Today I'm feeling like killing my sister", "killing sister"); note("n_friends", "she destroyed my life with her mouth", "destroyed")
page("p_sure", 3, "I cannot be sure that your intention to kill your sister was premeditated"); page("p_note", 3, "note written by you before the Autumn of 2024 which said"); page("p_aff", 3, "demonstrated your affection for her", (150, 235, 170)); page("p_blood", 8, "were not washed and were found to have your sisters blood on them", (255, 160, 150)); page("p_life", 9, "I impose on you a sentence of life imprisonment"); page("p_never", 8, "It is entirely possible that you will never be released from prison")
page("p_rob", 8, "You suggested to the police that your sister must have been robbed if she was without the Rolex watch", (255, 160, 150)); page("p_lied", 8, "You lied to the police", (255, 160, 150)); page("p_bag", 4, "It remained with you in your bag until the police found it"); page("p_gain", 6, "I do not consider that this was a murder done for gain"); page("p_after", 6, "taking the watch as an afterthought"); page("p_gift", 4, "The Rolex watch given to her by her only child"); page("p_72", 8, "her body was not discovered for over 72 hours"); page("p_guilty", 1, "the jury found you guilty of the murder of your sister")
page("p_jealous", 6, "sure you took the watch because it was valuable and because you were jealous of your sisters greater financial security")
for a in [("t_jealous", "VALUABLE.|*JEALOUS.*", "n", "the judge's reasons for taking it"), ("t_hourgone", "THAT HOUR|*GONE*", "l", "“could not remember”"), ("t_cannot", "“I CANNOT|BE *SURE*”", "n", "the judge, 1 May 2026"), ("t_blood", "HER|*BLOOD*", "r", "on the visitor's clothes"), ("t_loving", "LOVING|MESSAGES", "g", "to the same sister"), ("t_todo", "THINGS|*TO DO*", "l"), ("t_dead", "JENNIFER|ABBOTT", "n", "Camden, London · June 2025"), ("t_dead2", "HER SISTER|*WAS DEAD*", "r"), ("t_last", "LAST|*VISITOR*", "l"), ("t_vent", "VENTING?", "l", "her word to the police"), ("t_8", "8|MONTHS", "n", "at least · the age of the note"), ("t_22", "22|*YEARS*", "r", "the minimum"), ("t_guilty", "GUILTY", "r", "29 April 2026"), ("t_rob", "A|*ROBBERY?*", "l"), ("t_gone", "WATCH|*GONE*", "n"), ("t_gain", "NOT|*FOR GAIN*", "g", "the judge, 1 May 2026"), ("t_dog", "NO|*BARKING*", "n"), ("t_dog2", "HER|CORGI", "g", "Prince"), ("t_3", "3|*DAYS*", "r"), ("t_lock", "LOCKED", "l"), ("t_alive", "DOG|*ALIVE*", "g", "brought out by the fire service"), ("t_1245", "12.45", "n", "10 June 2025 · she comes by bus"), ("t_hour", "ONE|*HOUR*", "n"), ("t_90", "90 MIN|*GONE*", "l", "“could not remember”"), ("t_knock", "KNOCK.|KNOCK.", "l"), ("t_silent", "A|*SILENCE*", "n"), ("t_never", "SHE NEVER|*TOOK IT OFF*", "l"), ("t_quote", "“TO KEEP|*FOR HER”*", "n", "what she told the police"), ("t_sis", "HER|*SISTER*", "r"), ("t_family", "SOMEBODY|*SHE KNEW*", "l")]: text(*a)
