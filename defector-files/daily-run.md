# Daily production run — The Defector Files

> **DAILY MODE AGAIN since 2026-12-03 (owner's decision): Claude uploads and schedules every
> video itself via Composio; the owner does nothing.** Weekly mode (2026-12-02) is over; the
> videos already made for that week (`defector-files/selection/week-2026-12-02.md`) are the
> buffer: every day, first upload the next ready video from the buffer for today's slot (step 8),
> and produce a new one only when the buffer has none for today. Spare time after the upload goes
> into producing ahead (so there are always 1-2 ready videos).

A scheduled task starts a fresh session every morning. **Deadline: by 15:00 Amsterdam time the
video is on YouTube, scheduled for 19:00 today** (and its Short for 12:00 tomorrow), uploaded by
Claude via Composio (owner's decision 2026-12-03). The daily check (`channel/daily-check.md`) only verifies.

Read `defector-files/README.md` and `defector-files/voice.md` first. Work on branch
`claude/pensive-cerf-dz4nqf`. Commit and push after every step (`git pull --rebase` before every
push: the Precinct Archive run pushes to the same branch, in other folders). Never touch files
outside `defector-files/` except shared tools when a tool bug blocks you.

**Upload and schedule via Composio (step 8). Never vidIQ for this channel. Never publish
immediately or unlisted, and change nothing else on the live channel.**

## 0. Check (5 min)
- `bash tools/setup.sh` (Kokoro, yt-dlp, soundfile).
- `TZ=Europe/Amsterdam date`. If the previous run left a half-finished video (see
  `defector-files/pipeline.md`), finish that one first.
- Composio check (ToolSearch "composio" / "youtube"): the Composio YouTube tools must be there
  and connected to `@TheDefectorFiles` (channel `UCgxd9z2Sxn6dPkxhZdQvpJg`). If not, still make
  the video, use the fallback in step 8, and say so at the top of the report.
- Thumbnail style: look at the thumbnails of the channel's latest 3-5 videos (Hermoso
  `list_youtube_videos` gives the URLs, free; or the Composio list tool) and note the style;
  step 7 must match it exactly.

## 1. Pick the case with the most viral potential (30 min)
Read `defector-files/playbook.md` (what works, with evidence) and
`defector-files/niche-leaderboard.md` (this week's outliers in the niche) first.
1. Candidates (8–12), always including at least two **recent** cases (2015 onwards, see
   README.md; aim for about 1–2 recent videos a week, check the case log for this week's mix):
   unproduced cases in the case log, plus
   `~/kvenv/bin/python tools/collect_channels.py defector-files/competitors.txt > /tmp/collected.json`
   and `python3 .claude/skills/yt-viral/swipe.py /tmp/collected.json --min 2.0` (what beats its
   channel's median, and which formula), plus WebSearch for anniversaries, new books,
   documentaries, declassifications or news that put an old case in the spotlight.
2. **Check images before choosing:** `python3 tools/loc_get.py --search "<case terms>"`, and for
   older or European cases also `python3 tools/wellcome_get.py --books "<terms>"` and
   `--search "<terms>"`. A case needs at least 8 usable full-size images (people, places,
   documents) or it waits.
3. Score 1–10 on: interest, search demand, originality, source quality, story quality, visual
   potential, competition, topicality, advertiser suitability, distinctiveness. Demand, outlier
   evidence and topicality count double. Write `defector-files/selection/<date>.md`.
4. Pick the highest total that passes the hard limits in README.md and is not Produced.
   Add new candidates to the case log.

## 2. Research (60 min) → `defector-files/videos/<slug>/research.md`
- Wikipedia raw (`https://en.wikipedia.org/w/index.php?title=<Title>&action=raw`) as the map,
  then the primary and official sources it cites (FBI, CIA, NSA histories, court records,
  official inquiries). Every fact sourced; contested points marked ⚠.

## 3. Script (45 min) → `script.md` and `beats.json`
- **Originality:** follow `channel/originality-rules.md` (own angle, analysis passages, an opening
  unlike the last 10 videos, no boilerplate). Owner's decision 2026-11-27.
- ~3,000 words, 50–60 beats, each with `[ON SCREEN: ...]`, structure and voice per `voice.md`.
  Score 5 hooks with the `yt-script` scorer and keep the best.
- `beats.json`: `[{"id": "01", "screen": "...", "text": "narration"}]`. Write numbers and dates
  as words where Kokoro might misread them ("June nineteenth, 1953").

## 4. Images (start right after the pick)
- `python3 tools/loc_get.py defector-files/videos/<slug> name=<item id> ...` (writes credits).
- LoC sometimes answers 429: wait a few minutes and try again later in the run, do not give up.
- **Wellcome Collection** as the second source (public domain / CC0 / CC BY only, credits
  written): `python3 tools/wellcome_get.py --search "<words>"` for single images, and
  `--books "<words>" --before 1960` for digitised books and pamphlets (wartime propaganda,
  espionage and codes, police and forensic manuals). Make a contact sheet with
  `--sheet <work id> /tmp/sheet.jpg 1-120`, look at it, then fetch
  `defector-files/videos/<slug> <name>=<work id>:<page>[:x,y,w,h]` (percent crop to the plate).
- Commons via `tools/commons_get.py` only as a background job for one or two images found
  nowhere else; it is blocked (429) for this cloud nearly all the time. Never wait on it.
- **Gate before rendering:** `python3 tools/image_check.py defector-files/videos/<slug> --min 12`.
  If it fails, search more first. Only if three more searches give nothing, render anyway
  and put the shortfall at the top of the report.
- Cards with `tools/cards.py` (title, text, quote, telegram with your own sub line), maps with
  `tools/maps.py`. Look at every image before using it.

## 5. Audio (15 min)
- `~/kvenv/bin/python tools/voiceover.py defector-files/videos/<slug> --voice am_michael --speed 0.95`
- `~/kvenv/bin/python tools/music.py defector-files/videos/<slug> --minutes 22 --key <A-G> --seed <day>`

## 6. Edit and render (30 min)
- **Originality gate first:** check `channel/originality-rules.md` rules 1–6 and record the result
  in `metadata.md`. Fix before rendering; never skip it for the deadline.
- `edit.json` as in `videos/crippen/edit.json` (visual, motion, caption, pause_before, fallback,
  `music_db` -23, `chapters`).
- `python3 tools/render.py defector-files/videos/<slug>`, then
  `python3 tools/finalize_metadata.py defector-files/videos/<slug>` if it fits.
- QA: duration, 1080p, about -14 LUFS, sampled frames.


## 6b. Short for tomorrow 12:00 (owner's decision 2026-11-27: a video AND a Short every day)
On: make the Short every day; Claude uploads and schedules it via Composio (step 8).
Every day one YouTube Short from today's long video, published the next day at **12:00
Amsterdam** (scheduled at upload, step 8). Skip it if the long video is not uploaded yet with
less than 90 minutes to the deadline; the long video always comes first.
1. **Pick** 30-55 s that stand on their own (`/yt-shorts`): a complete opening thought, a turn,
   an ending line that sets up the full video (e.g. "Under the cellar floor...").
2. **Hook:** write 5 on-screen hooks (two lines cream + two lines red, different words from the
   narration), score them with `.claude/skills/yt-script/hookscore.py`, keep the best. If none is
   genuinely gripping in the first second, make no Short today (no Short beats a weak one).
3. **Build** with `python3 tools/short.py videos/<slug>/shorts/short1.json out/short1.mp4`
   (spec format in the tool; example `videos/crippen/shorts/short1.json`): real archive images
   only, full-frame shots that change every 5-10 s, the house fonts and colours.
4. **Check** 6 sampled frames (hook readable, captions inside the frame, no AI faces) and the
   length (under 60 s).
5. **Upload and schedule** in step 8 (private with `publishAt` tomorrow 12:00 Amsterdam), with:
   title = the hook as a sentence + " #Shorts" (under 100 characters); description = one line of
   context, "Watch the full case:" + the long video's link, image credits, "Narration is
   AI-generated."; category Education; made for kids No; AI disclosure Yes where the tool allows
   it. Record the Short's video id in the pipeline as "Short (scheduled <day> 12:00)".

## 7. Package → `metadata.md` and thumbnail
- 3 titles and 3 thumbnail concepts (`yt-package` title.py), winner used. **Thumbnail: exactly the style of the channel's current thumbnails** (owner,
  2026-12-03): compare with the latest 3-5 thumbnails on the channel (step 0) and only that style;
  today that is the "case file" style, `channel/daily-run.md` step 7 (`tools/thumbnail.py ... --label "CASE FILE · PLACE, YEAR"`).
  Put the new thumbnail next to two current ones and look before uploading.
  WWII cases: show a U-boat, a map, a document or a mugshot, never a swastika flag or emblem in
  any layer (the reference image's flag is the one thing not to copy; weekly review 2026-11-29).
- `yt-seo`: description (with sources and image credits, and "Narration is AI-generated."),
  chapters, tags, pinned comment.

## 8. Upload and schedule via Composio (by 15:00; owner's decision 2026-12-03)
The owner does nothing by hand. For the long video and then the Short:
1. Write `defector-files/deliveries/<slug>/upload.md` (title, description with chapters, tags,
   pinned comment, category Education, AI disclosure Yes, made for kids No, language English,
   publish times) and copy `thumbnail.jpg` and `captions.srt` there. Push (record and backup).
2. Find the Composio YouTube tools (ToolSearch "composio youtube"; e.g. upload video, update
   video, set thumbnail, upload captions). Read each tool's schema before the first call.
3. Upload the long video with: title, description, tags, `categoryId` "27", made for kids No,
   altered/synthetic content Yes where the tool allows it, **privacy `private` with `publishAt`
   = today 19:00 Europe/Amsterdam** (in UTC: 18:00Z in winter, 17:00Z in summer), no subscriber
   notification is needed (YouTube notifies at publish). If the tool needs a public URL instead of
   a local file, stage it with `python3 tools/hermoso_stage.py push <mp4>` and run
   `python3 tools/hermoso_stage.py clear` right after the fetch.
4. Set the thumbnail (`thumbnail.jpg`) and upload the captions (`captions.srt`, English).
5. If the upload tool cannot set `publishAt`, upload as private and set the time at once with the
   Composio update tool (or Hermoso `update_youtube_video` with `publishAt`, free, no post used).
6. The Short the same way: title = the hook as a sentence + " #Shorts", its description with the
   long video's real link, **private with `publishAt` = tomorrow 12:00 Europe/Amsterdam**.
7. Read both back: private, with the right publish time, thumbnail set, captions present. If
   anything is wrong and cannot be fixed, put it at the top of the report.
8. Record the video ids and times in `upload.md` and `pipeline.md` ("scheduled <day> 19:00" /
   "Short scheduled <day> 12:00"), push.

Fallback only if Composio is missing or fails in a way you cannot fix: try Hermoso
(`post_to_youtube` private + `publishAt`) if it has posts left; otherwise send the files with
SendUserFile (status `proactive`, display `attach`) and start the report with "📤 Handmatig
uploaden" (upload as private, the daily check schedules it).

## 9. Report (Dutch, short)
Update `defector-files/pipeline.md` (case → Produced, tomorrow's case → Next up). Then report:
the YouTube links and their publish times (19:00 today / Short 12:00 tomorrow), the title and case, how many real archive images were
used and from which sources (`tools/image_check.py`), anything uncertain,
tomorrow's case.

## Experiments (set by the weekly review; next Sunday judges them)
- **EXPERIMENT 2026-11-29 D2 — "The Man Who…" titles.** On 2 of the 7 videos this week the title
  is person-centred ("The Man Who…", "The Spy Who…"), the niche's strongest outlier formula
  (Dark Docs 2.2–5.4× this week); the other 5 keep number + twist. Note the formula in
  `metadata.md`; compare views and impressions click-through as returned by YouTube.
- **EXPERIMENT 2026-11-29 D3 — Anthony Blunt.** Score Anthony Blunt (Cambridge Five; Cold War
  Conversations' Blunt video ran 4.5× its median this week) in Monday's selection with that
  evidence; produce it this week if it wins and 8+ usable images are found.
- **EXPERIMENT 2026-11-29 D4 — one recent case.** One case from 2015 onwards this week (Toebbe
  is first in line), as the owner asked; same measurement as D2.
