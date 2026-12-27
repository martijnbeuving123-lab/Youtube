#!/usr/bin/env python3
"""Build the Fiverr gig demo reel and the three gallery images from the Crippen video.

    python3 freelance/fiverr/build.py     (needs ffmpeg, Playwright's node module)
Reel -> out/fiverr/demo-reel.mp4 (not in git), images -> freelance/fiverr/images/
"""
import base64, json, os, re, subprocess as sp
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
SRC, OUT, IMG = f"{R}/deliveries/crippen/crippen.mp4", f"{R}/out/fiverr", f"{R}/freelance/fiverr/images"
os.makedirs(OUT, exist_ok=True); os.makedirs(IMG, exist_ok=True)
END, CARD = 48.3, 6.0
# (start in reel, source time of the picture)
CUTS = [(0, 1), (8.4, 495.5), (15.8, 20), (23.2, 122), (28.5, 750), (33.6, 715.5), (41.6, 663)]
LABELS = [(8.8, 15.4, "ARCHIVE IMAGES, SOURCED AND CREDITED"), (16.2, 22.8, "CUSTOM MAPS"),
          (23.6, 33.2, "RESEARCHED, ORIGINAL SCRIPT"), (34, 48, "NARRATION + MUSIC + CAPTIONS")]
run = lambda c: sp.run(c, check=True)
frame = lambda t, n: run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", SRC, "-frames:v", "1", "-q:v", "2", f"{OUT}/{n}.jpg"])
for t, n in [(4, "telegram"), (122, "portrait"), (750, "dock"), (550, "map"), (704, "quote")]: frame(t, n)
b = lambda n: "data:image/jpeg;base64," + base64.b64encode(open(f"{OUT}/{n}.jpg", "rb").read()).decode()
CSS = """*{box-sizing:border-box;margin:0}body{width:1280px;height:769px;background:#0f0e0c;color:#f2ead8;font-family:'Liberation Serif',serif;overflow:hidden;position:relative}
h1{font-size:92px;line-height:1;font-weight:700}.r{width:200px;height:10px;background:#c03428;margin:30px 0}.s{font:500 34px/1.35 Inter,sans-serif;color:#d8cdb4}
.p{position:absolute;inset:0;padding:70px}"""
incl = ["Researched script, with source list", "Clear British AI narration", "Archive images with credits", "Maps and quote cards (Standard, Premium)", "Music and English captions", "Ready to upload, 1080p MP4"]
pages = {
 "1-cover": f"<img src='{b('portrait')}' style='position:absolute;height:900px;right:-460px;top:-50px'><div style='position:absolute;inset:0;background:linear-gradient(90deg,#0f0e0c 48%,transparent 72%)'></div><div class=p style='padding-top:150px'><h1>HISTORY &<br>TRUE CRIME<br>VIDEOS</h1><div class=r></div><div class=s>Script, narration and edit<br>for faceless YouTube channels</div></div>",
 "2-included": "<div class=p><h1 style='font-size:72px'>What you receive</h1><div class=r></div>" + "".join(f"<div class=s style='font-size:38px;padding:15px 0;border-bottom:1px solid #3a352c;color:#f2ead8'>{x}</div>" for x in incl) + "</div>",
 "3-frames": "<div class=p style='padding:54px 60px'><h1 style='font-size:58px;margin-bottom:34px'>Frames from a finished video</h1><div style='display:grid;grid-template-columns:1fr 1fr;gap:20px'>" + "".join(f"<img src='{b(n)}' style='width:100%;height:282px;object-fit:cover'>" for n in ["telegram", "map", "dock", "quote"]) + "</div></div>",
 "endcard": "<div class=p style='display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center'><h1 style='font-size:76px'>Your topic. Your channel.</h1><div class=r></div><div class=s>Script, narration, archive images, edit</div></div>"}
shots = {k: "<meta charset=utf8><style>" + CSS + "</style>" + v for k, v in pages.items()}
js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const s=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
for(const k in s){const e=k==='endcard';const p=await b.newPage({viewport:{width:1280,height:e?720:769},deviceScaleFactor:e?1.5:1});await p.setContent(s[k].replace('height:769px',e?'height:720px':'height:769px'));await p.screenshot({path:process.argv[e?3:4]+'/'+k+'.jpg',type:'jpeg',quality:93});}await b.close()})()"""
open(f"{OUT}/s.json", "w").write(json.dumps(shots)); open(f"{OUT}/s.js", "w").write(js)
run(["node", f"{OUT}/s.js", f"{OUT}/s.json", OUT, IMG])
srt = re.split(r"\n\s*\n", open(f"{R}/deliveries/crippen/captions.srt").read())[:9]
sec = lambda t: int(t[:2]) * 3600 + int(t[3:5]) * 60 + float(t[6:].replace(",", "."))
ass = lambda t: f"0:{int(t//60):02}:{t%60:05.2f}"
ev = []
for c in srt:
    l = c.strip().split("\n"); a, z = map(sec, l[1].split(" --> "))
    w = " ".join(l[2:]).split(); n = -(-len(" ".join(w)) // 80); k = -(-len(w) // n)
    for i in range(n):
        ev.append((a + (z - a) * i / n, min(a + (z - a) * (i + 1) / n, END), "C", " ".join(w[i * k:(i + 1) * k])))
ev += [(a, z, "L", t) for a, z, t in LABELS]
head = """[Script Info]
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: C,Inter,46,&H00FFFFFF,&H00000000,&H00000000,-1,1,4,0,2,200,200,130
Style: L,Inter,34,&H00FFFFFF,&H002834C0,&H002834C0,-1,3,14,0,7,70,70,64
[Events]
Format: Layer,Start,End,Style,Text
"""
open(f"{OUT}/r.ass", "w").write(head + "".join(f"Dialogue: 0,{ass(a)},{ass(z)},{s},{t}\n" for a, z, s, t in ev))
cmd = ["ffmpeg", "-v", "error", "-y"]
for i, (a, t) in enumerate(CUTS):
    cmd += ["-ss", str(t), "-t", f"{(CUTS[i+1][0] if i+1 < len(CUTS) else END)-a:.2f}", "-i", SRC]
n = len(CUTS)
cmd += ["-t", str(END), "-i", SRC, "-loop", "1", "-framerate", "25", "-t", str(CARD), "-i", f"{OUT}/endcard.jpg"]
f = "".join(f"[{i}:v]setsar=1,fps=25,format=yuv420p[v{i}];" for i in range(n))
f += f"[{n+1}:v]scale=1920:1080,setsar=1,fps=25,format=yuv420p,fade=in:d=0.5[e];" + "".join(f"[v{i}]" for i in range(n))
f += f"[e]concat=n={n+1}:v=1[c];[c]ass={OUT}/r.ass[v];[{n}:a]afade=out:st={END-0.4}:d=0.4,apad=pad_dur={CARD}[a]"
run(cmd + ["-filter_complex", f, "-map", "[v]", "-map", "[a]", "-t", str(END + CARD), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/demo-reel.mp4"])
