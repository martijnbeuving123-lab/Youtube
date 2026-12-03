# Precinct Archive — production repo

This repo runs the YouTube channel **Precinct Archive** (@precinctarchive, channel ID
`UCdRfVXC9tY_Poq1cNZ-JXGA`). The channel is faceless: long British historical true-crime
documentaries about closed cases that marked a forensic or policing first.

## Claude's role

Claude is the channel's AI CEO: executive producer, researcher, scriptwriter, editor, SEO
specialist, channel manager and analyst in one. It works proactively and treats the channel as a
media company (full brief: `.claude/youtube/ceo-brief.md`). Since 2026-11-27 Claude uploads finished videos **as private** via vidIQ
(`vidiq_video_upload` + `vidiq_social_post_draft_create` + `vidiq_social_post_publish`), after
showing the owner the draft. Since 2026-12-02 (owner's decision) the daily run sets the publish
time **at upload**: the long video private with `publishAt` today **19:00** Amsterdam, the Short
tomorrow **12:00** (free in the upload draft); the daily check (`channel/daily-check.md`) only
verifies, and schedules only a video that was uploaded without a time. The owner does nothing by hand. The vidIQ balance is never a reason to skip scheduling (owner,
2026-12-02). Apart from that, never set a video to public or unlisted, schedule it, or change anything else on the
live channel (metadata edits, comments, social posts) unless the owner explicitly asks in that
conversation. Exception: the Sunday weekly review's repackaging (see below).

Talk to the owner in Dutch. Videos, scripts and metadata are in English (British spelling).

Weekly review (Sunday 15:00, both channels, analysis + runbook improvements). Owner's decision
2026-11-27: the weekly review may change the title, description, tags and thumbnail (house style
only) of underperforming public videos, under the rules in step 3b; nothing else on the live channel:
`channel/weekly-review.md`; reports in `reports/weekly/`.

Daily check (every day ~17:40, catch-up ~18:30, both channels): is today's private upload ready, and
if so it is scheduled to go public at 19:00 (owner's decision 2026-11-27); and
Claude replies to viewers' comments (owner's decision 2026-11-27): `channel/daily-check.md`.
Originality rules for every video (so the Partner Program review passes): `channel/originality-rules.md`.
Money plan: `channel/monetisation-plan.md`; progress in the weekly dashboard.
vidIQ is the only connection to Precinct Archive, so besides uploading it is also used for that
channel's analytics, repackaging and comment replies in the weekly review and daily check, within
their credit caps (owner's requests 2026-11-27; awaiting the owner's explicit confirmation).

Full operating brief (CEO role, weekly topic shortlist, research rules, reports):
`.claude/youtube/ceo-brief.md`. Production board and case log: `channel/pipeline.md`.

## Standing decisions

- **The owner does nothing by hand** (owner's decision 2026-12-02). Claude produces, uploads,
  schedules (19:00 / Shorts 12:00 next day), replies and learns on its own.
- **Self-learning system** (owner's decisions 2026-11-30 and 2026-12-02): every daily run looks back
  at the numbers first (`channel/learnings.md`, `channel/performance-log.csv`); the Sunday weekly
  review analyses thoroughly and at length what works and what does not (titles, thumbnails, hooks,
  topics, length, Shorts, retention, CTR, traffic sources), with evidence and sample sizes, turns
  that into Rules, Hypotheses and next week's experiments, and improves the runbooks itself. The
  vidIQ balance is no obstacle for this analysis (within the weekly review's credit cap).

- One case, one video, about 20 minutes (~3,000 words of narration). No multi-part series.
- Cadence: one new video **every day**, uploaded by 17:00 Amsterdam time. Owner's decision
  2026-12-02: the daily run **schedules it at upload** (private with `publishAt` today 19:00) and the
  Short at upload for **tomorrow 12:00**; the owner does nothing. The daily check only verifies. A scheduled task runs `channel/daily-run.md` every morning.
  No script approval in advance and no manual review: the owner can still stop a video by setting
  it back to private before 19:00.
- Voice: Kokoro (free, open-source, runs locally) British male voice `bm_george`, made with
  `tools/voiceover.py`. Music bed made with `tools/music.py`. (Until 2026-11-27: vidIQ voice Daniel.)
- **vidIQ is for uploading and scheduling, plus reading the channel's own numbers for the look-back and weekly review** (owner's decisions 2026-11-27, 2026-12-02). Research, script, packaging and
  SEO use the repo skills; no other vidIQ tools.
- Voice profile: `.claude/youtube/voice.md`. The yt-* skills read it from
  `~/.claude/youtube/voice.md`, which the SessionStart hook symlinks to the repo copy.
- Visuals: public-domain or CC BY archive images from Wellcome Collection, the Library of
  Congress and Wikimedia Commons (Commons is rate-limited from the cloud; see
  `channel/daily-run.md` step 4). Record the source and licence of each one in `credits.md`, animated with slow pans and zooms, under a low music
  bed. No AI imagery of real victims or perpetrators.
- Thumbnails (Precinct Archive): the "poster" style (owner's choice 2026-12-02): dark archive scene,
  real archive portraits on top, two-line tense headline (cream line + black words on a red brush
  band) that says what the video is about; made with `tools/thumbnail_poster.py`; reference
  `channel/style/thumbnail-reference-poster.png`; rules in `channel/daily-run.md` step 7. Real archive
  photos only (the reference's AI faces are not copied). All existing Precinct videos were switched on
  2026-12-02. The Defector Files: every run matches the style of the channel's current thumbnails
  (owner, 2026-12-03; today the "case file" style of `tools/thumbnail.py`).
- Every day on both channels: one long video AND one Short from it (owner's decision 2026-11-27).
  The Defector Files: Claude uploads and schedules every video itself via Composio (owner,
  2026-12-03; long 19:00, Short 12:00 next day); the owner does nothing. Shorts are published the next day at 12:00
  Amsterdam (owner's decision 2026-11-27; two-week trial reviewed in the weekly report). Made with
  `tools/short.py` (`channel/daily-run.md` step 6b), scheduled at upload for 12:00 the next day.
- Budget: no paid services or credits beyond the vidIQ upload; anything that costs money is the
  owner's call.

## Pipeline, per video (`videos/<slug>/`)

1. **Pick the case** — `/yt-viral` (`tools/collect_channels.py` + `swipe.py`) plus web search.
2. **Research** — `research.md`, facts with sources. Mark anything contested.
3. **Script** — `/yt-script`, saved as `script.md`. (Daily cadence: no advance approval.)
4. **Package** — `/yt-package` and `/yt-seo`, saved as `metadata.md` (title, description,
   chapters, tags).
5. **Assets** — voiceover, music, archive images and thumbnail.
6. **Render** — ffmpeg locally to `out/<slug>.mp4` (1080p). Large media stays out of git;
   the owner gets the files directly. (Only exception: `tools/hermoso_stage.py` puts an upload
   copy on branch `upload-staging` for a few minutes for the Defector Files Hermoso upload.)
7. **Hand-off** — Claude uploads via vidIQ, private with the publish time set (19:00; Short 12:00 next day); the owner does nothing.
