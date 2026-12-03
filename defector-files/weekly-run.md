# Weekly production run — The Defector Files (owner's decision 2026-12-02)

> **SUPERSEDED on 2026-12-03 (owner's decision):** back to a daily run; Claude uploads and
> schedules every video via Composio (`daily-run.md` step 8). This file is kept for reference.

The owner does not want to upload every day. Hermoso's free posts are used up (0 of 10 since
2 Dec). So, **every Wednesday**, Claude produces the whole next week in one run and hands it
over in one package; the owner uploads it once, and the daily check schedules each video.
Precinct Archive is not affected (its own daily run stays as it is).

Week = Thursday to Wednesday. The run on Wednesday W makes 7 long videos and 7 Shorts:
- long video n (n = 1..7) publishes on W+n at **19:00** Amsterdam;
- its Short publishes the day after, W+n+1, at **12:00** Amsterdam.
First week: delivered Wed 2 Dec 2026, publishing Thu 3 – Wed 9 Dec.

## 0. Check
- `bash tools/setup.sh`, then `python3 -m pip install -q --ignore-installed pillow matplotlib basemap`.
- Read `defector-files/README.md`, `voice.md`, `learnings.md` (follow Process), `playbook.md`.

## 1. Learn first (the self-learning loop; never skip)
Do L1, L2 and L5 of the task prompt for the whole past week:
- Pull the numbers of every video and Short of the last 28 days (Hermoso
  `list_youtube_video_stats`, `youtube_video_insights`; free) into `performance-log.csv`.
- Judge every experiment with ≥48 h (preferably 7 d) of data; promote/demote Rules (≥3 videos).
- Add the Week score row and name **the single biggest lever** for next week.
- Write the **week plan** in `defector-files/selection/week-<date>.md`: 7 cases, and for each
  video exactly ONE experiment (or "control"). With 7 videos a week, run real comparisons:
  e.g. 3–4 videos with variant A and 3 with the current Rule as control, on one variable at a
  time (title formula, opening structure, Short hook style, thumbnail words, length, era or theme).
  Never experiment with the owner's standing decisions (house thumbnail style, voice, ethics,
  image rules, originality rules, cadence).

## 2. Pick 7 cases
As `daily-run.md` step 1, for 7 at once: at least 8 usable archive images each (LoC, Wellcome,
the Wikipedia image-list route; Commons is often 429), one or two recent cases (2015+), no case
already Produced, varied eras and countries, Audience requests first. Mix the week so that no two
adjacent days are the same era or agency.

## 3. Produce each video
For each case, `daily-run.md` steps 2–7 exactly (research, script with the originality rules,
images with the gate, audio, edit and render with the originality gate, Short with 5 scored
hooks, package). `videos/aldrich-ames/` is the worked example of every file of this channel.
Start image downloads for all 7 cases first (they are slow), and render one video while scripting
the next. Commit and push after each video.

## 4. Package for the owner (by Wednesday 18:00 if at all possible)
1. Per video, `defector-files/deliveries/<slug>/` as now: `upload.md` (title, description,
   tags, category Education, made for kids No, altered/synthetic content Yes, language English,
   **privacy Private, no schedule**), `thumbnail.jpg`, `captions.srt`, and the Short's title and
   description.
2. One overview `defector-files/deliveries/week-<date>/README.md`: a table, in publishing order,
   with date, long title, Short title, slug, and the files. Then the steps for YouTube Studio
   (upload every MP4 as **Private** with the metadata from its upload.md, thumbnail, captions;
   Shorts the same; **do not schedule**, the daily check does that). The owner may upload
   everything in one go, as long as each video is up before 17:30 on its publishing day.
3. SendUserFile (status `proactive`, display `attach`): the week README first, then per video
   the MP4, Short MP4, thumbnail, captions and upload.md (several calls if needed).
4. Pipeline: each video "in week package <date>: publish <day> 19:00 / Short <day> 12:00 —
   awaiting owner upload".
5. PushNotification: "📦 Weekpakket Defector Files klaar: 7 video's + 7 Shorts (<dates>). Upload
   alles als Privé; de dagelijkse check plant ze in."

## 5. Report (Dutch, short)
The week table (dates, titles, thumbnail words, Short hooks), the week score versus last week,
"📈 Geleerd:", "🧪 Experimenten deze week:", anything uncertain, and next week's lever.

## Other days
On Thursday to Tuesday there is no production for this channel. If a daily production task
still fires, it only does L1–L2 (numbers and learnings) and stops, without notifying the owner
unless something is wrong (e.g. a video planned for today is not uploaded by 17:30).
