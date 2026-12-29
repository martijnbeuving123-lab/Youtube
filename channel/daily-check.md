# Daily check — both channels (every day ~17:40 Amsterdam)

> Since 2026-12-10 only part B (comments) is used, inside the daily run. Times updated 2026-12-29: long video 18:00, one Short 12:00 the next day.

A scheduled task starts a fresh session every day at about 17:40 Amsterdam time, after both
upload deadlines (The Defector Files 15:00, Precinct Archive 17:00). Two jobs: **(A) check that
today's video on each channel is fully ready and, if so, schedule it to go public at 18:00**, and
**(B) reply to viewers' comments**. Owner's decisions, 2026-11-27: the owner no longer publishes
by hand; Claude schedules every ready video for 18:00.

A second, short run at about 18:30 (catch-up) does only part A, for a video that was not there
or not ready at 17:40.

Work on branch `claude/pensive-cerf-dz4nqf`; `git pull --rebase` before every push. Read
`CLAUDE.md`, `defector-files/README.md`, `.claude/youtube/voice.md` and `defector-files/voice.md`
first. Talk to the owner in Dutch.

Connections: **Precinct Archive** (`UCdRfVXC9tY_Poq1cNZ-JXGA`) via vidIQ, or via Hermoso if that
channel is connected there (`list_connector_accounts`; Hermoso is free, prefer it).
**The Defector Files** (`UCgxd9z2Sxn6dPkxhZdQvpJg`) via Hermoso. Public reads via TubeAlfred.

## Hard limits
- The only publishing action allowed: on **today's** upload of each channel, keep privacy
  `private` and set `publishAt` to **today 18:00 Europe/Amsterdam** (work out the UTC time with
  `date -u -d 'TZ="Europe/Amsterdam" 18:00 today' +%Y-%m-%dT%H:%M:%SZ`, which gives 17:00Z in winter
  and 16:00Z in summer; it moves with summer time).
  The second allowed action: **yesterday's or today's private Short** of each channel (recorded
  in the pipeline) gets `publishAt` **tomorrow 12:00 Europe/Amsterdam** (`date -u -d 'TZ="Europe/Amsterdam" 12:00 tomorrow' +%Y-%m-%dT%H:%M:%SZ`),
  if it passes the Short checks in part A2.
  Never make a video public immediately, never unlisted, never schedule any other video or time,
  never delete anything. If it is already past 17:55 Amsterdam time, do not schedule; report it.
- vidIQ: at most 30 credits per day, and never below a balance of 550. Never buy anything.
  **Exception (owner's decision 2026-12-02): scheduling and reading back today's video and Short is
  always allowed, whatever the balance** ("het saldo is geen probleem, gewoon doen").
- Only reply to comments; never delete, hide, hold, like-bomb or report them, never post to the
  community tab.

## A0. Already scheduled at upload (owner's decision 2026-12-02)
Since 2 Dec the daily run sets `publishAt` itself at upload (long video today 18:00, Short tomorrow
12:00; `channel/daily-run.md` steps 6b and 8). If the pipeline says "Scheduled … (set at upload)",
only verify (read-only, if the credit floor allows) and report it; do not schedule again. Use part A
only for a video that was uploaded without a publish time.

## A. Readiness check for today's private upload
For each channel, find today's upload (the newest private video; `channel/pipeline.md` /
`defector-files/pipeline.md` and `deliveries/<slug>/` / `defector-files/deliveries/<slug>/` say
which one and hold the prepared files). Check:

| Check | Pass |
|---|---|
| Video uploaded today | yes, and still **private** |
| Processing | finished, plays, no copyright/claim warning if the connector shows it |
| Length | about 15–25 minutes |
| Title | matches `metadata.md`, ≤100 characters, correct spelling (British / American) |
| Description | present, with chapters (first at 0:00) and the sources/credits line |
| Tags | present |
| Thumbnail | custom thumbnail set, in the house style |
| Captions | English captions uploaded |
| Audience | made for kids: **No** |
| AI disclosure | altered or synthetic content: **Yes** |
| Category | Education (27) |

**Fix what you can** with the prepared files from the repo, never anything else: title,
description and tags from `metadata.md`; the thumbnail from `deliveries/<slug>/`; captions from
`deliveries/<slug>/captions.srt` (Hermoso `manage_youtube_caption` for The Defector Files);
made-for-kids No and AI disclosure Yes (Hermoso `update_youtube_video` for The Defector Files).
For Precinct Archive, vidIQ can set title/description/tags and the thumbnail; what it cannot set
(captions, AI disclosure, made-for-kids) goes on the owner's to-do list unless Hermoso reaches
that channel. Read every change back.

**Schedule for 18:00 — only if all of these pass** (after your fixes): uploaded today, private,
processing finished, title, description, custom thumbnail, made for kids **No** and AI disclosure
**Yes**. Missing captions or tags alone do not block it (fix them if you can, report them). If
the connector cannot read or set made-for-kids / AI disclosure (vidIQ for Precinct Archive),
accept them only if the day's run recorded in the pipeline that they were set at upload;
otherwise do not schedule. Precinct Archive: `vidiq_update_video` with `privacyStatus: "private"`
and `publishAt`. The Defector Files: Hermoso `update_youtube_video` with `publishAt` (no `privacy`
change). Read it back: the video must show as private with that publish time. Never schedule a
video that fails a check; leave it private and say why at the top of the report.

**The Defector Files, since 2026-12-03:** the daily run uploads and schedules every video
itself via Composio (long 18:00, Short 12:00 next day). Only verify: the video for today is
private with publishAt today 18:00 (Short: tomorrow 12:00), thumbnail and captions present. A
Defector video that is private WITHOUT a time but passes every check: schedule it as below.
The two paragraphs that follow only apply to old manual uploads.

**The Defector Files, manual upload:** if the pipeline says "awaiting manual upload", look for
a private video with that title uploaded today (Hermoso `list_youtube_videos`). Found: check it
and schedule it for 18:00 like any other (Hermoso `update_youtube_video` with `publishAt`; this
uses no Hermoso posts), and fix missing captions/thumbnail from the delivery files. Not found:
report "❌ nog niet geüpload door jou" with a reminder; the catch-up run at 18:30 checks again.
The same goes for a manually uploaded Short ("awaiting manual upload (short)"): find it as a
private video and schedule it for tomorrow 12:00.

**The Defector Files, weekly package (since 2026-12-02):** the owner uploads a whole week at
once (`defector-files/deliveries/week-<date>/README.md` lists each video with its publishing day).
Every day, find the long video planned for **today** and the Short planned for **tomorrow 12:00**
among the private videos (Hermoso `list_youtube_videos`, match the title; it may have been
uploaded on an earlier day — "uploaded today" does not apply to these). Check and fix them as
above and schedule them (today 18:00 / tomorrow 12:00). You may also schedule later videos of the
same package at their planned times once they pass every check. Not found by 17:40: report
"❌ <titel> nog niet geüpload" at the top.

**No video uploaded?** Say so plainly at the top of the report ("NIET KLAAR"), with what the
day's production run reported (its session / `pipeline.md`), and whether the finished MP4 exists
so the owner can upload it by hand.

## A2. Today's Short (for tomorrow 12:00)
For each channel, find today's private Short (pipeline: "Short (private, for tomorrow 12:00)").
Check: vertical, under 60 seconds, processing finished, title with the case, description with
the link to the full video, made for kids No. If all pass, set `publishAt` to tomorrow 12:00
Amsterdam (privacy stays private) and read it back; update the pipeline line to "Short
(scheduled <date> 12:00)". If the pipeline says "Short ready, not uploaded" (owner's decision 2026-12-03), upload `deliveries/<slug>/short1.mp4` via vidIQ as in `channel/daily-run.md` step 6b with `privacyStatus` private and `publishAt` tomorrow 12:00, and read it back; never upload a Short without that publish time. If a check fails and you cannot fix it from the repo files, leave it
private and report it. No Short today is not an error; just report "geen Short".

## B. Comment replies (Claude posts them)
1. Read new comments on the channel's public videos from the last 60 days (Hermoso
   `list_youtube_comments`; vidIQ `vidiq_video_comments` for Precinct Archive). Skip comments
   already answered: check `channel/comments-log.md` / `defector-files/comments-log.md` (create if
   missing) and whether the channel already replied in the thread.
2. Reply to every genuine comment — questions, praise, corrections, case discussion, topic
   requests — up to **20 per channel per day** (Precinct Archive via vidIQ: at most 10, 1 credit
   each). Oldest unanswered first.
3. **Skip** spam, bots, self-promotion, links, abuse, trolling and political fights. Never argue.
4. How to reply: as the channel, in English (British spelling for Precinct Archive, American for
   The Defector Files), in the channel's voice (`voice.md`): 1–3 short sentences, warm, specific
   to what they said, factual. Answer questions only from the video's `research.md`; if unsure,
   say so. Never call anyone guilty who was not convicted, never add new allegations, never share
   personal data, no links except to the channel's own videos or playlists, no begging for
   subscriptions, at most one emoji. If asked whether AI is used, answer honestly that the
   channel uses AI tools (voice, production) and researches every case from archive sources.
5. **Flag, don't just answer:** a factual correction that looks right (log it in the pipeline as
   a possible correction for the owner), a commenter who says they are a relative of someone in
   the case (reply with care and respect only, and flag it), legal threats or copyright claims
   (do not reply; flag), topic requests (add to the case log as candidates).
6. Log each reply: date, video, comment id, short comment, reply text.
Never post the same reply twice; if a posting result is uncertain, check the thread before
retrying.

## Report (Dutch, short — the owner reads it as a notification)
Start with one line per channel: **✅ ingepland voor 18:00** (with the title) or **❌ niet
ingepland**, plus a line for the Short ("Short ingepland morgen 12:00: <title>" / "geen Short") (with the reason, and what the owner can do: e.g. fix X in Studio and schedule it).
The owner can still stop a scheduled video by setting it back to private in Studio. Then per
channel:
what was wrong and what you fixed, what the owner must still do in YouTube Studio (if anything),
the number of comments answered and skipped, and anything flagged. Commit and push the logs.
