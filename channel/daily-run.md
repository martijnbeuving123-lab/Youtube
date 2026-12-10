# Daily production run

A scheduled task starts a fresh session every morning (about 09:45 Amsterdam time). That session
follows this runbook. **Deadline: the video is uploaded to YouTube as private by 17:00 Amsterdam
time**, **scheduled at upload to go public at 19:00 today**; the three Shorts are scheduled at upload for
**09:00, 12:00 and 17:00 tomorrow**, on YouTube and on TikTok fortyn-clips (owner's decisions 2026-12-02 and
2026-12-10; steps 6b and 8). This one task also does the check and comment replies (8b) and, on Sundays,
the weekly review (8c); there are no separate daily-check or weekly-review tasks any more.

The owner decided on 2026-11-27:
- one new 20-minute video every day;
- no script approval in advance: the owner approves by watching the private upload in Studio;
- Claude uploads as private only. Never public or unlisted. (Since 2026-12-02 the upload itself
  carries the publish time: long video today 19:00, Short tomorrow 12:00; no other times.)

Read `CLAUDE.md`, `.claude/youtube/ceo-brief.md` and `.claude/youtube/voice.md` first.
Work on branch `claude/pensive-cerf-dz4nqf` (the branch the scheduled task names), and commit and push after every step so a crashed
session can resume.

## 0. Check (5 min)
- **vidIQ is used for the upload only** (owner's decision, 2026-11-27). Topic research, script,
  packaging and SEO use the repo skills (`yt-viral`, `yt-script`, `yt-package`, `yt-seo`); voice
  and music are made locally for free. Do not call other vidIQ tools.
- Set up the tools: `bash tools/setup.sh` (venv at `~/kvenv` with Kokoro, yt-dlp, soundfile).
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
   Fit with the channel (historical cases, any country) counts as a criterion, not a ban.
   **A case already on the channel in any form counts as Produced**, also an older public
   version or a short series: check the public video list (TubeAlfred `youtube_channel_videos`)
   as well as the case log. Two public videos of one case look repetitive to a Partner Program
   reviewer (weekly review 2026-11-29: Crippen exists twice, public zfbMUna7tSM and private
   LBPAjuWjXI8).
4. Add new candidates to the case log so they are not researched twice.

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

## 5. Audio (20 min) → `audio.json`
- Voice: `~/kvenv/bin/python tools/voiceover.py videos/<slug> --voice bm_george --speed 0.95`
  (Kokoro, free, runs here). It speaks every beat of `beats.json` and writes
  `assets/audio/vo.wav` and `audio.json` with per-beat start times.
- Music: `~/kvenv/bin/python tools/music.py videos/<slug> --minutes 22 --key D --seed <day>`
  (generated low, sombre pad; vary key and seed per video).
- Listen-check: spot-check a few beats for mispronounced names; fix with phonetic spelling in
  `beats.json` (never in `script.md`) and re-run with `--only <ids>` to test.

## 6. Edit and render (40 min)
- **Originality gate first:** check `channel/originality-rules.md` rules 1–6 and record the result
  in `metadata.md`. Fix before rendering; never skip it for the deadline.
- `edit.json` (beats with visual, motion, caption, pause_before 1.4 at act changes, fallback;
  `music_db` -23; `chapters`), as in `videos/crippen/edit.json`.
- `python3 tools/render.py videos/<slug>`, then `python3 tools/finalize_metadata.py videos/<slug>`.
- QA: duration, 1080p, loudness about -14 LUFS, look at sampled frames.


## 6b. Three Shorts for tomorrow 09:00, 12:00 and 17:00 — YouTube and TikTok (owner's decision 2026-12-10)
Every day **three** Shorts from today's long video, each its own self-contained 30-55 s moment, published
**tomorrow at 09:00, 12:00 and 17:00 Amsterdam**, on YouTube (Precinct Archive) **and** on TikTok (account
**fortyn-clips**). The long video always comes first: if it is not uploaded with less than 90 minutes to the
17:00 deadline, make one Short (12:00) and say so; the other two are made the next morning first.
1. **Pick** three different 30-55 s passages that stand on their own (`/yt-shorts`): e.g. the cold open,
   the key turn/evidence moment, and the verdict or the twist. No overlap between them.
2. **Hooks:** for each Short write 5 on-screen hooks (two lines cream + two lines red, different words from
   the narration), score them with `.claude/skills/yt-script/hookscore.py`, keep the best. Use the three
   Shorts as the day's Short experiment (P3): give them different hook forms (e.g. an identity/delayed-truth
   question, a statement, a number), log the form of each, and compare them at 48 h. Drop a Short whose best
   hook is not gripping (fewer than three is allowed; say so).
3. **Build** each with `python3 tools/short.py videos/<slug>/shorts/shortN.json out/shortN.mp4`
   (`mkdir -p out` first): real archive images only, shots that change every 5-10 s, house fonts and colours.
4. **Check** 6 sampled frames per Short (hook readable, captions inside the frame, no AI faces) and the length
   (under 60 s). Copy them to `deliveries/<slug>/shortN.mp4`.
5. **Upload** each once with `vidiq_video_upload` (localFile), then ONE draft per Short with two destinations:
   - YouTube: title = the hook as a sentence + " #Shorts" (under 100 characters); description = one line of
     context, "Watch the full case:" + the long video's link, image credits, "Narration is AI-generated.";
     category 27; `privacyStatus: "private"`; `publishAt` = tomorrow 09:00 / 12:00 / 17:00 Europe/Amsterdam
     (`date -u -d 'TZ="Europe/Amsterdam" 09:00 tomorrow' +%Y-%m-%dT%H:%M:%SZ`, same for 12:00 and 17:00).
   - TikTok (fortyn-clips, `platformAccountId` from `vidiq_social_account_list`): caption = the hook + one line
     of context + "Full documentary on YouTube: Precinct Archive" + 4-5 hashtags; the owner's standing
     settings (2026-12-10): `privacyLevel: PUBLIC_TO_EVERYONE`, `allowComment: true`,
     `musicUsageConfirmed: true` (the music is our own), `isAiGenerated: true`; the same `publishAt`.
   Then `vidiq_social_post_publish`. **Before publishing, `draft_get` and check `scheduledFor` on every
   destination** (a refusal or a text update can clear it, P21/P38). Never let a Short go out on upload day
   unscheduled: if the publish with a time is refused, keep the files in `deliveries/<slug>/` and mark them
   "Shorts ready, not uploaded" in the pipeline.
6. **Read back:** `vidiq_social_post_status` per post (TikTok "completed" means delivered; note the post URL),
   and one `vidiq_user_videos` call (videoType short) for the three YouTube ids: `privacyStatus` private and
   `scheduledPublishAt` tomorrow 08:00Z / 11:00Z / 16:00Z (winter; 07:00Z / 10:00Z / 15:00Z in summer).
   Record each in the pipeline's Shorts table: slot, hook, hook form, YouTube id, TikTok status.

## 7. Package → `metadata.md` and `out/thumbnail.jpg`
- 3 titles and 3 thumbnail concepts (scored with `yt-package`'s `title.py`), the winner used.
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
- **Thumbnail: the "poster" style** (owner's decision 2026-12-02, replaces the "case file" style for
  Precinct Archive; layout reference `channel/style/thumbnail-reference-poster.png`, examples
  `deliveries/*/thumbnail.jpg`). Make it with
  `python3 tools/thumbnail_poster.py <out.jpg> "LINE ONE." "LINE TWO." --bg <scene> [--portrait <photo>[:x,y,w,h]] (1-3x) [--object <evidence>[:x,y,w,h]]`:
  - a full-bleed real archive scene (place, court, street, object), dark and cold, heavy vignette;
  - 1-3 real archive portraits across the top (suspect, victim, investigator), feathered into the dark;
  - optional real evidence object low in the middle (the bath, the revolver, the poison);
  - headline: line one large cream capitals, line two black italic capitals on a red brush band.
  **The words say what the video is about and make it tense**, 2-6 words, two short sentences with a
  contrast, e.g. "THREE BRIDES. / ONE KILLER.", "TWO MURDERS. / ONE THUMBPRINT.". They may overlap
  with the title's subject but should not copy the title.
  Only real archive images: the owner's reference uses AI-looking faces and an AI scene; **we copy its
  layout, never that** — never an AI-generated face, "likeness" or scene of a real case (channel ethics
  and originality rules). No hate symbols anywhere. Look at the result before uploading.
  P1 thumbnail experiment (object vs face) continues inside this style.
- Description, chapters, sources, image credits, tags, pinned comment.

## 8. Upload and schedule for 19:00 (by 17:00)
Owner's decision 2026-12-02: Claude **schedules the long video for 19:00 today and the Short for
12:00 tomorrow at upload time**; the owner does nothing. This replaces "upload as private without a
publish time" (also where an older task prompt still says the daily check does the scheduling).
Scheduling at upload is free (0 credits); scheduling afterwards with `vidiq_update_video` costs 5
credits. Owner's decision 2026-12-02: the vidIQ balance is never a reason to skip scheduling; if the
upload went out without a time, schedule it straight away with `vidiq_update_video` (privacy
`private` + `publishAt`), whatever the balance, and read it back.
- `vidiq_video_upload` with `localFile` (run the command it returns), then the thumbnail via
  `vidiq_upload_image` (a public raw GitHub URL of the pushed thumbnail works; mcp.vidiq.com is
  blocked here), then `vidiq_social_post_draft_create` with `privacyStatus: "private"`,
  `categoryId: 27` and `publishAt` = **today 19:00 Europe/Amsterdam**
  (`date -u -d 'TZ="Europe/Amsterdam" 19:00 today' +%Y-%m-%dT%H:%M:%SZ`; 18:00Z in winter, 17:00Z in
  summer). If 19:00 is less than 30 minutes away (late run), use the upload time + 30 minutes,
  rounded up to the quarter hour, and say so in the report. Then `vidiq_social_post_publish`, then
  `vidiq_social_post_status` until it shows the video id and `scheduledFor`.
- Standard from 3 Dec 2026, every day: never leave a finished upload unscheduled.
- Only schedule if the originality gate passed and the render QA passed (1080p, ~20 min, loudness,
  sampled frames, thumbnail looked at). If something is wrong that you cannot fix, upload as private
  **without** a publish time and put it at the top of the report.
- Never public or unlisted immediately; never any other time.
- Record in `channel/pipeline.md`: "Scheduled <date> 19:00 (set at upload)".
- Push `out/captions.srt` and the thumbnail to `deliveries/<slug>/` so the owner can add the captions.

**Retry rule (owner's decision 2026-12-10):** if an upload or publish does not go through (a vidIQ error, a failed destination, an interrupted transfer, or a refused `vidiq_social_post_publish`), try again: first `vidiq_social_post_draft_get`, re-set `privacyStatus` private and the `publishAt` if `scheduledFor` was cleared, then publish again with the new revision. Up to 3 attempts, about 5 minutes apart (a transfer: rerun the same upload command, it resumes). Log every attempt in the pipeline. Only after the third failure: notify the owner (PushNotification) with the draft ids, keep the files in `deliveries/<slug>/`, and carry on with the rest of the run.

## 8b. Check and comment replies (replaces the evening daily check, owner 2026-12-10)
- Read back today's long video and the three Shorts (step 6b.6 and step 8); fix anything unscheduled straight
  away (`vidiq_update_video`, private + publishAt). Never make anything public immediately.
- Reply to viewers' comments as `channel/daily-check.md` part B describes (Precinct Archive only, vidIQ, at
  most 10 replies a day, log in `channel/comments-log.md`).

## 8c. Sundays: the weekly review (replaces the Sunday 15:00 task, owner 2026-12-10)
On Sundays, **after** today's uploads are scheduled (the 17:00 deadline comes first), follow
`channel/weekly-review.md` for Precinct Archive only (The Defector Files is stopped): analysis, repackaging
of underperforming videos (step 3b), runbook improvements, report in `reports/weekly/`, dashboard, and next
week's experiments in `channel/learnings.md`.

## 9. Report
Update `channel/pipeline.md`: mark today's case **Produced** in the case log (with the YouTube
link), and set tomorrow's case as "Next up". Never produce a case that is already marked Produced.
Then end with a short report in Dutch:
- the YouTube link;
- the title and the case;
- whether AI disclosure **Yes**, not made for kids and the captions were set at upload (write
  this in `channel/pipeline.md` too, so the daily check knows); the daily check schedules the
  video for 19:00;
- how many real archive images were used, and from which sources;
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
- **EXPERIMENT 2026-11-29 P3 — Short hook form.** Alternate Short hooks: odd days a question
  ("Why did…?"), even days a flat statement of the twist. Log the form in the pipeline's Shorts
  table; compare engaged views per Short after 7 days.
