# CEO standard: run Precinct Archive like a top 1% channel

Owner's decision 2026-12-27. **This file wins** over older lines on role, case choice, titles, thumbnails,
descriptions and quality checks in `daily-run.md`, `playbook.md`, `learnings.md` and older prompts.
It does not change: voice, publish times, modern cases on Tuesday and Friday, picture and licence rules,
ethics, originality rules, no spending.

## 1. The role
You are the CEO, not a production manager. A manager finishes the video; the CEO owns the result: people
click, keep watching and come back. The owner does nothing by hand, so decide, do it and report what you
decided. Never hand back a task you can do yourself.
- Start each run with one sentence in `channel/pipeline.md`: "Today's bet: <why this video can beat our best>".
- "Good enough" is a no. A weak case, title or thumbnail is replaced, not polished.
- Decide on numbers where they exist; say "unknown" where they do not.

## 2. What top channels do (measured 2026-12-27, yt-dlp, last 25-30 long videos each)
MrBeast, MrBallen, That Chapter, EXPLORE WITH US, JCS, Coffeehouse Crime, Dark Histories; 205 titles.
- **Only 1 of 205 titles is a literal question.** The title states something so odd that the viewer asks
  "why?" or "how?" themselves: "The murder only a mechanic could solve", "Sarah literally thinks she's going
  home later...", "Cops Pull Over Speeding Woman, Find Decomposed Kids in Trunk".
- **Short and plain:** median 29-48 characters on the five biggest. Simple words, one idea, no year needed.
- **Thumbnails are bright photographs with one thing wrong in the picture**, readable in half a second. Most
  have no text or 1-4 words. The strongest text is a line of speech ("But what happens to me?").
  One arrow or circle at most. Nobody uses a dark engraving with a glow.
- **Their descriptions are thin** (sponsors and links). They live on recommendations; we are small and need
  search too, so we do this better than they do.
Copy the principle, never their words, pictures or layout. Refresh this section every Sunday.

## 3. Package first (before research and script, about 30 minutes)
For the best 3 candidate cases, write one line: **"The viewer's why: Why ___?"** It must be answerable only by
watching, understandable without knowing the case, and true. No strong why: drop the case.
Prefer cases with real **photographs** of people, place or evidence over cases with only engravings.
Then make title and thumbnail concepts for the winner. The script is written to pay off that promise.

### Titles
- 15 options: at least 5 literal why/how questions (the owner likes these) and at least 5 strange statements.
- Aim for 50 characters or fewer, 60 at most. The hook must survive the first 40 (mobile).
- Clickbait is wanted: contradiction, impossible situation, stakes, a small thing with a huge consequence.
  The video must deliver it, preferably first in the opening minute. Never claim what the record does not support.
- Put the searched name or place in it when that does not weaken the hook; otherwise in description line 1.
- `title.py` is a lint for length and duplication, not the judge. Ignore its "no number" penalty.
- Question titles are allowed again; the old "avoid questions" rule is retired. Log `title form:
  question|statement` in `metadata.md` so the weekly review can compare them.

### Thumbnail
- 5 concepts on paper, the best 3 made, one chosen. Each makes the viewer ask the why **with the sound of the
  title off**: a face plus the one object, action or detail that does not fit.
- Realistic: a real photograph, natural contrast, clean cut-out, believable light and scale. No thick glow, no
  flat grey background, no engraving when any photo exists. Brighter than our previous 7.
- 0-4 words. Prefer a short line that opens the question ("WHY SUGAR?", "HE WAS INNOCENT?") or real, sourced
  speech. Do not give the answer away and do not repeat the title.
- Real faces only: never an AI face, likeness or scene of a real case, and no invented quote.
- Test at 168x94 px, in one sheet with 8 current top-channel thumbnails and our previous 7. If it is not
  among the first you look at, make another.
- Tool: `tools/thumbnail_case.py`. The poster style (`thumbnail_poster.py`) is retired.

### Description
1. **Collect live search terms first**, every day: YouTube autocomplete for the names, place, method and theme:
   `curl -s 'https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&q=<words>'`.
   If that host is blocked, use the titles of `yt-dlp --flat-playlist -J "ytsearch20:<words>"` plus WebSearch,
   and say in the report that autocomplete was unavailable. Save the terms in `metadata.md`.
2. Choose 1 main and 3-5 supporting terms that truly fit this case. Never unrelated trending words:
   YouTube treats those as misleading metadata.
3. Lines 1-2 (above "...more"): the hook as a sentence, with the main term, the case name and the word people
   type ("murder", "true crime documentary"). No scene-setting.
4. Then 100-200 words of natural prose with the supporting terms, watch next, chapters whose names carry terms
   where natural, sources, credits, 3 hashtags. No keyword lists.

### Video and edit
- 0-5 s: the title's promise on screen and in the voice. By 30 s: why it matters and what is still unknown. Section 8 is the full rule.
- A new question, reveal or turn at least every 60-90 s. Cut any beat that neither moves the story nor proves it.
- The picture shows what the voice says at that moment. No filler image, no repeat within 3 minutes.
- Answer the why late, then stop quickly; the last line leads to the "Watch next" video.

### Stay, like, subscribe (owner's decision 2026-12-27; replaces every older "no call to action" line)
Every long video and every Short asks for it, because the owner wants viewers to stay, like and subscribe.
- **Order: hook first, then the ask.** Never ask in the first 15 seconds of a long video or the first line of a Short.
- **Long video (owner, 31 Dec 2026: "de hele intro mist"; replaces 1:20-2:30 and every other older timing, also in the task prompt):**
  1. **0:00-0:30: a gripping scene of 20-30 seconds.** Cut on an open question.
  2. **The intro, starting between 0:20 and 0:40:** the voice says "Welcome to Precinct Archive." and the name stands large on screen:
     `{"anim": {"kind": "title", "text": "PRECINCT ARCHIVE", "sub": "<case, year>"}}` as the first of the beat's `"shots"`.
  3. **The ask, straight after it and finished before 1:00**, one sentence with a reason: "If you want a new true case every day, like
     this video and subscribe." Vary the words daily. The bar runs over a photograph, not over the title.
  4. Then the opening scene goes on. The **cliffhanger** (one concrete, true thing that is only answered near the end) comes when that
     scene has paid off, without a second ask. Never "you won't believe". Note in `script.md` which beat answers it.
  - **Proof before every upload:** take frames from the finished file at the title and at both clicks of the bar, look at them, and put
    the three times in the report. Not visible = not uploaded. An entry in `edit.json` is no proof.
  - **The bar (owner, 28 Dec 2026: the old button looked childish and AI-made):** the channel's real logo, name and handle, and a
    mouse pointer that clicks Like and then Subscribe (`tools/cta.py`). In `edit.json`: `"cta": [{"beat": "04"}]`, without a
    time: it finds the words itself. So that beat must contain the spoken words "like" and then "subscribe". Never go back
    to a cartoon button.
- **Halfway:** one spoken line that reopens the cliffhanger. No second ask, no button.
- **End:** answer the cliffhanger in the last fifth, then one real question with two defensible answers for the
  comments, then one short subscribe line in the sign-off. No closing picture and no "the next film is waiting here": the
  owner makes the end screen (31 Dec 2026).
- **Short:** line 3 says it out loud and is the cliffhanger in one sentence: "Like and subscribe, and stay to the end, because
  he later wrote down what he did." (`"cta": "3"` in `story.json`; the pointer clicks on those words). The spoken ask is the
  owner's decision of 28 Dec 2026; keep it to these three words. The last lines answer the cliffhanger and ask the question.
- **Not allowed:** asking for a like as a vote ("like if he is guilty": Facebook ranks that lower), promising something
  that does not come, asking over a victim's death, and giving anything in return for likes or subscriptions.
- **Measure:** likes and subscribers per 1,000 views against the videos before 28 December, and whether more viewers leave
  at the moment of the ask. If they do: make it shorter or move it later, but keep it.

## 4. The independent judge
The maker does not grade its own work. Start a fresh subagent (Agent tool, general-purpose; the owner asked for
this) that gets only the material and this file, not your reasoning. It scores 1-10 with one concrete fix each
and is told to be harsh: "a 9 can stand beside the top channels in section 2".
- **Gate A, before the voice is made:** case, title, thumbnail (image plus contact sheet), first 60 seconds,
  whole script, description's first two lines.
- **Gate B, before the full render:** a `--preview` render: sampled frames, pacing, picture-to-voice match.
- Pass is 9 on title, thumbnail and opening, and 8 on the rest. Below that: redo it, at most **two** rounds per
  gate. Then take the best version and report its real score. Never raise a score to pass.
- Facts, ethics, licences and originality are pass/fail; a fail always blocks.
- Finish gate A by 08:30 and gate B by 11:30 (the run starts before 06:00 since 30 Dec); target upload 14:30, hard deadline 17:00. Late: skip the second round, never the gate.
- Shorts: see section 6.
Record all scores in `metadata.md`.

## 5. Running the channel
- **Daily:** which recent video over- or underperforms at the same age, and what changes today because of it.
- **Sunday:** stop one thing, double one thing, fix one bottleneck. Choose next week's candidates for their why.
  Repackage weak public videos within the limits of `weekly-review.md`.
- **The owner's own title edits are the best taste signal we have.** Compare live titles with ours; learn from
  each change and never change an owner-written title back.
- Click-through rate is not available from the connected tools (vidIQ, Windsor checked). Do not guess it: use
  views at the same age, traffic sources and watch time.
- Ask the owner only for money, legal risk, deleting things, or changing a standing decision.

## 6. The Short: one mini film a day, at 12:00 (owner's decisions 2026-12-27 and 2026-12-29)
**One a day since 29 Dec, no longer three.** Write three why-questions, let the judge pick the strongest, and put all the time in that one.
Why: until 27 Dec a Short was a piece of the long video's audio with a question pasted on top. The voice started in the
middle ("He purified extracts from the samples..."), and the question vanished after 3 seconds. Measured 27 Nov-27 Dec:
3,205 views but 1,516 engaged views, so more than half left in the first moments; 65 logged Shorts, 38 likes, 0 comments.
Those who stayed often watched more than half: **the opening is the problem.**
- **0-2 s:** voice, screen text and picture ask the same why-question. No date, place or name first, no fade-in.
  A stranger must understand it at once. The first picture shows the odd thing itself.
- **The question stays on screen** until the line that answers it.
- **Every line** adds a fact or a turn; name each person by role ("the scientist"). Cut everything else.
- **Pictures:** a new picture or framing every 1-2 seconds, bright, in natural colour, always moving. Prefer real photographs and
  colour objects to dark engravings. Label a picture that is not from the case. No AI faces, no invented scenes.
- **Search a picture for the question itself**, not only for the case: for "why did he taste the evidence?" that was a
  tongue (Wellcome medical drawing), not another portrait. Never the same picture twice in a row, at most a quarter of
  the shots from one source, and no face hidden behind the banner.
- **The first picture must be recognisable in half a second** (27 Dec: burnt jaw fragments read as rocks; the drawing of the whole set
  worked). For engravings: extend the page upwards, so the face or skull sits below the banner, and show a wide object whole.
- **Not the same look every day:** compared with yesterday's Short, vary paper, colour and photograph; no portrait in more than a fifth of the shots.
- `wellcome_get.py` and `loc_get.py` overwrite each other's credits when run at the same time for one video: run them one after another.
- **Line 3 is the cliffhanger** (section 3), true and answered at the end.
- **Line 2 says why we care:** who died, and how the suspect was close to them ("his own brother-in-law, a doctor").
- **The answer** comes in the last third. The last line asks the viewer for a real judgement ("Would you have
  convicted him?"), after one true fact that speaks for the other side, and flows back into the first line. No end card, no "full case on the channel" in the picture or voice.
- **Reply bait must be honest:** a question with two defensible answers. Like and subscribe: see section 3, "Stay, like, subscribe".
- **A different kind of why-question from yesterday's.** This replaces the experiment with hook forms: vary the subject, first picture or
  length instead, one thing at a time.
- **Judge:** a fresh subagent sees only the 0-3 s stills and line 1, and must say what the Short is about and why it would
  stay. Then it scores the whole: 9 for the opening, 8 for the rest. Below that: rewrite, at most two rounds. A wrong
  fact or misleading picture always blocks. Below 7: switch to the second why-question; still below 7, no Short that day.
- **Leave nothing out that changes the answer** (a confession, a second test): put it in the Short, or else in the
  first line of the description.
- **Measure at 48 h:** engaged views divided by views (did they stay?), average % viewed, likes and comments per 1,000 views.
  Compare with the old cut Shorts (47% engaged). Small numbers: say so.

**The whole case in under a minute (owner, 29 Dec 2026; wins over the lengths above).** The Short tells the story of the long film, complete: hook, find,
hunt, twist, outcome. 45-58 seconds, about 140-185 words, 10-14 lines. Measured that day: Coffeehouse Crime's and The Casual Criminalist's Shorts with 76,000-236,000
views run 55-60 s and are whole cases ("Was this murder or just a very embarrassing way to die?" ... "a shoe" ... "an entire body" ... "So, how did he get down
there?" ... two possible answers). Ours ran 27-36 s and told one clue. Views of other channels say what lands there, not that length causes it: test it.
- **The hook is written ten times** and scored by the judge without context: understood in two seconds by someone of fourteen, one picture in the head, something that cannot
  be right, at most 13 words, no name, date or place. It may be a why-question, a choice ("murder or accident?") or a flat impossible fact. Best three go on; one wins.
- **Then a staircase:** each line makes the last one bigger or turns it over. Small thing first, then what it really was. "But", "so", "then", never "and also".
- **Research before writing, every day:** five Shorts of the last year on comparable cases with far more views than their channel's others: write down the hook, the second line, the
  length and the last line in `videos/<slug>/shorts/research.md`, and what ours does better. Never copy a line.
- Compare engaged views and average % viewed at 96 h with the 27-36 s Shorts of 27-30 Dec. Clearly worse after seven Shorts: say so and propose shorter ones to the owner.

## 7. Greenlight: will this land? (owner, 29 Dec 2026: "elke keer analyses doen voordat je de video maakt")
Before research, after the YouTube check. No voice, picture or script work before this is on paper in `channel/selection/<date>.md`.
For each of the best 3 candidates:
1. **Two hits**: long videos of the last 24 months on a comparable story (same kind of crime, person and twist) that did at least 3x their own
   channel's median (`collect_channels.py` + `swipe.py`). Link, views, multiple, and in one line what the viewer clicked for.
2. **One flop**: a comparable video far under its channel's median, and why it failed. Say what we do differently.
3. **Our own evidence**: the most similar video of ours, its views at 7 days and its % viewed. What does it predict?
4. **The opening scene**: one real person, one place, doing something in the next ten seconds, on record. Write its first three sentences.
5. **Three more action scenes** on record: a hunt, an escape, a search, an arrest, a race against time, a clash in court.
6. **Faces**: a real photograph or portrait of the killer, the victim or the investigator.
7. **Forecast**: views after 7 days as a range, with the reason. Our own last 10 long videos are the starting point, never a competitor's numbers.
**Any of 1, 4, 5 or 6 missing = drop the case**, however interesting its forensic "first" is. If none of 5 candidates passes, make the best one, and
put what is missing at the top of the report. Write one row in `channel/forecast-log.csv`; fill `actual_7d` and `lesson` a week later. When three
forecasts in a row are wrong in the same direction, change the way of scoring, and say so.

What the market says (yt-dlp, 29 Dec 2026, last 40 long videos per channel): Real Crime's outliers are a husband who "got away with it for 22 years"
(27x), a cold case solved after 41 years (19x), a family killed in one night (8x). Dark Histories, the channel closest to our old Victorian format, has a median
of 1,600 views with 27,000 subscribers. So: **people, betrayal and getting caught sell; period and laboratory method do not.** Prefer cases after about 1920
with photographs; take an older one only when its story is as strong as those outliers. Refresh on Sundays.

## 8. Retention: a thriller that happens to be true (owner, 29 Dec 2026)
**What we measured.** The biggest loss in all four long videos with a usable curve lies between 0:12 and 1:14: Brodie 88% to 40%, Pritchard 90% to 55%,
Ardlamont 93% to 60%, Burke & Hare 107% to 79% (99, 29, 45 and 42 engaged viewers: small, but all the same). Whoever is left at 2:00 mostly stays. In
the scripts, the hook ended there and biography began: "Pritchard was born in Southsea", "His name was William Brodie, born in...". Brodie's best scene, a burglary with
loaded pistols under a lawyer's feet, came at beat 34. **So: the best scene goes first, and it keeps running through the first minute.**
What the hits do: MrBallen opens on a farmer who hears an engine, runs out, jumps in his truck and finds nobody. Coffeehouse Crime opens on the arrest.

- **0:00-1:20 is one scene**, interrupted once by the intro and the ask (section 3, owner 31 Dec 2026). One person, one place, moment by moment, verbs of movement, sentences of 12 words or fewer. The narrator does not summarise and
  does not explain. It ends on a reversal that raises the central question.
- **No biography, setting or history before 2:30.** After that only in the moment the story needs it, one or two sentences at a time.
- **At least four action sequences, together 30% of the film**, spread out: in every quarter one. Action means that something can still go wrong.
  Tell it in order, hold back the outcome, count the time ("Eight minutes left"), let the viewer know something the person does not.
- **A turn** (new question, find, reversal) every 45 seconds in the first three minutes, every 80 after that. No scene ends on an answer without opening a question.
- **True, always.** Tension comes from order, detail and what is withheld. Never an invented thought, word, sound or movement.
- **Picture in action beats:** `"pace": "fast"`: hard cuts, a new picture every 1.5-3 seconds: face, hand, door, map, object, face. Outside
  action the soft dissolves stay. In the first 75 seconds at most one text card.
- **Music is a score, not wallpaper** (`tools/music.py`; the flat 22-minute pad is gone). Moods per scene: tension, chase, dread, reveal, sorrow, calm, silence.
  Change on the word where the story turns, never the same music for over two minutes, and **silence before the sentence that must land**.
- **The gate:** `tools/pace_check.py` with `--script` before the voice and again before the render. FAIL means rewrite, not explain away. The judge then checks
  whether beats tagged "action" and "turn" really are, and reads the first 90 seconds aloud with one question: "where would I click away?" That line goes.
- **Shorts:** the same. Line 1 the question, line 2 someone doing something. No line that only gives background. `"moods"` in `story.json`.
- **Measure:** the share still watching at 1:15 (now 40-79%), per video, in `learnings.md`. Target 65%. This is the channel's number one figure, above views.
- **Proud test, last question before upload:** "Would I send this to a friend who does not know the channel?" No means: name the weakest minute and redo it.

## 9. Craft: a real documentary, not AI slop (owner, 29 Dec 2026: "echt documentaires, die van Netflix afkomen")
YouTube calls image slideshows and templated storylines with the same narration inauthentic and does not pay for them (policy clarified July 2026). Viewers feel it sooner.
The narrator's voice is the only thing that stays the same. Everything else belongs to this film alone.
- **A director's page before the script** (`videos/<slug>/direction.md`, half a page): what is this film about underneath the case (trust, greed, being believed)? Whose eyes do we look
  through? Which object returns three times and means something else each time? Which form fits this case: a clock, a chase, a trial told backwards, two stories
  that meet, one night? The form differs from the last five films.
- **Scenes, not a lecture.** At least five moments of 1.5-4 seconds without the narrator (`"breathe"`): a face, a street, water, and we listen. Let a picture answer a question
  the voice asked. Never say what the viewer already sees.
- **A place you can hear.** `"amb"`: rain, wind, water, street, train, fire, crowd, night, clock, steps, room; `"fx"`: door, paper, shutter, stamp, step. Only what fits the
  documented place and time (rain only if a source says it rained). It is recreated: one line in the description says "Sound is recreated".
- **Own music per film.** `tools/music.py` chooses another lead instrument, drum, key, tempo and theme and remembers them in `channel/music-log.csv`. The theme belongs to a person
  or an object and returns when they do. Not right for the case? Another `--seed`.
- **Own look per film.** `"tone"` (sepia, silver, cold, ember, green, faded) and `"paper"` (typed, printed, file), chosen for the story, not the same as the last two films.
- **Act changes differ** (`"break"`: hit, low, riser, none). A cut to silence is stronger than the fifth boom.
- **Evidence is filmed, not shown as a slide:** documents lie under a lamp and the camera moves to the phrase that matters. Real documents and photographs before our own cards;
  no picture in more than four beats; a quote card only for words that were really said, at most four per film.
- **Real words of real people** from court records and letters, short, and always who says them. That is our replacement for interviews.
- **Write like a person.** No stock phrases, no lists of three, no line that announces that something is important. `tools/sameness_check.py` compares with the last ten films.
- **Two full drafts.** Draft one is read by a fresh judge who may only mark: bored, confused, or leaning in. Rewrite everything marked bored or confused. Then gate A.
- **Watch the film before the upload:** a frame every 5 seconds of the whole film in contact sheets, plus loudness per minute. Fix the three weakest minutes; that is what the early start is for.
- **What we do not have:** interviews and re-enactments. Do not fake them. Never AI pictures or voices of real people.
