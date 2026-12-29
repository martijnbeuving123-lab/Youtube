# Daily production run

A scheduled task starts a fresh session every morning (about 05:35 Amsterdam time since 30 Dec 2026). That session
follows this runbook. **Deadline: the video is uploaded to YouTube as private by 17:00 Amsterdam
time**, **scheduled at upload to go public at 18:00 today**; the one Short is scheduled at upload for
**12:00 tomorrow**, on YouTube and on TikTok fortyn-clips (owner's decisions 2026-12-02 and
2026-12-29; steps 6b and 8). This one task also does the check and comment replies (8b) and, on Sundays,
the weekly review (8c); there are no separate daily-check or weekly-review tasks any more.

The owner decided on 2026-11-27:
- one new 20-minute video every day;
- no script approval in advance: the owner approves by watching the private upload in Studio;
- Claude uploads as private only. Never public or unlisted. (Since 2026-12-02 the upload itself
  carries the publish time: long video today 18:00, Short tomorrow 12:00; no other times.)

**New 29 Dec 2026, from the owner: `ceo-standard.md` sections 7 (greenlight: will this land?) , 8 (retention: action, fast cuts, a real
score) and 9 (craft: a real documentary, not AI slop) win over everything older below, including the cold-open recipe and the music line.**

**Read `channel/ceo-standard.md` first (owner's decision 2026-12-27): it wins on role, case choice, titles,
thumbnails, descriptions and the two judge gates.** Read `CLAUDE.md`, `.claude/youtube/ceo-brief.md` and `.claude/youtube/voice.md` first.

## PRODUCTION STANDARD v2 — owner's decision 2026-12-13 (overrides older lines below and in older task prompts)
Why: research 13 Dec (`reports/strategy/2026-12-13-*.md`) — the "AI voice + static archive stills + text cards" format is
saturated by a dozen clone channels at 4–300 views, and YouTube's inauthentic-content policy (2025–26) targets exactly
"stock-image slideshows with a voiceover". The owner wants: moving pictures, photos that come alive, gripping stories,
clickable bright thumbnails, sharp titles and descriptions, monetisable (not too AI). Every video must meet ALL of this:
1. **Moving picture, always.** Render with `~/kvenv/bin/python tools/render.py` (v2 "live" style is the default):
   every archive photo becomes a parallax/depth shot (`tools/motion.py`), cards float over a dimmed moving photo,
   the picture changes every 4–7 s, a synthesised sound-design layer (whooshes, riser + hit at act changes, typewriter
   on documents) runs under the voice. Never a static photo, never text on dead black for more than a moment.
2. **Real footage in every video:** at least 3 public-domain film clips (`tools/footage.py`, Library of Congress) as
   establishing shots at act openings — honestly captioned ("a station, 1897 · illustrative").
3. **Animated evidence:** at least 4 key documents/records as `tools/anim.py doc` animations (typewriter on, red
   highlight sweep, hand-drawn red circle on the decisive word), plus `anim.py big` for one-word reveals.
4. **Images per beat:** use `"shots": [...]` in edit.json — 2–3 visuals per long beat (photo + detail crop + card),
   at least 25 real archive pictures in all (≥12 different sources-images, re-framed). Fog (`"fog": 0.6`) on exteriors.
5. **Story first, forensic first as the payoff** (see step 3: cold open recipe, re-hooks).
6. **Thumbnail v2** (`tools/thumbnail_case.py`, step 7): ONE big real face (45–55 % of the frame), 1–3 huge words,
   one red word, bright split-tone — no more two small portraits under a six-word headline.
7. **Title/description v2** (step 7): hook in the first ~45 characters, then the case name; description opens with
   case, year, place and the hook.
8. **AI only as atmosphere** (owner 2026-12-13: "mag een onderdeel zijn, niet te AI"): generic period atmosphere clips
   with no people's faces (fog street, gas lamp, rain, Thames, empty courtroom) from `assets/atmos/` (made with
   vidIQ `vidiq_generate_video`, 36 credits per 6 s, library built once and reused), ≤10 % of runtime, never a real
   person, never the real crime scene or event; AI disclosure Yes. Real photos and real footage stay the backbone.
**Atmosphere library (owner approved 2026-12-13, "Ja"):** on the first run on or after 16 Dec (credits renew), make ~15 clips
of 6 s with `vidiq_generate_video` (16:9, 36 credits each, ≈540 credits): gas-lit fog street at night, rain on cobbles, Thames
in fog with barges, empty Victorian courtroom, prison corridor, empty railway platform in steam, gas lamp close-up, empty
police office with a desk lamp, a country lane at dusk, a seaside promenade in fog, a churchyard at dusk, an empty
London alley, a pocket watch ticking on a desk (no faces, no real people, black-and-white archival look). Save them to
`channel/atmos/<name>.mp4` (committed; ~4 MB each) and list them in `channel/atmos/README.md` with prompt, date and
"AI-generated atmosphere". Use them in edit.json like footage (caption "atmosphere · AI-generated"), ≤10 % of runtime.
QA before upload (add to step 6): no shot longer than 8 s without movement; ≥3 footage clips; ≥4 animated documents;
thumbnail checked at 168×94 px next to the niche outliers sheet (`deliveries/demo/vergelijking-niche.jpg`).
Time: the v2 render takes ~3.5× real time (≈60–75 min for 20 min on 4 cores) — start it by ~11:30 at the latest.
Work on branch `claude/pensive-cerf-dz4nqf` (the branch the scheduled task names), and commit and push after every step so a crashed
session can resume.

## OWNER'S DECISIONS 2026-12-26: new voice, two modern cases a week (overrides older lines here and in task prompts)
**Voice.** The narrator is the owner's choice "stem 2": Qwen3-TTS, free, runs here (step 5). No paid voices, no credits.

**Modern cases: every Tuesday and Friday** (Amsterdam date). The other five days stay historical. A modern case:
1. **Date:** the crime, or the arrest and trial that solved it, lies in 2010 or later; prefer 2020-2023.
2. **Really closed:** convicted, sentenced and no appeal, retrial or challenge pending. Search the web for the newest
   status on the day itself and write the source and its date in `research.md`. (Example: Alex Murdaugh, convicted in
   2023, had the convictions overturned in May 2026: not usable.) No defendants or victims named against a court order,
   no child victims, no sexual detail.
3. **Sources:** court documents first (sentencing remarks on `www.judiciary.uk`, `www.cps.gov.uk`, `www.justice.gov`),
   then at least two serious news reports. State only what the court established. Relatives are alive: name the victims
   with respect, no private details, no addresses.
4. **Pictures: only the real material of this case, in its real colours. No stock video, no stock photos, no AI
   pictures or AI atmosphere, no "illustrative" old film** (the "real footage" and "atmosphere" rules above do not apply).
   Look for: the police press photos (offender, CCTV stills, evidence, scene), bodycam or CCTV video, court exhibits,
   photos of the real place, pages of the real court documents, a map of the real place made by us.
   - `python3 tools/case_media.py --search-police "<name>"` and `--search-commons "<name>"`, then
     `python3 tools/case_media.py videos/<slug> <name>=<page url>`. It accepts only licences we can show (police
     "Media Use", public domain, CC0/BY/BY-SA, OGL). US cases are often richest: federal and several states' police
     and court material is public domain. Met Police videos are behind a bot check: do not work around it.
   - **Never copy photos or clips from news sites, agencies, social media or other YouTube videos**: they are
     someone's property and cost the channel claims or strikes. Say what a missing picture showed, or show the
     court's own words about it.
   - "Media Use" photos stay unaltered: no cut-out, no recolouring, no drawing on them. Credit "Metropolitan Police".
5. **Check the pictures before choosing the case:** at least 8 real photos or clips of the case, or take the next
   candidate. If none of 5 candidates reaches 8, make a historical case that day and say so at the top of the report;
   move the modern slot to the next day. Never fill the gap with stock.
6. **edit.json gets `"look": "modern"`**: true colours, plain slow moves, no sepia, grain or cut-outs. Leave out `fog`.
   Gate: `python3 tools/image_check.py videos/<slug> --min 8 --modern` must say OK before rendering.
7. **Thumbnail:** `tools/thumbnail_case.py ... --colour`; add `--framed` for a police press photo (shown whole).
8. Script and packaging as always, but the opening uses the modern moment (a call, a camera, a phone record). Put
   `modern` in the `case` notes of `channel/pipeline.md`, so the weekly review can compare modern with historical.

## OWNER'S DECISION 2026-12-26: end screen and "Watch next" on every long video
- `tools/render.py` adds a 20-second closing picture after the last word by itself (YouTube's end screen goes over it).
  It is no part of the script: do not write narration for it. Check one frame of it in the QA. The film is 20 s longer.
- **Watch next link:** in every long video's description, directly after the opening paragraph(s) and before CHAPTERS:
  `▶ Watch next: <title of an earlier long video> https://www.youtube.com/watch?v=<id>`. Choose a long video that is
  **public now** (check with yt-dlp), closest in theme, and among equals the one with the best retention. Not the same
  one as in the previous 3 videos. Use it in the Facebook description too only if it fits.
- The clickable end screen itself can only be set in YouTube Studio: a separate task in the owner's Claude desktop app
  does that (`channel/endscreen-task.md`). Do not try it from the cloud and do not report it as done.

## 0. Check (5 min)
- **vidIQ is used for the upload only** (owner's decision, 2026-11-27). Topic research, script,
  packaging and SEO use the repo skills (`yt-viral`, `yt-script`, `yt-package`, `yt-seo`); voice
  and music are made locally for free. Do not call other vidIQ tools.
- Set up the tools: `bash tools/setup.sh` (venv `~/kvenv` for the tools, `~/qvenv` with the Qwen3-TTS voice).
- `TZ=Europe/Amsterdam date`. If the previous run left a half-finished video (see
  `channel/pipeline.md`), finish that one first instead of starting a new case.
- Are the vidIQ tools (`mcp__vidIQ__*`) available (ToolSearch)? Only step 8 needs them. If they are
  missing, do everything up to the render, push, and report that the scheduled task needs the
  vidIQ connector added in claude.ai.

## 1. Pick the case with the most viral potential (30 min, no credits)
The owner wants every video to be the case with the **highest chance of going viral** that day.
Decide on data, not on a fixed order. Read `channel/playbook.md` (what works, with evidence)
and `channel/niche-leaderboard.md` (this week's outliers in the niche) first.

1. **Candidates (8-12).** Combine:
   - the unproduced cases in `channel/pipeline.md` and the latest shortlist;
   - **`yt-viral`**: `~/kvenv/bin/python tools/collect_channels.py channel/competitors.txt > /tmp/collected.json`,
     then `python3 .claude/skills/yt-viral/swipe.py /tmp/collected.json --min 2.0`. Which cases and
     angles beat their channel's own median? Name the formula, as the skill says;
   - WebSearch for anniversaries this week, new documentaries, series or news that put an
     old case back in the spotlight, and for search interest in the case name.
2. **Score** each candidate 1-10 on the ten criteria in `.claude/youtube/ceo-brief.md`, with the
   evidence next to each score (outlier multiples, news, competition seen in the swipe file).
   Weight demand, outlier evidence and topicality double. Write it to `channel/selection/<date>.md`.
3. **Pick the highest total** that also passes the hard limits: closed case, strong sources, no
   accusation of anyone not convicted, advertiser-safe enough to monetise, not already Produced.
   Fit with the channel counts as a criterion, not a ban. Tuesday and Friday: modern cases only (see above).
   **A case already on the channel in any form counts as Produced**, also an older public
   version or a short series: check the public video list (TubeAlfred `youtube_channel_videos`)
   as well as the case log. Two public videos of one case look repetitive to a Partner Program
   reviewer (weekly review 2026-11-29: Crippen exists twice, public zfbMUna7tSM and private
   LBPAjuWjXI8).
4. Add new candidates to the case log so they are not researched twice.
5. **YouTube check (owner's rule, 3 Dec): never make a video that already exists in this form.**
   Before any research or script, search YouTube for the chosen case (its common name plus 2-3
   variants, e.g. the victim's or killer's name and "case"/"murder"). Use
   `yt-dlp --flat-playlist -J "ytsearch20:<query>"` (`pip install yt-dlp` if missing), the
   tubealfred `youtube_search_query` tool, or WebSearch. Not the vidIQ research tools.
   For the long-form videos that are really about this case, note the title, channel, views,
   upload date and **angle** (what the video is built around). Then decide:
   - **Little or nothing on YouTube** → make it.
   - **Good views, but no video tells it from our angle** (the forensic or policing first) → make it:
     the demand is proven and ours is new.
   - **A strong video with the same angle already exists** (built around the same forensic or
     policing first, at least 100k views, uploaded in the last 3 years) → skip it and run this
     check on the next-highest candidate.
   - **Many videos, but the best one has under 10k views** → skip it: too little demand.
   Write the results (links, views, dates, angles and the decision) under a "YouTube check"
   heading in `channel/selection/<date>.md`, and mark a skipped case "Skipped: YouTube check"
   in the case log. If no candidate passes, take the best one that has a clearly different angle
   and say so in the report.

6. **Greenlight (owner, 29 Dec): `ceo-standard.md` section 7** for the best 3 candidates: two hits, one flop, our own evidence, the opening
   scene, three more action scenes, faces, forecast. Row in `channel/forecast-log.csv`. A case that fails is dropped here, before it costs a day.

Packaging and scripts also use the repo skills: `/yt-script` (hookscore.py), `/yt-package`
(title.py), `/yt-seo`, `/yt-chapters`.

## 2. Research (60 min) → `videos/<slug>/research.md`
- **Primary source first.** For a trial at the Old Bailey up to 1913, fetch the verbatim
  trial account: `python3 tools/oldbailey_get.py --search "<surname> murder" --year <year>`, then
  `python3 tools/oldbailey_get.py videos/<slug> <trial id>` (saves `sources/oldbailey-<id>.txt`).
  Quote witnesses and the judge from it, with the citation. Never put the page scans in the video
  (non-commercial licence).
- Then Wikipedia via `https://en.wikipedia.org/w/index.php?title=<Title>&action=raw`, the
  National Archives catalogue (`https://discovery.nationalarchives.gov.uk/API/search/records?sps.searchQuery=<words>`,
  `Accept: application/json`) for file references, and archive.org search/metadata
  (`archive.org/advancedsearch.php`, `archive.org/metadata/<id>`) to cite books such as the
  *Notable British Trials* volumes. archive.org file downloads do NOT work from here (they
  redirect to storage servers outside the allowlist).
- Every fact sourced, contested points marked ⚠, as in `videos/crippen/research.md`. Say in the
  report which primary sources were used.

## 3. Script (45 min) → `script.md` and `beats.json`
- **Retention first (`ceo-standard.md` section 8):** list the case's action scenes, put the strongest one first and let it run to about 1:20. Tag
  beats in `beats.json` with `"scene": "action"` and `"turn": "<what is new>"`. Then
  `python3 tools/pace_check.py videos/<slug> --script` must say OK **before the voice is started**.
- **v2 story rules (2026-12-13, research):**
  - (the timings in this item are replaced by section 8: one running scene until about 1:20, the ask after it)
    **Cold open, done by 40 s:** 0–8 s the most striking concrete moment told as a scene (the bag opened, the body
    found, the arrest), 8–25 s the stakes and the central question, 25–40 s the promise of the payoff; then
    the cliffhanger and the like + subscribe ask with the button (`ceo-standard.md` section 3, "Stay, like, subscribe";
    0:25–1:00), then "This is Precinct Archive." at ~0:50–1:00. No date-time-place throat-clearing first.
  - **Lead with the human hook** (killer next door, wrongful conviction, poisoner, got away with it); the forensic
    "first" is the CLIMAX, not the intro lecture (research: forensic-first framing alone gets <100 views).
  - **Re-hook every 60–120 s**; every chapter ends on an open question; one protagonist per act with a want.
  - Write for the eye: name what is on screen ("this bag", "this invoice") so the edit can show it.
  - 3,000–3,250 words (≈20 min); brief the script agent with that range.
- **Originality:** follow `channel/originality-rules.md` (own angle, analysis passages, an opening
  unlike the last 10 videos, no boilerplate). Owner's decision 2026-11-27.
- About 3,000 words, 50-60 beats, each with `[ON SCREEN: ...]`. Structure and voice as in
  `voice.md`. Run the `yt-script` hook scorer on 5 hooks and keep the best.
- `beats.json`: `[{"id": "01", "screen": "...", "text": "narration"}]`, as in `videos/crippen/`.

## 4. Images (start early, right after the case is chosen)
Wikimedia Commons rate-limits this cloud's shared IP (HTTP 429 on almost every request), so it
can no longer be the main source. Use the sources in this order, and aim for **at least 12 real
archive images** per video:
1. **Wellcome Collection, digitised books** (the richest source; whole public-domain books
   with plates and photographs: police and detective manuals, forensic and medico-legal
   textbooks, trial reports, prison and asylum records, period newspapers):
   - `python3 tools/wellcome_get.py --books "<words>" --before 1935` lists usable works
     (public domain, CC0, CC BY only). Search short terms: the forensic first ("finger prints",
     "Bertillon", "firearms", "poisons", "medical jurisprudence"), "police", "Scotland Yard",
     "criminal", the town, the prison, the newspaper.
   - `python3 tools/wellcome_get.py --sheet <work id> /tmp/sheet.jpg 1-120` makes a numbered
     contact sheet; **look at it** (Read the image) to spot the plates, photos and diagrams.
   - `python3 tools/wellcome_get.py videos/<slug> <name>=<work id>:<page>[:x,y,w,h]` downloads
     a page, cropped to the plate with the percent box (e.g. `:5,15,90,40`). Look at the result.
2. **Wellcome Collection, single images**: `python3 tools/wellcome_get.py --search "<words>"`,
   then `python3 tools/wellcome_get.py videos/<slug> <name>=<image id> ...`. Never CC BY-NC
   (the channel is monetised); the tool refuses it and writes the credit CC BY requires.
3. **Library of Congress** (`tools/loc_get.py --search` / fetch): good for US and some British
   press photos. It also rate-limits at times (429): try again later in the run.
4. **Wikimedia Commons** (`tools/commons_get.py`): blocked for this cloud almost all the time
   (HTTP 429 for every client, Hermoso included). Only a background job for one or two images
   found nowhere else, e.g. the defendant's police photo. Never wait on it.
- **Gate before rendering:** `python3 tools/image_check.py videos/<slug> --min 12`. If it fails,
  search more (other terms, other books) before rendering. Only if three more searches still
  give nothing, render anyway and put the shortfall at the top of the report.
- **When choosing the case (step 1):** do a quick `--books` and `--search` for each of the top
  three candidates. A case with fewer than about 8 findable real images loses points on
  visual potential.
- All tools write to the same `credits.json` / `credits.md`; `finalize_metadata.py` puts the
  used ones in the description.
- **Thumbnail:** the right-hand photo must be a real archive image (from any of these
  sources). Only if none arrived, use a period object or place, never an illustration of a person.
- **Prefetch:** at the end of the run, start downloads for tomorrow's case so they are there
  in the morning.
- Cards with `tools/cards.py` (title, text, quote, telegram); maps with `tools/maps.py`
  (needs `pip install basemap basemap-data-hires` in a venv).
- Never AI images of real victims or perpetrators. Check every image visually before using it.

## 4b. Gate A: the independent judge (`ceo-standard.md` section 4), before the voice

## 5. Audio (20 min) → `audio.json`
- Voice (owner's choice 2026-12-26): `~/kvenv/bin/python tools/voiceover.py videos/<slug>` (Qwen3-TTS, the house
  narrator in `channel/voice/`). It speaks every beat of `beats.json` and writes `assets/audio/vo.wav` and `audio.json`
  with per-beat start times. **It takes about an hour (2.7x real time, measured 26 Dec): start it in the background the moment
  `beats.json` is final** and collect images meanwhile; do not render at the same time. It resumes if interrupted.
  Only if it cannot be finished by 14:30: the whole video with `--engine kokoro`, and say so at the top of the report.
  Never mix two voices in one video.
- Music comes **after** `edit.json` (step 6): a score per scene. Give beats a `"mood"` (list in `tools/music.py`), then
  `~/kvenv/bin/python tools/music.py videos/<slug> --key D --seed <day of the month>`; vary the key. `"music_db": -17`.
- Listen-check: spot-check a few beats for mispronounced names; fix with phonetic spelling in
  `beats.json` (never in `script.md`) and re-run with `--only <ids>` to test.

## 6. Edit and render (40 min + ~70 min render)
- **v2 edit (2026-12-13):** per beat `"shots"` (2–3 visuals for beats over 7 s), `"fog"` on exteriors,
  footage clips at each act opening (`assets/footage/*.mp4`, captioned "illustrative"), `anim.py` documents for the
  key records (they write `.clicks.json` for the typewriter sound). Render: `~/kvenv/bin/python tools/render.py videos/<slug>`
  (test first with `--preview 6` and look at sampled frames). Final file ~1.5 GB: upload with `localFile`.
  edit.json v2 beat example:
  `{"id": "07", "visual": "assets/img/kaye.jpg", "caption": "Emily Kaye · Trial of Patrick Mahon, 1928", "fog": 0,
    "shots": ["assets/footage/station.mp4", {"anim": {"kind": "doc", "head": "EXHIBIT 22 · GLADSTONE BAG",
    "lines": ["women's clothing, torn, blood-stained", "racquet case marked E.B.K."], "hi": "blood-stained",
    "circle": "E.B.K.", "foot": "our typed transcription · <source>"}}, "assets/img/kaye.jpg"],
    "captions": {"assets/footage/station.mp4": "a station, 1897 · illustrative · Library of Congress"}}`
  Captions attach to the shot of their own picture; animations are rendered to the shot's exact length;
  `{"anim": {"kind": "big", "text": "E. B. K."}}` for a one-line reveal; `"mode": "portrait"|"depth"` forces the
  motion type; `"no_bg": true` keeps a card on plain dark.
- **Pace gate (29 Dec):** action beats get `"pace": "fast"` with 4-8 `shots`, every scene a `"mood"`; a ready-made clip that holds several
  pictures gets `"cuts": <number>`. Make the score, then `~/kvenv/bin/python tools/pace_check.py videos/<slug>` must say OK before any render.
- **Gate B: the independent judge** on a `--preview` render, before the full render (`ceo-standard.md` section 4).
- **Originality gate first:** check `channel/originality-rules.md` rules 1–6 and record the result
  in `metadata.md`. Fix before rendering; never skip it for the deadline.
- `edit.json` (beats with visual, motion, caption, pause_before 1.4 at act changes, fallback;
  `music_db` -17; `chapters`), as in `videos/crippen/edit.json`.
- `python3 tools/render.py videos/<slug>`, then `python3 tools/finalize_metadata.py videos/<slug>`.
- QA: duration, 1080p, loudness about -14 LUFS, look at sampled frames.


## 6b. One Short for tomorrow 12:00 — YouTube and TikTok (owner's decision 2026-12-29; was three)
Every day **one** Short about today's case, the whole case in 45-58 s (`ceo-standard.md` section 6, 29 Dec), published
**tomorrow at 12:00 Amsterdam**, on YouTube (Precinct Archive) **and** on TikTok (account
**fortyn-clips**). The long video always comes first: the Short may be uploaded after the
17:00 deadline, as long as it is scheduled the same day.
**Owner's decision 2026-12-27: a Short is its own mini film around one why-question, never a cut from the long video.**
Rules and scoring: `channel/ceo-standard.md` section 6. `tools/short.py` (cutting) is retired; worked example:
`videos/lamson/shorts/story1/`.
1. **Pick** three moments of the case that each give a different, strong "Why ___?"; the judge chooses the strongest and only that
   one is made (`story1`). It needs no other knowledge of the case.
2. **Write** it as `videos/<slug>/shorts/story1/beats.json`: 10-14 spoken lines, 140-185 words, 45-58 seconds, the whole case. Line 1 is the
   winning hook, line 3 "Like and subscribe, and stay to the end, because ..." with the logo bar and mouse click (`"cta": "3"` in `story.json`). Check every sentence against `research.md`: shorter never means less true.
3. **Voice** it with `~/kvenv/bin/python tools/voiceover.py videos/<slug>/shorts/story1` (about 4-6 minutes),
   straight after the long video's voice and not during a render.
4. **Build** with `story.json` (its format is in the tool) and `~/kvenv/bin/python tools/short_story.py videos/<slug>/shorts/story1
   out/short1.mp4 --stills`. Look at the contact sheet: the first four pictures are 0.05, 1, 2 and 3 seconds. Then the
   judge. Copy to `deliveries/<slug>/short1.mp4`.
5. **Upload** it once with `vidiq_video_upload` (localFile), then ONE draft with two destinations:
   - YouTube: title = the why-question + " #Shorts" (under 100 characters); description = one line of
     context, "Watch the full case:" + the long video's link, image credits, "Narration is AI-generated.";
     category 27; `privacyStatus: "private"`; `publishAt` = tomorrow 12:00 Europe/Amsterdam
     (`date -u -d 'TZ="Europe/Amsterdam" 12:00 tomorrow' +%Y-%m-%dT%H:%M:%SZ`).
   - TikTok (fortyn-clips, `platformAccountId` from `vidiq_social_account_list`): caption = the hook + one line
     of context + "Full documentary on YouTube: Precinct Archive" + 4-5 hashtags; the owner's standing
     settings (2026-12-10): `privacyLevel: PUBLIC_TO_EVERYONE`, `allowComment: true`,
     `musicUsageConfirmed: true` (the music is our own), `isAiGenerated: true`; the same `publishAt`.
   Then `vidiq_social_post_publish`. **Before publishing, `draft_get` and check `scheduledFor` on every
   destination** (a refusal or a text update can clear it, P21/P38). Never let a Short go out on upload day
   unscheduled: if the publish with a time is refused, keep the files in `deliveries/<slug>/` and mark them
   "Short ready, not uploaded" in the pipeline.
6. **Read back:** `vidiq_social_post_status` (TikTok "completed" means delivered; note the post URL),
   and one `vidiq_user_videos` call (videoType short) for the YouTube id: `privacyStatus` private and
   `scheduledPublishAt` tomorrow 11:00Z (winter; 10:00Z in summer).
   Record it in the pipeline's Shorts table: hook, hook form, YouTube id, TikTok status.

## 7. Package → `metadata.md` and `out/thumbnail.jpg`
**v2 (owner's decision 2026-12-13, extended by `ceo-standard.md`, 2026-12-27):**
- **Thumbnail:** `~/kvenv/bin/python tools/thumbnail_case.py out.jpg --portrait <face> --pcrop 0,0,1,0.62 --scene <place>
  --text "WORD|*RED WORD*" [--label "SHORT TAG · YEAR"]` — one big real face cut out in front of the real scene, 1–3
  words (the name, or a 2-word hook that does NOT repeat the title), bright split-tone, one red word. Make 3 variants
  (different face/scene/words), view them at 168×94 next to `deliveries/demo/vergelijking-niche.jpg`, pick the one
  that reads instantly. No portrait? one real evidence object or place, big, with a red circle (`--circle`).
- **Title:** hook in the first ~45 characters, case name after it when it fits (search is a small channel's first
  traffic source): formulas that win in the niche — "The [Adjective] Case of [Name]", "[Name]: How [small thing]
  Caught a Killer", "The Murder That [famous link]", "He [did X]… [twist]". 15 options including at least 5 why/how
  questions; see `ceo-standard.md` section 3. ≤ 60 characters visible.
- **Description:** line 1–2 = name, year, place and the hook in plain words (what shows above the fold); line 3 =
  the promise; chapters with keywords; sources; image/footage credits (one line per source); 3 hashtags.
- 15 titles and 5 thumbnail concepts, made **before** the script (`ceo-standard.md` section 3).
- **First look at the previous 7 videos' thumbnails** (owner's decision 2026-12-03, every run, before
  designing): take the 7 most recent long videos from the case log in `channel/pipeline.md`, download
  their live thumbnails from YouTube (`curl -s -o prev/<id>.jpg https://i.ytimg.com/vi/<id>/maxresdefault.jpg`,
  free; fall back to `deliveries/<slug>/thumbnail.jpg`) and make one contact sheet
  (`ffmpeg -i ... -filter_complex tile=4x2` or ImageMagick `montage`). Look at it together with their
  CTR and views in `channel/performance-log.csv`. Today's thumbnail must (a) follow the style those
  videos share (the current house style below), so the channel page reads as one series; (b) not
  repeat their headline words, portraits, framing or dominant colour, so it stands out in the row;
  (c) lean towards the word and image choices of the best performers among them. After making it,
  view it next to those 7 in one contact sheet before uploading, and write one line in `metadata.md`:
  "Thumbnail vs previous 7: <how it fits, how it differs, which performer it leans on>".
- No hate symbols anywhere; never an AI-generated face, likeness or scene of a real case.
- Description, chapters, sources, image credits, tags, pinned comment.

## 8. Upload and schedule for 18:00 (by 17:00)
Owner's decisions 2026-12-02 and 2026-12-29 (18:00, was 19:00): Claude **schedules the long video for 18:00 today and the Short for
12:00 tomorrow at upload time**; the owner does nothing. This replaces "upload as private without a
publish time" (also where an older task prompt still says the daily check does the scheduling).
Scheduling at upload is free (0 credits); scheduling afterwards with `vidiq_update_video` costs 5
credits. Owner's decision 2026-12-02: the vidIQ balance is never a reason to skip scheduling; if the
upload went out without a time, schedule it straight away with `vidiq_update_video` (privacy
`private` + `publishAt`), whatever the balance, and read it back.
- `vidiq_video_upload` with `localFile` (run the command it returns), then the thumbnail via
  `vidiq_upload_image` (a public raw GitHub URL of the pushed thumbnail works; mcp.vidiq.com is
  blocked here), then `vidiq_social_post_draft_create` with `privacyStatus: "private"`,
  `categoryId: 27` and `publishAt` = **today 18:00 Europe/Amsterdam**
  (`date -u -d 'TZ="Europe/Amsterdam" 18:00 today' +%Y-%m-%dT%H:%M:%SZ`; 17:00Z in winter, 16:00Z in
  summer). If 18:00 is less than 30 minutes away (late run), use the upload time + 30 minutes,
  rounded up to the quarter hour, and say so in the report. Then `vidiq_social_post_publish`, then
  `vidiq_social_post_status` until it shows the video id and `scheduledFor`.
- Standard from 3 Dec 2026, every day: never leave a finished upload unscheduled.
- Only schedule if the originality gate passed and the render QA passed (1080p, ~20 min, loudness,
  sampled frames, thumbnail looked at). If something is wrong that you cannot fix, upload as private
  **without** a publish time and put it at the top of the report.
- Never public or unlisted immediately; never any other time.
- Record in `channel/pipeline.md`: "Scheduled <date> 18:00 (set at upload)".
- Push `out/captions.srt` and the thumbnail to `deliveries/<slug>/` so the owner can add the captions.

**Retry rule (owner's decision 2026-12-10):** if an upload or publish does not go through (a vidIQ error, a failed destination, an interrupted transfer, or a refused `vidiq_social_post_publish`), try again: first `vidiq_social_post_draft_get`, re-set `privacyStatus` private and the `publishAt` if `scheduledFor` was cleared, then publish again with the new revision. Up to 3 attempts, about 5 minutes apart (a transfer: rerun the same upload command, it resumes). Log every attempt in the pipeline. Only after the third failure: notify the owner (PushNotification) with the draft ids, keep the files in `deliveries/<slug>/`, and carry on with the rest of the run.

## 8b. Check and comment replies (replaces the evening daily check, owner 2026-12-10)
- Read back today's long video and the Short (step 6b.6 and step 8); fix anything unscheduled straight
  away (`vidiq_update_video`, private + publishAt). Never make anything public immediately.
- Reply to viewers' comments as `channel/daily-check.md` part B describes (Precinct Archive only, vidIQ, at
  most 10 replies a day, log in `channel/comments-log.md`).

## 8c. Sundays: the weekly review (replaces the Sunday 15:00 task, owner 2026-12-10)
On Sundays, **after** today's uploads are scheduled (the 17:00 deadline comes first), follow
`channel/weekly-review.md` for Precinct Archive only (The Defector Files is stopped): analysis, repackaging
of underperforming videos (step 3b), runbook improvements, report in `reports/weekly/`, dashboard, and next
week's experiments in `channel/learnings.md`.

**Title, thumbnail and description (owner, 29 Dec 2026):** Claude makes a good first version; the owner often improves them himself with another tool. So: one careful round, no
endless rework, put the time in the film. Upload by 14:30 if possible so he has time before 18:00. Read the live title and thumbnail back before any later change; what the owner wrote stays.

**1440p copy (experiment, 29 Dec 2026):** before 15:00, `python3 tools/master_1440.py videos/<slug>/out/<slug>.mp4` (about 25 minutes, about 2 GB) and upload that file for YouTube; the 1080p file is
uploaded to vidIQ too, for Facebook. If the 1440p transfer fails or it is later: use the 1080p file everywhere.

## 9. Report
Update `channel/pipeline.md`: mark today's case **Produced** in the case log (with the YouTube
link), and set tomorrow's case as "Next up". Never produce a case that is already marked Produced.
Then end with a short report in Dutch:
- the YouTube link;
- the title and the case;
- the YouTube check in one line (what already exists on the case, and why ours is different);
- whether AI disclosure **Yes**, not made for kids and the captions were set at upload (write
  this in `channel/pipeline.md` too, so the daily check knows); the daily check schedules the
  video for 18:00;
- how many real archive images were used, and from which sources;
- the judge's scores for case, title, thumbnail, opening and script, and what was redone;
- the title form, the viewer's why and the search terms used;
- anything that went wrong or is uncertain;
- tomorrow's case.

## Experiments (set by the weekly review; next Sunday judges them)
- **EXPERIMENT 2026-11-29 P1 — evidence-object thumbnails.** On 3 of the 7 videos this week the
  right-hand photo is the key piece of evidence or object (the bath, the revolver, the thumbprint,
  the telegram), on the other 4 the person's archive portrait. Note `thumb type: object|face` in
  `metadata.md`. Measured on impressions click-through once Analytics has the rows (≥7 days).
- **EXPERIMENT 2026-11-29 P2 — outlier-sourced case.** At least one case this week comes straight
  from a competitor outlier in `channel/niche-leaderboard.md` (candidates: Ocey Snead, the East
  Orange bathtub death, 1909, Dark Histories 3.8×; Mary Pearcey, Hampstead 1890, 2.1×), if it
  passes the hard limits and the image check. Compare its first-7-day views with the week's
  other videos.
- **P3 (Short hook form) ended 2026-12-27:** every Short now opens on a spoken why-question (step 6b).
