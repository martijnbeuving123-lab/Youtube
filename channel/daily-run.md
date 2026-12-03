# Daily production run

A scheduled task starts a fresh session every morning (about 09:45 Amsterdam time). That session
follows this runbook. **Deadline: the video is uploaded to YouTube as private by 17:00 Amsterdam
time**, so the owner can review it and make it public at 19:00.

The owner decided on 2026-11-27:
- one new 20-minute video every day;
- no script approval in advance: the owner approves by watching the private upload in Studio;
- Claude uploads as private only. Never public, unlisted or scheduled.

Read `CLAUDE.md`, `.claude/youtube/ceo-brief.md` and `.claude/youtube/voice.md` first.
Work on branch `claude/inspiring-tesla-iif0hl`, and commit and push after every step so a crashed
session can resume.

## 0. Check (5 min)
- Are the vidIQ tools (`mcp__vidIQ__*`) available? Search for them with ToolSearch first. If they
  are missing, do steps 1-4 (research, script, images), push, and report that the scheduled task
  needs the vidIQ connector added in claude.ai.
- `TZ=Europe/Amsterdam date`. If the previous run left a half-finished video (see
  `channel/pipeline.md`), finish that one first instead of starting a new case.
- `vidiq_balance`. One video costs about 520 credits (voiceover ~500, music ~25); selection uses no credits.
  **If there are not enough credits, do NOT start the voiceover.** Do steps 1-3, plus image
  prefetch, then stop and report "credits op" with the balance and reset date. Never buy credits
  or use a paid service; that is the owner's call.

## 1. Pick the case with the most viral potential (30 min, no vidIQ)
**Owner's rule (27 Nov): use the repo's own skills (`.claude/skills/yt-*`) for research, not the
vidIQ research tools.** vidIQ is for uploading (and, until the owner decides otherwise, voiceover
and music). Never call `vidiq_outliers`, `vidiq_trending_videos`, `vidiq_keyword_research` or
other vidIQ research tools.

The owner wants every video to be the case with the **highest chance of going viral** that day.
Decide on data, not on a fixed order:

1. **Candidates (8-12).** Combine:
   - the unproduced cases in `channel/pipeline.md` and the latest shortlist;
   - **`/yt-viral`**: collect public video lists (at least 4 videos per channel; title, views,
     url, duration) from 5-8 competing historical true-crime channels, e.g. with
     `yt-dlp --flat-playlist -J <channel>/videos` or the public pages, then run
     `python3 .claude/skills/yt-viral/swipe.py collected.json --min 2.0`. Which cases and
     angles beat their own channel's median, and which title formula they use;
   - WebSearch for anniversaries this week, new documentaries, series or news that put an
     old case back in the spotlight, and for search interest in the case names.
2. **Score** each candidate 1-10 on the ten criteria in `.claude/youtube/ceo-brief.md`, with the
   evidence next to each score (swipe.py multiples, view counts of existing videos on the case,
   topicality). Weight demand, outlier evidence and topicality double. Write it to
   `channel/selection/<date>.md`.
3. **Pick the highest total** that also passes the hard limits: closed case, strong sources, no
   accusation of anyone not convicted, advertiser-safe enough to monetise, not already Produced.
   Fit with the channel (historical cases, any country) counts as a criterion, not a ban.
4. Add new candidates to the case log so they are not researched twice.

Packaging and scripts also use the repo skills: `/yt-script` (hookscore.py), `/yt-package`
(title.py), `/yt-seo`, `/yt-chapters`.

## 2. Research (60 min) → `videos/<slug>/research.md`
- Sources: Wikipedia via `https://en.wikipedia.org/w/index.php?title=<Title>&action=raw` (the API
  rate-limits), plus Old Bailey Proceedings, National Archives and other reliable sources
  reachable from here. Every fact sourced, contested points marked ⚠, as in `videos/crippen/research.md`.

## 3. Script (45 min) → `script.md` and `beats.json`
- About 3,000 words, 50-60 beats, each with `[ON SCREEN: ...]`. Structure and voice as in
  `voice.md`. Run the `yt-script` hook scorer on 5 hooks and keep the best.
- `beats.json`: `[{"id": "01", "screen": "...", "text": "narration"}]`, as in `videos/crippen/`.

## 4. Images (start early; runs in the background)
- **Search with the Wikimedia connector** (`mcp__wikimedia__wikimedia_search_images`; load it
  with ToolSearch "wikimedia"). Owner's rule (3 Dec 2026): every video's archive images are found
  this way. Use `include_thumbnails: false` (the thumbnail sheet trips Commons' rate limit here),
  `limit` 10-20, and try several short keyword queries per person, place and document (name,
  "<name> 1910", the street, the ship, the newspaper, the courtroom). Prefer
  `license: "no_restrictions"`; CC BY / BY-SA is fine with credit. Skip "Own work" drawings or
  reconstructions of real people and anything that looks AI-made. Aim for 15+ candidates.
  If the connector is missing, use the Commons API search
  (`https://commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&srsearch=...`)
  and say so in the report.
- Download the picks with `tools/commons_get.py` (it honours 429 Retry-After and writes
  `credits.json` / `credits.md`; Commons allows only about one file per 20 minutes from here).
  Start this the moment the case is chosen. **Every archive image in the video must be in
  `credits.json`**: the render refuses otherwise. Anything still missing at render time falls
  back to cards, maps and images that did arrive.
- **Prefetch:** at the end of the run, start downloads for tomorrow's case so they are there
  in the morning.
- Cards with `tools/cards.py` (title, text, quote, telegram); maps with `tools/maps.py`
  (needs `pip install basemap basemap-data-hires` in a venv).
- Never AI images of real victims or perpetrators. Check every image visually before using it.

## 5. Audio (20 min) → `audio.json`
- `vidiq_voiceover_generate`, voice Daniel `onwK4e9ZLuTAKqWW03F9`, using `scriptLines` (one line per
  beat) so the result has per-line start times. Split into two parts as for Crippen if needed.
- `vidiq_generate_music`: low, sombre instrumental bed. Poll with `vidiq_job_poll`.
- Download the files to `videos/<slug>/assets/audio/`.

## 6. Animated scenes, edit and render (55 min)
**Owner's rule (3 Dec 2026): every video uses HyperFrames animated scenes**, not only stills with
pans and zooms. `render.py` refuses a full render that does not meet the rules below
(`tools/check_visuals.py`).
- Write `scenes.json` (format and scene types: `python3 tools/scenes.py --list` and the top of
  `tools/scenes.py`). At least **12 scenes**, at least 3 types, always including:
  - a `chapter` scene for every act opening (no act titles as captions any more);
  - a `casefile` for each key person (victim, perpetrator, detective, scientist), on a real
    archive photo;
  - at least one `timeline` (the chase, the investigation, the trial);
  - `quote` for the strongest real quotes (telegrams, testimony, verdicts) and `date` for the
    turning points; `document` to push into a newspaper, letter or record scan.
  Use only real names, dates and quotes from `research.md`.
- `python3 tools/scenes.py videos/<slug>` renders them to `assets/motion/<name>.mp4`
  (8 s each, house style; about 50 s per scene, so start it while the voiceover is generating).
  Look at a frame of each before using it.
- `edit.json` (beats with visual, motion, caption, pause_before 1.4 at act changes, fallback;
  `music_db` -23; `chapters`), as in `videos/crippen/edit.json`. A scene is used as
  `"visual": "assets/motion/<name>.mp4"`; it plays, then holds its last frame for the rest of
  the beat. Never more than 4 static cards in a row.
- `python3 tools/check_visuals.py videos/<slug>`, fix what it reports, then
  `python3 tools/render.py videos/<slug>`, then `python3 tools/finalize_metadata.py videos/<slug>`.
- QA: duration, 1080p, loudness about -14 LUFS, look at sampled frames.
- HyperFrames here runs **only through `tools/scenes.py`** (template `tools/hyperframes/`, CLI
  pinned to 0.10.10, telemetry off, no HeyGen account, no cloud render). The `/hyperframes` skills
  in `.claude/skills/` are the reference for changing or adding scene types; in this unattended
  run skip their usage note, `events`, `feedback`, preview-and-wait and storyline-choice steps.

## 7. Package → `metadata.md` and `out/thumbnail.jpg`
- 3 titles and 3 thumbnail concepts (scored with `yt-package`'s `title.py`), the winner used.
- **Thumbnail: always the channel's house style**, the same as the Crippen video (owner's choice,
  reference `videos/crippen/out/thumbnail.jpg`). Make it with
  `python3 tools/thumbnail.py out/thumbnail.jpg <archive photo> "LINE1" "LINE2" --strip "QUOTE..."`:
  - near-black left half; on it two short lines in big cream serif capitals (2-4 words in total);
  - a red bar under the headline;
  - a typewriter-style cream strip with a short quote or fact from the case, ending in "...";
  - on the right, a real archive photo (sepia), fading into the black.
  Never an AI-generated face, painting or "likeness" of a real person, and no red AI-style lettering.
  The thumbnail words must not repeat the title.
- Description, chapters, sources, image credits, tags, pinned comment.

## 8. Upload as private (by 17:00)
- `vidiq_video_upload` with `localFile` (run the command it returns), then the thumbnail via
  `vidiq_upload_image` (a public raw GitHub URL of the pushed thumbnail works; mcp.vidiq.com is
  blocked here), then `vidiq_social_post_draft_create` with `privacyStatus: "private"`,
  `categoryId: 27`, then `vidiq_social_post_publish`, then `vidiq_social_post_status` until it is
  completed.
- Push `out/captions.srt` and the thumbnail to `deliveries/<slug>/` so the owner can add the captions.

## 9. Report
Update `channel/pipeline.md`: mark today's case **Produced** in the case log (with the YouTube
link), and set tomorrow's case as "Next up". Never produce a case that is already marked Produced.
Then end with a short report in Dutch:
- the YouTube link;
- the title and the case;
- the owner's tasks in Studio: AI disclosure **Yes**, not made for kids, upload the captions,
  make it public at 19:00;
- the credits left;
- how many HyperFrames scenes and Wikimedia images the video uses;
- anything that went wrong or is uncertain;
- tomorrow's case.
