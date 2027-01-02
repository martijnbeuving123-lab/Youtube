#!/usr/bin/env python3
"""render.py with two changes (28 Dec 2026): beats run in 4 processes instead of 3 threads, and a finished beat is reused
when its edit and length are unchanged (assets/build/clip_XX.key), so a repair only renders the beats it touches.

Render a Precinct Archive video from edit.json + audio.json.

    python3 tools/render.py videos/<slug> [--preview N]   # N = only first N beats

edit.json: {"beats": [{"id": "01", "visual": "assets/img/x.jpg" | "assets/cards/x.png",
             "motion": "in|out|left|right|still", "caption": "optional text",
             "pause_before": 1.8, "grade": true, "pace": "fast",  # hard cuts, a new picture every ~2.4 s
             "mood": "tension",
             "breathe": 2.5,                                  # no narrator for 2.5 s after this beat: picture, place and music
             "amb": "rain", "fx": [{"at": 1.2, "kind": "door"}], "break": "none",   # tools/sfx.py: place, single sounds, act change
             }], "tone": "cold", "paper": "printed", "music_db": -17,            # moods: see tools/music.py
             "cta": [{"beat": "04"}]}   # LIKE + SUBSCRIBE bar; it finds the words "like" and "subscribe" in that beat itself (tools/cta.py)
audio.json: voiceover parts with per-line start times (from vidIQ), plus music.
Output: <video_dir>/out/<slug>.mp4, narration.wav, timeline.json, captions.srt

v2 ("live" style, owner's decision 2026-12-13; on by default, edit.json "style": "classic" turns it off):
- every archive image becomes a moving shot (tools/motion.py: subject parallax for people, depth parallax
  for places, archive grade, optional fog "fog": 0.6), never a static pan on a small photo;
- a beat may list "shots": ["assets/img/a.jpg", "assets/cards/b.png", "assets/footage/c.mp4", ...]; long beats
  are split so the picture changes every ~4-7 s (a single image gets a second, different move);
- .mp4 visuals (public-domain footage from tools/footage.py, or tools/anim.py animations) are trimmed,
  graded and used as they are;
- cards get a focus-pull reveal, a slow push and grain instead of a plain zoom;
- a synthesised sound-design layer (tools/sfx.py): whooshes on cuts, riser + hit at act changes
  (pause_before), typewriter clicks on animated documents, rumble under footage; the music ducks under the voice.
"""
import json, math, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

W, H, FPS = 1920, 1080, 25
X = 0.7          # cross-dissolve length
GAP = 0.45       # pause after every beat
LEAD = 1.0       # silence before the first word
TAIL = 4.0       # hold after the last word
OUTRO = 20.0     # closing picture for YouTube's end screen, after the story (off since 31 Dec 2026, the owner makes the end screen; edit.json "outro": true = on)
SR = 48000
CAP_FONT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"


def _ini():
    import cv2; cv2.setNumThreads(1)
    import onnxruntime as ort
    real = ort.InferenceSession
    def one(path, **k):
        o = ort.SessionOptions(); o.intra_op_num_threads = 1; return real(path, sess_options=o, **k)
    ort.InferenceSession = one
def _go(i): return _CLIP(i)

def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"FAILED: {' '.join(cmd)}\n{r.stderr[-2000:]}")
    return r.stdout


def prep_image(src, dst, grade):
    """Fit any image onto a 1.25x canvas with a blurred fill, then grade it."""
    cw, ch = int(W * 1.25), int(H * 1.25)
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    if grade:
        g = ImageOps.grayscale(im)
        g = ImageOps.autocontrast(g, cutoff=1)
        im = ImageOps.colorize(g, black=(18, 14, 10), white=(238, 226, 200), mid=(128, 112, 90))
    bg = im.resize((cw, ch)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.blend(bg, Image.new("RGB", (cw, ch), (0, 0, 0)), 0.55)
    s = min(cw / im.width, ch / im.height)
    fg = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    bg.paste(fg, ((cw - fg.width) // 2, (ch - fg.height) // 2))
    bg.save(dst, quality=95)


def caption_png(text, dst):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(CAP_FONT, 44)
    tw = d.textlength(text, font=f)
    x, y = 110, H - 170
    d.rectangle((x - 30, y - 22, x + tw + 30, y + 66), fill=(10, 9, 8, 185))
    d.line((x - 30, y - 22, x - 30, y + 66), fill=(176, 58, 46, 255), width=6)
    d.text((x, y), text, font=f, fill=(236, 228, 212, 255))
    img.save(dst)


def motion_filter(m, dur):
    """Smooth pan/zoom on the 1.25x canvas, output 1920x1080."""
    n = max(1, int(dur * FPS))
    p = f"(on/{n})"
    ease = f"(0.5-0.5*cos(PI*{p}))"
    if m == "in":
        z, x, y = f"1+0.12*{ease}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif m == "out":
        z, x, y = f"1.12-0.12*{ease}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif m == "left":
        z, x, y = "1.06", f"(iw-iw/zoom)*(1-{ease})", "ih/2-(ih/zoom/2)"
    elif m == "right":
        z, x, y = "1.06", f"(iw-iw/zoom)*{ease}", "ih/2-(ih/zoom/2)"
    else:
        z, x, y = "1.0", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    # upscale first so zoompan's integer crop steps are invisible
    return (f"scale={W*2}:{H*2}:flags=lanczos,"
            f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={W}x{H}:fps={FPS},"
            f"format=yuv420p")


def tone_of(edit, slug):
    """The look of this film: colour tone of the archive pictures and the face of its documents."""
    import hashlib
    h = int(hashlib.sha1(("look" + slug).encode()).hexdigest()[:6], 16)
    tones, papers = ("sepia", "silver", "cold", "ember", "green", "faded"), ("typed", "printed", "file")
    return edit.get("tone") or tones[h % 6], edit.get("paper") or papers[h // 6 % 3]


def master(mix, out_audio):
    """-14 LUFS by one fixed gain plus a limiter: one-pass loudnorm pulled the silences up and flattened the film."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", mix, "-af", "loudnorm=I=-14:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    gain = -14 - float(json.loads(r[r.rindex("{"):r.rindex("}") + 1])["input_i"])
    sh(["ffmpeg", "-y", "-i", mix, "-af", f"volume={gain:.2f}dB,alimiter=limit=0.82:attack=4:release=80:level=false", "-ar", str(SR), "-c:a", "pcm_s16le", out_audio])


def main():
    vdir = sys.argv[1].rstrip("/")
    slug = os.path.basename(vdir)
    preview = int(sys.argv[sys.argv.index("--preview") + 1]) if "--preview" in sys.argv else None
    edit = json.load(open(sys.argv[sys.argv.index("--edit") + 1] if "--edit" in sys.argv else f"{vdir}/edit.json"))
    audio = json.load(open(f"{vdir}/audio.json"))
    beats_txt = {b["id"]: b["text"] for b in json.load(open(f"{vdir}/beats.json"))}
    work = f"{vdir}/assets/build"
    os.makedirs(work, exist_ok=True)
    os.makedirs(f"{vdir}/out", exist_ok=True)

    # 1. narration segments per beat, from the vidIQ line timings
    segs = []
    for part in audio["parts"]:
        st = part["starts"] + [part["end"]]
        for i in range(len(part["starts"])):
            segs.append((f"{vdir}/assets/audio/{part['file']}", st[i], st[i + 1]))
    beats = edit["beats"][:preview] if preview else edit["beats"]
    for b in beats:
        if not os.path.exists(f"{vdir}/{b['visual']}"):
            if b.get("fallback") and os.path.exists(f"{vdir}/{b['fallback']}"):
                print(f"  beat {b['id']}: {b['visual']} missing, using {b['fallback']}")
                b["visual"] = b["fallback"]
                # keep act titles and bare dates; drop captions that name what was in the photo
                cap = b.get("caption", "")
                if cap and not ("  \u00b7  " in cap or re.fullmatch(r"\d{1,2} \w+ \d{4}", cap)):
                    b.pop("caption")
            else:
                sys.exit(f"missing visual for beat {b['id']}: {b['visual']}")
    assert len(segs) >= len(beats), "more beats than voiceover lines"

    timeline, t = [], LEAD
    concat = [f"{work}/silence_lead.wav"]
    sh(["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", str(LEAD), concat[0]])
    for i, b in enumerate(beats):
        src, a, z = segs[i]
        pre = float(b.get("pause_before", 0))
        if pre:
            p = f"{work}/pause_{b['id']}.wav"
            sh(["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", str(pre), p])
            concat.append(p); t += pre
        seg = f"{work}/vo_{b['id']}.wav"
        gap = (GAP if i < len(beats) - 1 else TAIL) + float(b.get("breathe", 0))   # breathe: seconds without the narrator
        sh(["ffmpeg", "-y", "-ss", f"{a:.3f}", "-to", f"{z:.3f}", "-i", src, "-ac", "1", "-ar", str(SR),
            "-af", f"apad=pad_dur={gap}", seg])
        dur = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", seg]))
        concat.append(seg)
        timeline.append({"id": b["id"], "start": round(t, 3), "speech": round(z - a, 3), "dur": round(dur, 3)})
        t += dur
    outro = OUTRO if edit.get("outro", False) and not preview else 0.0
    if outro:
        p = f"{work}/silence_outro.wav"
        sh(["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", str(outro), p])
        concat.append(p); t += outro
    # pauses belong to the visual of the beat before them
    for i in range(len(timeline) - 1):
        timeline[i]["vis"] = timeline[i + 1]["start"] - timeline[i]["start"]
    timeline[-1]["vis"] = timeline[-1]["dur"]
    timeline[0]["vis"] += LEAD
    timeline[0]["vstart"] = 0.0
    with open(f"{work}/concat.txt", "w") as f:
        f.writelines(f"file '{os.path.abspath(p)}'\n" for p in concat)
    narration = f"{vdir}/out/narration.wav"
    sh(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/concat.txt", "-c", "pcm_s16le", narration])
    total = t
    json.dump(timeline, open(f"{vdir}/out/timeline.json", "w"), indent=1)
    json.dump([{"id": b["id"], "visual": b["visual"], **({"visual2": b["visual2"]} if b.get("visual2") else {})} for b in beats], open(f"{vdir}/out/used_visuals.json", "w"), indent=1)

    # 2. one clip per beat
    live = edit.get("style", "live") != "classic"
    modern = edit.get("look") == "modern"  # modern cases (owner 2026-12-26): true colours, case material unaltered
    # one look per film: "tone" and "paper" in edit.json; without them the slug decides (owner, 29 Dec 2026: no template)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import anim as _AN
    tone, _AN.STYLE = tone_of(edit, slug)
    if not modern:
        import motion as _MO
        _MO.TONE = tone; rb = _MO.TONES[tone]
    _bgr, _con, _lift = rb[:3] if not modern else ((1, 1, 1), 1, 0)
    foot_grade = f"format=gray,format=rgb24,colorchannelmixer={_bgr[2] * .92:.2f}:0:0:0:0:{_bgr[1] * .92:.2f}:0:0:0:0:{_bgr[0] * .92:.2f},eq=brightness={0.05 + _lift / 255:.3f}:contrast={1.08 * _con:.2f},noise=alls=12:allf=t,vignette=PI/5,"

    def shots_of(b, dur):
        """The visuals of one beat, each with its share of the beat (v2: a new picture every ~4-7 s)."""
        vs = [v for v in (b.get("shots") or [b["visual"]] + ([b["visual2"]] if b.get("visual2") else []))
              if isinstance(v, dict) or os.path.exists(f"{vdir}/{v}")]
        if live and b.get("at") and len(b["at"]) == len(vs) > 1:
            return vs
        if not vs:
            vs = [b["visual"]]
        if not live:
            vs = vs[:2] if dur > 8 else vs[:1]
        else:
            if len(vs) == 1 and (isinstance(vs[0], dict) or vs[0].startswith("assets/cards")):
                return vs
            k = max(len(vs), int(dur // 6.5) + 1 if dur > 7.5 else 1)
            k = min(k, max(1, int(dur // 3.2)))
            if b.get("pace") == "fast":            # action: a new picture about every 2.4 s (owner, 29 Dec 2026)
                k = max(len(vs), min(math.ceil(dur / 2.4), int(dur // 1.4) or 1))
            pics = [v for v in vs if isinstance(v, str) and v.startswith("assets/img")]
            extra = [pics[j % len(pics)] for j in range(k - len(vs))] if pics else []
            out = []
            for v in vs:  # a re-framed photo goes right after its first use (a cut-in), animations never repeat
                out.append(v)
                while extra and extra[0] == v:
                    out.append(extra.pop(0))
            vs = out + extra
        return vs

    MOVES = ["in", "left", "out", "right"]
    card_bg, lastimg = {}, None
    for b in beats:
        for v in (b.get("shots") or [b["visual"]] + ([b["visual2"]] if b.get("visual2") else [])):
            if isinstance(v, str) and v.startswith("assets/img") and os.path.exists(f"{vdir}/{v}"):
                lastimg = v
        card_bg[b["id"]] = b.get("bg", lastimg)

    import hashlib
    def clip(i):  # scratch copy: reuse a finished beat when its edit and length are unchanged
        b, tl = beats[i], timeline[i]
        dd = tl["vis"] + (X if i < len(beats) - 1 or outro else 0)
        vf_ = [f"{vdir}/{v}" for v in [b["visual"], b.get("visual2")] + (b.get("shots") or []) if isinstance(v, str)]   # 29 Dec: a changed picture file also makes the beat new
        key = hashlib.sha1(json.dumps([b, round(dd, 2), [os.stat(v).st_mtime_ns for v in vf_ if os.path.exists(v)]], sort_keys=True).encode()).hexdigest(); mk = f"{work}/clip_{b['id']}.key"; o = f"{work}/clip_{b['id']}.mp4"
        if os.path.exists(o) and os.path.exists(mk) and open(mk).read() == key and os.path.exists(mk + ".clk"):
            ck = json.load(open(mk + ".clk"))
            if ck: anim_clicks[b["id"]] = ck
            return o
        r = clip_real(i); json.dump(anim_clicks.get(b["id"], []), open(mk + ".clk", "w")); open(mk, "w").write(key); print("beat", b["id"], flush=True); return r

    def clip_real(i):
        b, tl = beats[i], timeline[i]
        dur = tl["vis"] + (X if i < len(beats) - 1 or outro else 0)
        vs = shots_of(b, dur)
        if len(vs) == 1:
            c = dict(b); c["visual"] = vs[0]
            return one_clip(c, dur, b["id"])
        x = 0.08 if b.get("pace") == "fast" else X   # hard cuts in action, soft dissolves elsewhere
        n = len(vs); d = (dur + x * (n - 1)) / n
        ds = [d] * n
        if b.get("at") and len(b["at"]) == n:      # "at": the second of the beat at which each shot comes in (30 Dec 2026)
            st = [0.0] + [a + (LEAD if i == 0 else 0) for a in b["at"][1:]] + [dur]
            ds = [max(0.4, st[j + 1] - st[j]) + (x if j < n - 1 else 0) for j in range(n)]
        parts, cum = [], 0.0
        for j, v in enumerate(vs):
            c = {k: val for k, val in b.items() if k not in ("caption",)}
            c["visual"] = v
            if b.get("caption") and v == b.get("visual") and v not in [x for x in vs[:j]]:
                c["caption"] = b["caption"]
            elif b.get("caption2") and v == b.get("visual2") and v not in [x for x in vs[:j]]:
                c["caption"] = b["caption2"]
            elif isinstance(v, str) and v in b.get("captions", {}) and v not in [x for x in vs[:j]]:
                c["caption"] = b["captions"][v]
            c["_offset"] = cum; cum += ds[j] - x
            c["motion"] = b.get("motion", "in") if j == 0 else MOVES[(MOVES.index(b.get("motion", "in")) + j) % 4]
            c["_seed"] = j
            c["_focus"] = (0.5, 0.4) if j % 2 == 0 else (0.5, 0.25)
            parts.append(one_clip(c, ds[j], f"{b['id']}_{chr(97 + j)}"))   # the _ keeps shot b of beat 75 away from beat 75b (1 Jan 2027)
        out = f"{work}/clip_{b['id']}.mp4"
        ins, fc, last, off = [], [], "0:v", 0.0
        for c in parts:
            ins += ["-i", c]
        for j in range(1, n):
            off += ds[j - 1] - x
            tr = "fade" if vs[j] != vs[j - 1] or x < X else "fadeblack"
            fc.append(f"[{last}][{j}:v]xfade=transition={tr}:duration={x}:offset={off:.3f}[y{j}]"); last = f"y{j}"
        sh(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(fc), "-map", f"[{last}]",
            "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", out])
        return out

    anim_clicks = {}

    def one_clip(b, dur, tag):
        out = f"{work}/clip_{tag}.mp4"
        if isinstance(b["visual"], dict):
            # an animated document / reveal rendered to exactly this shot's length (tools/anim.py)
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import anim as AN
            spec = dict(b["visual"].get("anim", b["visual"])); kind = spec.pop("kind", "doc")
            av = f"{work}/anim_{tag}.mp4"
            if kind == "doc":
                AN.doc(av, dur, spec.get("head", ""), spec.get("lines", []), spec.get("hi", ""), spec.get("circle", ""), spec.get("foot", ""))
            elif kind == "big":
                AN.big(av, dur, spec.get("text", ""), spec.get("sub", ""))
            else:
                AN.title(av, dur, spec.get("text", ""), spec.get("sub", ""))
            if os.path.exists(av + ".clicks.json"):
                anim_clicks.setdefault(re.sub(r"[a-z]$", "", tag), []).extend(t + b.get("_offset", 0) for t in json.load(open(av + ".clicks.json")))
            b = dict(b); b["visual"] = os.path.relpath(av, vdir)
        src = f"{vdir}/{b['visual']}"
        is_card = b["visual"].startswith("assets/cards")
        vf = motion_filter(b.get("motion", "in"), dur)
        if live and src.endswith(".mp4"):
            # footage or a pre-rendered animation: trim (slowed a little if short), grade footage, loop if needed
            fd = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
            ss = float(b.get("clip_start", 0))
            foot = "/footage/" in src and not modern
            slow = "setpts=1.25*PTS," if foot else ""
            g = (f"{slow}fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                 + (foot_grade
                    if foot else "") + "format=yuv420p")
            img = src
            cmd = ["ffmpeg", "-y", "-stream_loop", "-1" if fd - ss < dur else "0", "-ss", f"{ss:.2f}", "-i", src]
            vf = g
        elif live and not is_card:
            img = f"{work}/mot_{tag}.mp4"
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import motion as MO
            MO.render(src, img, dur, b.get("mode", "auto"), b.get("motion", "in"), tuple(b.get("focus", b.get("_focus", (0.5, 0.4)))),
                      float(b.get("fog", 0)), seed=b.get("_seed", 0) + int(re.sub(r"\D", "", b["id"]) or 0),
                      clean=modern, side="right" if (b.get("_seed", 0) + int(re.sub(r"\D", "", b["id"]) or 0)) % 2 else "left")
            cmd = ["ffmpeg", "-y", "-i", img]
            vf = "format=yuv420p"
        else:
            img = f"{work}/img_{tag}.jpg"
            prep_image(src, img, b.get("grade", not is_card and not modern))
            cmd = ["ffmpeg", "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", img]
            if live and is_card:
                bgimg = card_bg.get(re.sub(r"[a-z]$", "", tag))
                if bgimg and not b.get("no_bg"):
                    # the card floats over a dimmed, slowly moving archive picture (never text on dead black)
                    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
                    import motion as MO
                    mv = f"{work}/cardbg_{tag}.mp4"
                    MO.render(f"{vdir}/{bgimg}", mv, dur, "flat", MOVES[len(tag) % 4], (0.5, 0.4), 0.5, W=960, H=540, seed=len(tag), clean=modern)
                    cmd = ["ffmpeg", "-y", "-i", mv, "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", img]
                    cardv = vf.replace(",format=yuv420p", "")
                    vf = None
                    fcb = (f"[0:v]scale={W}:{H},gblur=sigma=6,colorlevels=romax=0.42:gomax=0.38:bomax=0.34,format=gbrp[b0];"
                           f"[1:v]{cardv},fade=t=in:st=0:d=0.4,format=gbrp[c0];"
                           f"[b0][c0]blend=all_mode=lighten,noise=alls=6:allf=t,format=yuv420p")
                else:
                    vf = (vf.replace(",format=yuv420p", "") + f",fade=t=in:st=0:d=0.4,noise=alls=7:allf=t,format=yuv420p")
        if vf is None:
            if b.get("caption"):
                cap = f"{work}/cap_{tag}.png"; caption_png(b["caption"], cap)
                cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", cap]
                fcb = fcb.replace(",format=yuv420p", "[bc];[2:v]format=rgba,fade=t=in:st=0.6:d=0.6:alpha=1[cp];[bc][cp]overlay=0:0,format=yuv420p")
            cmd += ["-filter_complex", fcb + "[v]", "-map", "[v]"]
        elif b.get("caption"):
            cap = f"{work}/cap_{tag}.png"
            caption_png(b["caption"], cap)
            cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", cap]
            fc = (f"[0:v]{vf}[bg];[1:v]format=rgba,fade=t=in:st=0.6:d=0.6:alpha=1,"
                  f"fade=t=out:st={max(1.5, min(6.0, dur - 1.0)):.2f}:d=0.8:alpha=1[c];"
                  f"[bg][c]overlay=0:0,format=yuv420p[v]")
            cmd += ["-filter_complex", fc, "-map", "[v]"]
        else:
            cmd += ["-vf", vf]
        cmd += ["-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", out]
        sh(cmd)
        return out

    import multiprocessing as mp
    global _CLIP
    _CLIP = clip
    with mp.get_context("fork").Pool(4, initializer=_ini, maxtasksperchild=6) as ex:
        clips = ex.map(_go, range(len(beats)), chunksize=1)
    for b in beats:
        anim_clicks[b["id"]] = json.load(open(f"{work}/clip_{b['id']}.key.clk"))
    if outro:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import cards as CA
        card, oc = f"{work}/outro.png", f"{work}/clip_outro.mp4"
        # modern cases: no photo here, police pictures are shown whole and never as decoration
        oi = edit.get("outro_img", lastimg)      # "outro_img": "" = a neutral card without a picture of this case
        CA.outro(card, f"{vdir}/{oi}" if oi and not modern else "")
        sh(["ffmpeg", "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{outro:.3f}", "-i", card,
            "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", oc])
        clips.append(oc)

    # a clip shorter than its beat silently ends the whole film there (1 Jan 2027: two minutes lost), so check before the join
    for b_, tl_, c_ in zip(beats, timeline, clips):
        dur_ = float(sh(["ffprobe", "-v", "error", "-show_entries", "stream=duration", "-of", "csv=p=0", c_]).split()[0])
        if dur_ < tl_["vis"] - 0.1:
            if os.path.exists(f"{work}/clip_{b_['id']}.key"): os.remove(f"{work}/clip_{b_['id']}.key")
            sys.exit(f"SHORT CLIP {b_['id']}: {dur_:.2f}s, needs {tl_['vis']:.2f}s; its key is removed, run again")
    if "--clips" in sys.argv:          # only the loose clips, for a contact sheet before the join (learnings P166, P171)
        json.dump(timeline, open(f"{vdir}/out/timeline_clips.json", "w")); print("clips ready, not joined"); return
    # 3. cross-dissolve chain
    inputs, fc, last, off = [], [], "0:v", 0.0
    for c in clips:
        inputs += ["-i", c]
    for i in range(1, len(clips)):
        off += timeline[i - 1]["vis"]
        fc.append(f"[{last}][{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[x{i}]")
        last = f"x{i}"
    video = f"{work}/video.mp4"
    ctas = [c for c in edit.get("cta", []) if any(tl["id"] == c["beat"] for tl in timeline)]
    cta_clicks = []
    if fc and ctas:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import cta as CT
        import soundfile as sf
        from short_story import pauses, words_of
        for k, c in enumerate(ctas):                # the pointer clicks when the narrator says "like" and "subscribe"
            tl = next(tl for tl in timeline if tl["id"] == c["beat"]); wav, wsr = sf.read(f"{work}/vo_{c['beat']}.wav", dtype="float32")
            ws = words_of(beats_txt[c["beat"]], 0, tl["speech"], pauses(wav[:int(tl["speech"] * wsr)], wsr))
            s0, lk, sb = CT.spoken([w for g in ws for w in g], float(c["at"]) if "at" in c else None)
            at = tl["start"] + s0; btn = f"{work}/cta{k}.mov"; CT.mov(btn, W, H, FPS, like=lk, sub=sb); cta_clicks += [at + lk, at + sb]
            inputs += ["-itsoffset", f"{at:.3f}", "-i", btn]
            fc.append(f"[{last}][{len(clips) + k}:v]overlay=0:0:eof_action=pass[c{k}]")
            last = f"c{k}"
    if fc:
        fc[-1] = fc[-1].rsplit("[", 1)[0] + "[vout]"
        sh(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[vout]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", video])
    else:
        os.replace(clips[0], video)

    # 4. mix narration + looped music bed (+ v2 sound design), fade in/out, normalise for YouTube
    music = f"{vdir}/assets/audio/{audio['music']['file']}"
    mdb = edit.get("music_db", -24)
    out = f"{vdir}/out/{slug}{'_preview' if preview else ''}.mp4"
    if live:
        ev, prev_kind = [{"t": x, "kind": "mouse", "gain": 0.7} for x in cta_clicks], None; acts = 0; amb = None
        for i, (b, tl) in enumerate(zip(beats, timeline)):
            v = b.get("shots", [b["visual"]])[0]
            v = v if isinstance(v, str) else "assets/cards/anim"
            kind = "foot" if v.endswith(".mp4") else "card" if v.startswith("assets/cards") else "img"
            st = tl.get("vstart", tl["start"]) if i == 0 else tl["start"] - float(b.get("pause_before", 0))
            if float(b.get("pause_before", 0)) >= 1.0 and i > 0:
                br = b.get("break") or ("hit", "none", "low", "none", "riser")[acts % 5]; acts += 1   # never the same act change twice in a row
                if br in ("hit", "riser"): ev.append({"t": max(0, st - 1.8), "kind": "riser", "dur": 1.8, "gain": 0.55 if br == "hit" else 0.7})
                if br in ("hit", "low"): ev.append({"t": st, "kind": br, "gain": 0.8})
            elif i > 0 and kind != prev_kind:
                ev.append({"t": max(0, st - 0.35), "kind": "whoosh", "gain": 0.7})
            if "/footage/" in v:
                ev.append({"t": st, "kind": "rumble", "dur": tl["vis"], "gain": 0.8})
            for x in b.get("fx", []): ev.append({"t": st + float(x["at"]), "kind": x["kind"], "gain": float(x.get("gain", 0.6))})
            if b.get("amb"):                                   # the air of the place: holds until the next beat that names one ("none" ends it)
                if amb: amb["dur"] = st - amb["t"] + 0.8
                amb = {"t": max(0, st), "kind": "amb:" + b["amb"], "gain": float(b.get("amb_gain", 1.0)), "dur": total - st} if b["amb"] != "none" else None
                if amb: ev.append(amb)
            cj = f"{vdir}/{v}.clicks.json"
            if os.path.exists(cj):
                ev += [{"t": st + c, "kind": "click", "gain": 0.45} for c in json.load(open(cj))]
            ev += [{"t": st + c, "kind": "click", "gain": 0.45} for c in anim_clicks.get(b["id"], [])]
            prev_kind = kind
        json.dump(ev, open(f"{work}/sfx_events.json", "w"))
        sfx = f"{work}/sfx.wav"
        py = os.path.expanduser("~/kvenv/bin/python") if os.path.exists(os.path.expanduser("~/kvenv/bin/python")) else sys.executable
        sh([py, os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx.py"), sfx, "--len", f"{total + 2:.2f}", "--events", f"{work}/sfx_events.json"])
        af = (f"[1:a]aloop=loop=-1:size=2e9,atrim=0:{total:.3f},aformat=channel_layouts=stereo,volume={mdb + 3}dB,"
              f"afade=t=in:d=0.3,afade=t=out:st={total-4:.3f}:d=4[m];"
              f"[2:a]highpass=f=65,acompressor=threshold=-21dB:ratio=2.2:attack=10:release=160:makeup=1.3,aformat=channel_layouts=stereo,asplit=2[n][sc];"
              f"[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=600[md];"
              f"[3:a]aformat=channel_layouts=stereo,atrim=0:{total:.3f},volume={edit.get('sfx_db', -6)}dB[fx];"
              f"[n][md][fx]amix=inputs=3:duration=first:normalize=0[a]")
        mixwav, finwav = f"{work}/mix.wav", f"{work}/final.wav"
        sh(["ffmpeg", "-y", "-i", video, "-i", music, "-i", narration, "-i", sfx, "-filter_complex", af, "-map", "[a]", "-ar", str(SR), "-c:a", "pcm_f32le", mixwav])
        master(mixwav, finwav)
        sh(["ffmpeg", "-y", "-i", video, "-i", finwav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
            "-movflags", "+faststart", "-shortest", out])
    else:
        af = (f"[1:a]aloop=loop=-1:size=2e9,atrim=0:{total:.3f},volume={mdb}dB,"
              f"afade=t=in:d=0.3,afade=t=out:st={total-4:.3f}:d=4[m];"
              f"[2:a]aformat=channel_layouts=stereo[n];"
              f"[n][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        sh(["ffmpeg", "-y", "-i", video, "-i", music, "-i", narration, "-filter_complex", af,
            "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-ar", str(SR), "-movflags", "+faststart", "-shortest", out])

    # 5. captions (sentence-level, timed by character share within each beat)
    def ts(s):
        h, m = divmod(int(s), 3600); m, sec = divmod(m, 60)
        return f"{h:02}:{m:02}:{sec:02},{int((s-int(s))*1000):03}"
    n, lines = 1, []
    for tl in timeline:
        sents = re.split(r"(?<=[.?!\"])\s+(?=[A-Z\"])", beats_txt[tl["id"]])
        total_c = sum(len(s) for s in sents)
        cur = tl["start"]
        for s in sents:
            d = tl["speech"] * len(s) / total_c
            lines.append(f"{n}\n{ts(cur)} --> {ts(cur + d)}\n{s}\n"); n += 1; cur += d
    open(f"{vdir}/out/captions.srt", "w").write("\n".join(lines))
    print(f"done: {out}  ({total/60:.1f} min)")


if __name__ == "__main__":
    main()
