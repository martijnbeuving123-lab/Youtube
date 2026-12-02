# Learnings — The Defector Files

Self-learning log (owner's decision 2026-11-30). Every run reads this first (L1) and updates it
(L2/L4). Numbers come only from YouTube via Hermoso (`defector-files/performance-log.csv`);
nothing is estimated. **Sample sizes are tiny: treat everything below as provisional.**

## Rules (proven: ≥3 videos agree)
- *(none yet — no video has enough data; first judgements possible around 4–6 Dec)*
- House rules that are owner decisions, not learnings (never experimented with): house thumbnail
  style, voice, ethics and image rules, originality rules, daily cadence, deadlines.

## Hypotheses (1–2 videos, still to test)
- H1 (2026-12-01): **Shorts pick up views faster than long videos on this channel.** Evidence:
  public counts on 1 Dec, all 3 long videos (fVR22wZ2I4s, 4LnDmApRmXQ, RDvjdzvJNSQ) at 0–1 views at
  13–61 h; Shorts 1–4 views at 20–68 h (Hanssen Short 5UZZeXAHHeU: 4 views, 1 like at 20 h).
  Same pattern on Precinct Archive in the weekly report of 29 Nov (Shorts 34–39 views in 1–2
  days, long 0–3). Far too small to act on beyond: keep the Short strong every day.
- H2 (2026-12-01): **A contradiction hook ("ordered to find the mole; he was the mole") is the
  strongest Short hook so far** (5UZZeXAHHeU, 4 views vs 1 for the two others at a later age).
  One data point; test again with Fuchs ("no evidence it could use").
  Update 2026-12-02: Fuchs Short z56lNv1VeCs (contradiction "MI5 knew… couldn't prove it") 4 views
  at 20 h, the same as Hanssen's Short at 20 h (4; now 6 at 44 h); the two non-contradiction
  Shorts are at 1 view at 64 h and 92 h (HlfwwNPFhy4, 2uL5uAAYJ5M). 2 videos agree → still a
  hypothesis (needs 3). Today's Short tests a question hook against it.
- H3 (2026-12-02): **Long videos get no first-days traffic whatever the title formula.** All 5
  long videos 0–1 views at 13–116 h (person-centred RDvjdzvJNSQ 0 at 37 h, Tbnw2iphMoA 0 at 13 h;
  number + twist 4LnDmApRmXQ 0 at 61 h, fVR22wZ2I4s 1 at 85 h, yXKav7hNTro 1 at 116 h). YouTube
  Analytics (youtube_video_insights) still returns all zeros for RDvjdzvJNSQ (reporting lag), so
  impressions/CTR are not available yet. Packaging cannot be judged before the channel gets
  impressions.

## Disproven
- *(none yet)*

## Experiments
### Planned
- D2 — "The Man Who…"/person-centred titles on 2 of 7 videos (weekly review 2026-11-29). #1 Hanssen
  (30 Nov). #2 Fuchs (1 Dec). Judge vs the number + twist titles (Pastorius, Duquesne, Abel) on
  views and impressions click-through at 48 h and 7 d, once YouTube returns them.
- D3 — Anthony Blunt when 8+ usable images are found (still failing 1 Dec).
- D4 — one recent case (2015+) this week; Toebbe blocked on images (retry Thu 3 Dec).
- Short hook style — question hook vs contradiction hook: started 2 Dec (Ames Short).
- Long-video opening — cost-first: started 2 Dec (Ames).

### Log
| Date | Video | Variable changed | Hypothesis | Judged by | Result |
|---|---|---|---|---|---|
| 2026-11-30 | RDvjdzvJNSQ Hanssen | Title "The Man Who…" (D2 #1) | Person-centred titles beat number + twist on CTR | CTR + views at 48 h / 7 d vs Pastorius, Duquesne, Abel | 2 Dec (37 h): 0 views vs 0–1 for the number + twist videos at similar ages; no CTR yet (Analytics returns zeros). **Inconclusive** — no impressions to compare; re-judge at 7 d (7 Dec) |
| 2026-12-01 | Tbnw2iphMoA Fuchs | Title person-centred "The Physicist Who Gave Stalin the Bomb Design in 1945" (D2 #2) | as above | CTR + views at 48 h (3 Dec) / 7 d (8 Dec) vs number + twist titles | pending |
| 2026-12-01 | z56lNv1VeCs Fuchs Short | (no separate experiment) contradiction hook per H2 | contradiction hooks pull more Short views | views at 48 h vs Hanssen Short (4 at 20 h) | 4 views at 20 h (= Hanssen at 20 h); judge 3 Dec (48 h) |
| 2026-12-02 | Ames long | First-30-s structure: **cost first** (dead + dollars in sentences 1–2) | cost-first openings hold more viewers through 0:30 | avg % viewed + views at 48 h / 7 d vs the other long videos | pending (upload 2 Dec) |
| 2026-12-02 | Ames Short | Short hook style: **question** (vs contradiction, H2) | a question hook pulls as many Short views as a contradiction hook | views at 48 h vs Hanssen (6 at 44 h) / Fuchs Shorts | pending |

## Process (what went wrong or cost time, and the fix — follow at the start of every run)
- P1 (30 Nov, 1 Dec): system Pillow broken. Fix: `python3 -m pip install --ignore-installed pillow
  matplotlib` (NOT plain `pip`, which installs for another Python). Do it before any image tool.
- P2 (1 Dec): Hermoso YouTube quota exhausted until midnight Pacific (≈09:00 Amsterdam). Fix: if a
  YouTube tool says "daily limit", do production first and pull the numbers after 09:00.
- P3 (1 Dec): LoC search returns nothing for Cold War names and times out. Fix: for 1940s–1990s
  cases go straight to Wikipedia's image list (`prop=images` on the case pages via
  en.wikipedia.org API, then `prop=imageinfo&iiprop=extmetadata` for licences, via **curl**, not
  urllib, which got 429) and download `upload.wikimedia.org/.../thumb/.../1280px-<file>` with
  pauses; retry 429s in a background loop.
- P4 (1 Dec): killing a background download script before it saved credits.json left images
  without credits. Fix: save credits after every file (the retry script does), never kill mid-run.
- P5 (1 Dec): the Hanssen Short (5UZZeXAHHeU) went public 30 Nov 11:00 UTC, the same day as its long
  video, not "1 Dec 12:00" as the pipeline said. Check with the daily check what schedule it set.

- P6 (1 Dec): the script used British spellings (centre, honours, judgement, speciality,
  travelling); this channel is American. Caught in the captions just before upload. Fix: after
  writing the script run `grep -iE "centre|honour|judgement|speciality|travell|colour|defence|organis|recognis"`
  on make_script.py.
- P7 (1 Dec): a description with "<name>" was nearly uploaded; YouTube rejects < and > in
  descriptions. Fix: `grep -c "[<>]" description.txt` must be 0 before post_to_youtube.
- P8 (1 Dec): pasting a 22 KB SRT inline is slow; upload it with `upload_file getUploadUrl` + curl and
  pass `url` to manage_youtube_caption (worked first time).
- Time today: 08:23 start → long video private ~09:09 (render ~20 min, staging ~3 min). Comfortable.

## Audience
- 0 comments on every video so far (1 Dec). No requests yet.

## Proposals for the runbook (the weekly review decides)
- Step 4 of daily-run.md: add the Wikipedia-image-list route (P3) as the first route for Cold War
  cases, before LoC.
- Step 0: add the Pillow fix (P1) to `tools/setup.sh`.

## Week scores
| Week | Videos | Median views 7 d | Median CTR | Median % viewed | Subs gained | Best / worst and why |
|---|---|---|---|---|---|---|
| (first row on Mon 7 Dec) | | | | | | |
