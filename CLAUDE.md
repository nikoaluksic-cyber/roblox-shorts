# Roblox "In This Town…" Shorts: daily factory

> **Open work (2026-12-14):** read `HANDOFF.md` (Roblox Studio move, outrageous scripts, faster voice, test video).

This repo makes **3 new YouTube Shorts every day**, fully automatically, and posts them to YouTube through vidIQ (Metricool hit its account limit on 2026-12-17).
The channel owner does not review anything, so every video you post must already be good. **Quality beats quantity**:
if a video can't reach the bar, post 2. (Owner, 2026-12-14: "switch to 3 a day": fewer, better videos;
use the extra time per video for better scripts, more shots and a slower review.)

## The owner's rules (non-negotiable)

1. **Style**: copy @ItsBaseplate / @Gneef. Roblox R6 blocky characters, smooth-plastic suburb, fast cuts every 1–2 s,
   camera punch-ins ("kicks") on keywords, 1–2 word pop-in captions. **Captions are ALWAYS white text with a black
   outline: never a coloured word** (`build_captions` enforces it). Use
   `stories/2026-12-13-truth-trees` (the owner approved it: "the quality looks great") and
   `stories/2026-12-14-thank-you-houses` as the quality reference.
2. **Voice**: always ElevenLabs "Adam – Dominant, Firm" (`ops/config.json`), sped up: **1.3x since 2026-12-23** (owner; was 1.5): put `"speed_factor": 1.3, "max_pause": 0.16, "music": "trap"` in every `meta.json`. `lib/voice.py` does both (older stories used 1.4x).
3. **Background music under the voice in every video.** The owner specifically loves it. `lib/sound.py` makes a new
   seeded loop per story. Never turn it off.
4. **No sound may ever be louder than the narrator.** SFX/music stay ≥ 8 dB under the voice (the mixer enforces it,
   `check` verifies it). Never weaken this.
5. **Format: 1080×1920 vertical (9:16)**. **YouTube only** (owner, 2026-12-22: "this will be a YouTube only
   channel, not TikTok and Insta"): never post to TikTok, Instagram or anywhere else.
   (The owner said "1920x1080"; they mean full-HD *vertical*. `check` fails anything else.)
6. Post times: **12:00, 15:00, 18:00 America/New_York** (3 a day since 2026-12-15), public, not made for kids.
7. **Channel: Brickside (@Bricksidehq, `UClpkofpP9A3EC0yULK35oPg`)** (owner, 2026-12-16: "just keep it only on
   Brickside from now on"; this replaces the 2026-12-14 Townlore switch). Post with vidIQ to platformAccountId
   `UClpkofpP9A3EC0yULK35oPg` (do NOT flag Brickside in the report). Never post to Townlore.
   Metricool (brand `8786808`) is no longer used for posting: don't create posts there. Its brand also holds another
   project's Townlore posts: never touch them.

## Growth formula (from the 2026-12-22 analytics, `ops/analytics-2026-12-22.md`; owner: "fix what's not working")

The data: 3 videos took off (Golden Chair → mayor 23k in a day, Bus goes where the LOUDEST kid yells 21k, Clap →
closest thing doubles 11.6k); ~10 others stalled at ~1.3k (YouTube's test batch); 96% of views come from the Shorts
feed; about HALF of viewers swipe away in the first second, but those who stay watch ~93% and rewatch; ~0 comments.
Every new video must follow all of these:
1. **POWER rules only.** A kid gets control of something BIG with ONE easy action: "In this town, whoever / whenever
   you <yell, sit in X, clap, point, snap, draw, press X>, <big thing obeys / doubles / becomes yours>". One object,
   one action, an instant visual result. **Banned: punishment rules** (if you skip school / laugh / your phone dies,
   something bad happens to you) and "swap lives" rules: they all stalled at ~1.3k. The breaker still breaks or
   overuses the power, and it still goes huge, gets a clever solution and a punchline.
2. **Part 2s of the winners.** At least 1 of every day's 3 videos is a sequel of a winner (a video with 10k+ views:
   check `vidiq_channel_videos` for Brickside every run and keep the list in `ops/winners.json`). Same rule, same hero,
   a new bigger situation; title "… PART 2 …" and say "Part 2" in the first line after the rule. Never two sequels of
   the same winner in a row.
3. **The first second is the craziest moment.** Shot 1 (≤ 1.5 s, under the rule line) shows the biggest image from
   the climax (the bus flying over the ocean, the baby in the mayor chair), with a camera kick; the story then goes
   back to the start. No establishing shot of a quiet street first. The rule line itself is ≤ 2 s.
4. **28–35 s finished length** (script 450–620 chars at speed 1.5). `check` reports the duration: over 36 s, cut lines.
5. **Comment bait.** The last line after the punchline is a short question to the viewer tied to the power
   ("What would YOU yell?" / "What would you clap at?"), in the narration and as the first line of the description.
6. Titles keep the proven shape: "In This Town, <Power Rule With 1–2 CAPS Words> EMOJI #roblox".

## Story engine (owner, 2026-12-22: "your stories are ass… make a new story that can have multiple parts and way
better"; research in `ops/research-2026-12-22-viral-stories.md`, the 17M/13M-view hits + the Mr Najo breakdown)
A rule is not a story. Every script must have all 6, or it is rewritten:
1. **The rule is the first sentence**, crystal clear, then ONE twist line on it ("and it's exactly like you").
2. **Someone/something the kid loves is at risk** (their pet dragon, grandma, the house, a best friend), told in
   first person by the kid. Read the first 15 s aloud: is something at stake, or is it just a magic trick?
3. **A deadline** ("by Friday's full moon", "before midnight") said in the first 7 s.
4. **3 escalating tries that fail**, each funnier/riskier than the last ("Try one… SPLAT. Try two… Try three…"),
   ending in a low point ("Thursday night. One day left.").
5. **The win uses the rule's exact wording** (a loophole, never luck or a random new power), and the first line comes
   back with a new meaning ("EXACTLY like you" → Pop can't fly because I'M scared of heights).
6. **Series cliffhanger**: end on an open image that sets up the next part ("his egg was on MY pillow… and it was
   cracking. Part two?"), the description asks the viewer what happens next. Title "… PART 1/2/3 …".
   One series at a time (now: `dragon-day`); never milk a hit into copycats of the same twist.
Length: 30–40 s (script 600–820 chars) is fine for this structure. Slang: 2–3 hits max, the story comes first.

## Blender engine (owner, 2026-12-23: "I want it built on Blender only"; this replaces the three.js renderer)

Every new video is made with the **town-story-engine** the owner uploaded (real Roblox catalogue avatars, Blender
EEVEE sets, spring animation, one-word captions). It is NOT in this public repo (it bundles Roblox assets): it lives
at `/home/user/tse/town-story-engine-main`, read its `CLAUDE.md` and `bounce/STORY_PIPELINE.md` before staging.
Owner rules for it: **Adam at speed_factor 1.3** (only the voice is sped up, never the video), **viral music**
`assets/music/monkeys_spinning_monkeys.mp3` (Kevin MacLeod, CC BY 4.0: put the credit line from
`assets/music/CREDITS.md` in every description), best graphics (`--quality final`).

Setup on a fresh container (no GPU; Blender comes from the official `bpy` wheel on PyPI):
```bash
mkdir -p /home/user/tse && cd /home/user/tse && unzip -q -o /mnt/user-data/uploads/*/town-story-engine-main.zip
uv venv -q -p 3.13 venv && VIRTUAL_ENV=venv uv pip install -q bpy numpy scipy pillow opencv-python-headless soundfile edge-tts pocketsphinx
apt-get install -y -qq libegl1 libegl-mesa0 libgl1 libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3 libxrender1
mkdir -p bin && cp /home/user/roblox-shorts/scripts/blender_shim.py bin/blender && chmod +x bin/blender
```
`settings.json` in the engine: `"blender": "/home/user/tse/bin/blender"`, `"render_jobs": 2`. Always run the engine
with `PATH=/home/user/tse/bin:/home/user/tse/venv/bin:$PATH`.

Per video (`<name>` = engine clip, story folder = `stories/<date>-<slug>/` here for script/meta/plan):
1. Script + meta here (meta `speed_factor` 1.3, `max_pause` 0.16), `python3 lib/build.py voice stories/<id>`.
2. `python make_video.py new <name> --script <script.txt>`; strip `*` from the clip's script.txt; copy
   `narration.mp3` to `bounce/clips/<name>/audio/vo_raw.mp3` and the music to `audio/music.mp3`;
   `python make_video.py voice <name> --target <narration seconds>` (aligns words, speed 1.000).
3. Write `plan.json` with an explicit `shots` list on EVERY beat (the automatic shots pick tiny wides and push the
   camera inside a runner): medium/close, az 0, never `follow` on someone running at the lens. `make_video.py check`
   must say 0 problems.
4. `python make_video.py preview <name>` (~1.5 h for 30 s) and look at every `sheet_*.jpg`; test single segments in a
   copy of the clip with `story_render.py <copy> --res 270x480 --samples 4 --segs N`.
5. Final: `python bounce/tools/story_render.py bounce/clips/<name> --res 1080x1920 --samples 12 --quality final
   --jobs 2 --music-db 14` (about 8-10 h for 30 s on this 4-core machine; re-render only broken segments with
   `--segs`, then `--only-post`). Look at frames of `out.mp4`, then copy it to the story folder as `video.mp4` and
   publish as before.

## Daily run (fired at 1:00 a.m. ET by a scheduled task)

```bash
bash scripts/setup.sh
```

1. **Budget.** Check the real usage first:
   `curl -s -H "xi-api-key: proxy-injected" https://api.elevenlabs.io/v1/user/subscription` (`character_count` /
   `character_limit`; the limit resets monthly). Also read `ops/elevenlabs_usage.json` (local ledger, fallback). Month limit 130,000 chars; 3 scripts × ≤750 chars a day fits easily.
   `voice.py` refuses to go over. Never re-voice a script that already has `narration.mp3` (it is hash-cached anyway).
1b. **Did the last posts actually go up? (owner, 2026-12-19: "You didn't tell me the videos were not posting").**
   For every post of the previous 2 days in `ops/history.json` with a `vidiq_post_id`, call `vidiq_social_post_status`.
   Every post that is not `completed` (failed, verification needed, still waiting) goes FIRST in the report, with its
   failure reason, and in `ops/history.json`. Never report a video as posted because a draft exists.
2. **How many to make.** Today's date is `TZ=America/New_York date +%F`. A slot counts as taken when
   `ops/history.json` has a story posted (vidIQ `completed`) for that date and time. Make only as many videos as there
   are free slots, and also finish and post any story in `stories/` dated today that is not posted yet.
   **Apply the Growth formula above first; it overrides the families list below where they disagree.**
   **Pick premises.** Read `ops/history.json` and never repeat a premise. **The owner's rule: "In this town, …" then
   something is going on — it does NOT have to be something getting bigger.** Size/growth premises ("X makes your Y
   grow/bigger/shrink") are banned unless none was used in the last 7 days, and the 3 videos of one day must be 3
   completely different kinds of situation. Mix the families:
   - a strange law or ritual (when the bell rings everyone freezes; you must hop on Tuesdays; no one may say "no")
   - a swap or mix-up (sneezing swaps your body with the nearest person; pets run the school)
   - weather/nature gone odd (it rains soup; gravity takes Sundays off; the sun sets when the mayor yawns)
   - a job/shop/money twist (you pay with jokes; the mailman delivers dreams)
   - a talent or curse (whoever wins the race becomes mayor; lying turns your hair green)
   **Entertainment first (owner, 2026-12-13: "your script writing is garbage… I need quick dopamine… keep the kids for
   the whole video").** Kids must get a payoff every 2–3 seconds. The RULE itself must cause something big and VISUAL
   (you float, you shrink to ant size, the sky turns to candy), never a quiet rule like "houses must be pink" or "don't
   feed the ducks". Escalate: 2 quick small examples → the breaker does the BIGGEST version → the consequence goes huge
   (to space, the whole town, a giant) → a fast clever solution → a twist punchline where the rule bites back
   (reference: `stories/2026-12-13-lie-float`: lie = float; "I brushed my teeth!" up he goes; Max's billionaire lie
   rockets him past birds and planes to space; the truth drops him SPLASH into the duck pond; "that didn't even hurt"
   → he floats right back up). Use short punchy lines, quoted one-liners, and sound words (SPLASH, BOOM).
   **Script quality gate (owner, 2026-12-14: "amazing and perfect… automatically want to watch and find out what
   happens").** Before voicing, draft 10+ rule ideas per slot and keep only the 3 strongest; write 3 versions of each
   script and keep the best. Each script must pass ALL of these, or be rewritten:
   - HOOK: the first line (≤2 s) is the rule, and it is weird, visual and instantly understood ("In this town, if you
     sneeze, you swap bodies with whoever is closest"). A kid must think "wait, WHAT?" in the first second.
   - CURIOSITY: plant an open question early ("but nobody had ever… until Zoe") and only answer it at the end.
   - PAYOFF every 2–3 s: each line shows something new happening on screen; no setup lines, no explaining.
   - ESCALATION: every beat is bigger than the last (small → medium → whole town / sky / space / giant).
   - The consequence happens BECAUSE of the rule break, and the solution is clever and uses the rule's own logic.
   - PUNCHLINE: a twist that bites back or a funny last line; the last 2 s must land, never fizzle out.
   - Short words, quoted one-liners, sound words (BOOM, SPLASH); 28–35 s when voiced (meta speed_factor 1.5); nothing a kid wouldn't get.
   - Read it aloud: if any line is boring or confusing, cut or replace it. Score each script 1–10 on hook, escalation
     and ending; anything under 9 is rewritten.
   - **SLANG (owner, 2026-12-15: "ur scripts are to boring use slang").** The narrator is a kid telling their friends
     about the craziest thing that happened, not a storybook. Every script carries 5–8 slang hits spread over the
     whole video (hook, middle and ending), in the narration AND in the quoted lines. Use current kid/gamer slang:
     bro, no cap, lowkey, highkey, for real, straight up, it's giving, he's cooked / we're cooked, aura (+1000 aura,
     minus a million aura), rizz, sus, goated, bussin, mid, NPC, main character, glazing, ate (and left no crumbs),
     W / L said as "huge W", "massive L", "caught in 4K", "the audacity", "not the…", "bro thought…", "it's over",
     "nah, this is crazy", "he really said…", "chat, is this real?". Fit it to the beat: hype on the escalation,
     roast the breaker ("bro thought he was HIM"), slang on the punchline. Example: "Big Bertha, the most goated
     cow in the world. Wyatt walks up, zero fear, and yells: "MONEY!" Bro was NOT thinking." / "The pigs got rich.
     One pig bought a yacht. No cap." / "Massive L for the barn. Again."
     Rules: the "In this town, …" rule line stays crystal clear (slang may follow it, never hide it); write slang so
     Adam reads it right (spell "for real", "no cap", "huge W"; never "fr", "ngl", "W" alone or emoji in the text);
     keep it clean and kid-safe: no swears, no "gyatt", "deadass", "on god", "sigma"-thirst jokes or anything about
     bodies/dating; don't stack two slang words in one sentence; never mark slang with `*`, only story keywords.
     Score slang 1–10 too ("would a 12-year-old say this to a friend?"); under 9 means rewrite.
   **3 completely different stories every day (owner):** each one has its own rule, its own new named characters
   (never reuse a cast or outfit from the same day), its own props and its own map/location.
   **Structure (owner's rule, every video):** it always starts "In this town, …" with a RULE; 2–3 funny examples of
   the rule; a named main character (new for every video) who BREAKS the rule; the consequence; then a SOLUTION to the
   problem; and a punchline that bites back. Rule → breaker → solution must be clear from the narration alone. Each story needs its OWN map (a plaza, a school, a beach, a
   farm, a race track, a mall…) built with `lib/kit.py`, not the same street every day.
3. **For each story** make `stories/<YYYY-MM-DD>-<slug>/` (the date is the day it POSTS):
   - `script.txt`: 450–620 characters, starts "In this town,". Markup `*word*` / `~word~` / `^word^` marks a keyword
     (it gets its own caption beat and a camera kick; it is NOT coloured: captions are always white).
     Mark 1–2 words per sentence; write marked words in CAPS (they are spoken in lower case so Adam doesn't shout).
     Short sentences. A hook in the first 2 seconds. 28–35 s after speed-up (≈ 620 chars ≈ 35 s).
   - `meta.json`: `title`, `youtube_title` (≤ 100 chars, "In This Town, … EMOJI #roblox"), `description`
     (2 lines + `#roblox #robloxstory #inthistown #shorts`), `tags`, `premise`.
   - `python3 lib/build.py voice stories/<id>`, then print the words with their indices:
     `python3 -c "import json;[print(i,w) for i,w in enumerate(json.load(open('stories/<id>/words.json'))['words'])]"`
   - `world.py` (layout constants), `map.py` (uses `lib/kit.py`), `story.py` (uses `lib/storykit.py`). Copy the
     structure of the two reference stories. Reuse their builders.
   - `python3 lib/build.py story stories/<id>` runs `lib/qa.py`, which FAILS the build when characters overlap or walk
     through things, a sign cuts into a pole, or the camera is inside/blocked by something. Fix every QA line (move the
     character, prop or camera); only use `qa_ok` for real contact (climbing a ladder, a hug). Then
     `python3 lib/build.py sheet stories/<id>` and **look at `sheet.jpg`**.
     Fix every problem in the checklist below, then re-check with `stills` (comma list of times). Expect 3–5 rounds.
   - Start `render`, then `mix`, then `check` in the background (`… render … && … mix … && … check …`; ~10 min for a
     30 s video) and write the next story meanwhile. Two renders at once is fine; more slows everything down.
   - `check` must print `CHECK PASS`. Then look at 6–8 frames from `video.mp4` once more.
4. **Publish** each passing video as soon as it is ready (don't wait for all 3):
   `python3 lib/publish.py <YYYY-MM-DD> stories/<id1> stories/<id2> …` (list ALL of that day's finished videos every
   time; it rebuilds the `media-<date>` branch). It prints the raw.githubusercontent URL of each video.
5. **Post with vidIQ** (YouTube only), one post per video, in slot order. vidIQ's free plan allows **3 YouTube
   uploads a day, resetting at midnight Pacific (3:00 a.m. ET)**: never publish before 3:00 a.m. ET.
   - `vidiq_video_upload(url=<raw URL>)` → uploadId.
   - `vidiq_social_post_draft_create`: media `[{type: video, id: uploadId}]`, text = description, publishAt
     `<date>T12:00:00-05:00` (−04:00 in summer), destination `{platform: YOUTUBE, platformAccountId:
     UClpkofpP9A3EC0yULK35oPg, title: youtube_title, privacyStatus: public, categoryId: 20, tags}`.
   - **Publishing needs the owner's yes on the drafts** (vidIQ requires it). Show all of the day's drafts in one
     message (title, time, link to the video) with one button to publish them all, then call
     `vidiq_social_post_publish(postId, revision)` for each once they say yes, and check `vidiq_social_post_status`.
     If YouTube asks for verification, give the owner the link and retry after they finish.
   - If a slot is less than 15 minutes away, use the next free slot instead.
6. **Record**: add each story to `ops/history.json` (id, premise, posted slot, vidiq_post_id, YouTube link), commit the story
   sources + `ops/` to `main` and push. Rendered files are gitignored (they live on the media branches).
7. **Finish** with a short report: what was scheduled when, anything skipped and why, ElevenLabs chars left this month.

If something blocks the run (ElevenLabs error, vidIQ error, push refused), post what you have, and say exactly
what failed in the final report. Never post a video that failed `check` or that you haven't looked at.

## Characters: the reference channels' level of detail (owner's rule)

The owner compared our characters with @ItsBaseplate / @Gneef and found ours sloppy. Their characters are dressed for
their role: a striped sweater, an orange hoodie, a baker's apron, a mailman's cap, a referee jersey with a whistle, a
logo cap, a wedding dress and tiara, a suit, pyjamas. Never use a plain `person()` with only flat colours again.
- Build every character with `lib/wardrobe.py` `dressed(...)`: a top (`tshirt`, `longsleeve`, `hoodie`, `jacket`,
  `buttoned`, `overalls`, `dress_top`) with a graphic (`logo_*`), a bottom (`jeans`, `shorts`, `track_pants`, `slacks`),
  shoes (`sneakers`, `boots`, `dress_shoes`), a real hairstyle (`ponytail`, `pigtails`, `bun`, `curly`, `afro`,
  `hair_spiky`, `hair_side_part`, `long_hair`, `buzz`, `bald_ring`) or a hat (`cap_hat`, `beanie`, `helmet`, `top_hat`),
  and 1–3 extras (`glasses`, `sunglasses`, `headphones`, `watch`, `backpack`, `scarf`, `necklace`, `apron`, `badge`,
  `bow`, `belt`, `mustache`, `beard`). Dress each one for their job or personality, and vary skin, hair and colours
  across the cast so no two look alike.
- **No flickering hands or clothes.** `storykit.save` runs `unfight()`, which nudges any clothing block that shares a surface with the body or another piece (a watch on a cuff, skin hands on a sleeve) so it never z-fights. Never bypass it.
- **Backgrounds must look finished (owner, 2026-12-13: "the background looks very sloppy").** No bare boxes: houses get trim, framed windows with shutters, flower boxes, a door lamp, a chimney; yards get hedges, flower beds, mailboxes, lamps (off the camera side). Prefer SmoothPlastic walls over muddy WoodPlanks. See `nice_house()` in `stories/2026-12-13-pink-houses/map.py`.
- **No flickering scenery (z-fighting).** Two surfaces in the same plane flicker (door on a frame, window on a wall, overlapping grass patches, a slab on the ground). Layer every add-on at least 0.03 studs apart (frame 0.04-0.16, door 0.19-0.31, panels 0.34+), lift foundations/paths off the grass, and give each grass patch its own height. After `story`, scan `map.json` for same-facing coplanar overlaps (see the scan in the 2026-12-13 session) and fix every hit.
- **Held props sit IN the hand** (hand end is arm-local y ≈ -1.0; put a held object's centre at y ≈ -1.1 to -1.25 so the fist overlaps it). A prop at y -1.45 floats below the hand.
- **Never put two held items in one hand** (two cones in one fist "looks cursed"). One item per hand, at most.
- Nothing may cover the face decal's eyes or mouth (beards go under the mouth, mustaches above it).
- Before any video: `python3 scripts/lineup.py stories/<id> <time>` renders the whole cast front/back/face on a
  baseplate (`lineup/closeups.jpg`). Look at it and fix anything that floats, clips or covers a face.

## Story logic: the video must make sense frame by frame (owner's rule)

The owner watches every second and asks "why is that happening?". Things they caught that must never happen again:
- **Nobody walks or runs in place.** Use `walk` only while the character actually moves (the engine now plays a
  non-moving `walk` as standing, but design for it anyway). Crowds that "leave" must really travel.
- **Frozen means frozen.** If the story says people froze / are statues / are asleep, give their key `frz=True`
  (`K(t, p, yaw, pose, face, frz=True)`): the pose is held exactly, no swaying, flapping, bobbing or blinking.
  Looping poses (`wave`, `waveHigh`, `stumble`, `laugh`, `talk`, `idle` sway) on a "frozen" person contradict the
  narration. Everyone the narration says is frozen is frozen in EVERY shot until the story unfreezes them.
- **Do what the words say.** Mid-bite = mouth at the food; mid-jump = in the air; "halfway off his bike" = tilted
  off the bike and held there. Read each sentence and check the shot shows exactly that.
- **People who talk to each other face each other** (owner: "why is he looking away… makes 0 sense"). Facing vector = (-sin yaw, -cos yaw): someone on the LEFT (−X) of a partner faces them at yaw 200–235; someone on the RIGHT (+X) at yaw 125–160 (3/4 to the camera). Check every two-person shot in the stills for this.
- **Climb facing the ladder/wall** (QA fails a climber facing away). Routes go AROUND buildings, benches and people:
  QA now checks the full arm span (2 studs each side), not just the body.
- **Prop hand-offs are instant and single.** When someone takes an object, the original disappears at that frame
  (hide its `move` group at the same time); never two copies on screen.
- **Holding something up** uses the static `raiseRight` pose, never a flapping wave with a prop in the hand.
- Handheld camera shake stays tiny (≤ 0.006) whenever the scene is supposed to be still.
- After `check`, watch the video as a viewer would: pull 3 frames per shot (start, middle, end) and ask for each
  character "does what they are doing match the narration right now?". If not, fix it before posting.

## QA checklist for the contact sheet (the mistakes that actually happened)

The owner's #1 complaint: **characters walking into each other and props glitching into things.** Design against it:
- **Nothing may ever look glitched (owner, 2026-12-13, repeated): no character inside another, no arm inside another arm or body, no prop through a person.** When two people share a shot, ZOOM THE CAMERA OUT (fov 58-62, distance 15-20) instead of pushing them together. Check every two-person still for touching arms before rendering.
- **Spacing (owner, repeated many times): arms must never touch another character.** QA needs 2.2 x (scale a + scale b) studs between any two people (4.4 for two adults). Spread people out and pull the camera back rather than squeeze them together.
- Give every walking character its own lane (separate x or z).
  Keep moving characters few; freeze/idle poses are safer. Exits and entrances are instant cuts (storykit does this
  for parked characters automatically). Never let a path cross a bench, lamp, mailbox, flower bed or another person.
- Props in a hand held forward (holdTray, holdPaper): arm-local −Z is UP, −Y is along the arm (hand ≈ y −1.0).
- Signs must not touch posts, doors or lamps. Thin poles near the camera ruin shots: keep lamps off the camera side.
- Anything that should only appear later (a sign, a prize) goes in a `move` group that is hidden until then.
- Faces: 49 expressions in `lib/faces.py` (see `node scripts/face_sheet.mjs`). Use a wide range in every video:
  smile neutral happy laugh nervous smug shocked angry sad determined tired crumbs grin smirk wink cheeky suspicious
  confused scared crying sobbing furious disgusted bored sleepy sleeping love starstruck dizzy evil blush shy proud
  cool nerd amazed whistle worried awkward annoyed skeptical sick hungry yelling relieved mischievous dead gasp sneeze.
- Markup inside hyphenated words breaks captions: write `~MID-JUMP~`, not `Mid-~JUMP~`.

- **Camera between characters / inside geometry.** The camera must not sit behind someone's head, inside a house,
  or in a crowd's walking path. Crowds: shoot from the side or from the front, not from behind.
- **Facing the wrong way.** yaw 0 faces −Z, 180 faces +Z, −90 faces +X, 90 faces −X.
  A character must face the camera (or 3/4) when they talk or react.
- **Screen left/right.** Looking toward +Z, screen-right is −X. Looking toward −Z, screen-right is +X.
- **Half out of frame.** Portrait frames are narrow: at distance d with fov F, the visible width ≈ 2·d·tan(F/2)·0.56.
- **Captions sit at ~66 % of the frame height.** Keep faces, signs and the key object above or below that band.
- **Props in front of faces** (trays, pies, signs held in hands).
- **Too dark.** Custom light presets: keep `ambient` ≥ ~140 per channel, or the frame goes black.
- **Word lookups.** Use `st.t("word", n)` (exact word) or `st.wi(index)`. `st.at()` matches substrings
  ("so" hits "someone", "and" hits "Grandma") and shot times then go backwards.
- Every beat has a shot; cuts every 0.8–2.5 s; a `kick` on each marked keyword; SFX on the key moments.

## Map helpers (2026-12-15)

`lib/mapfx.py` (`from mapfx import *` after `from kit import *`): `smooth`/`shown` move groups, `wag`, `bubble` (speech
bubble, any `yaw`, tail side), `seg` (rod between two points), `poof` (cloud burst scale group), `nice_house`, `yard`.
Every group id with parts needs a GROUPS spec (`shown(gid, 0)` for static) or the renderer crashes. Light presets may set
`stars: True` (night/space skies). Inside a vehicle the camera often looks +Z: screen-left is then +X.

## Layout

- `lib/`: `voice.py` (ElevenLabs), `kit.py` (map builders), `storykit.py` (cast / poses / faces / shots), `sound.py`
  (SFX + music + mix), `build.py` (all build steps + check), `publish.py` (media branch), `studio_export.py` (Roblox
  Studio place; not needed for daily runs).
- `preview/`: the three.js renderer that draws the Roblox look headless (Playwright + SwiftShader → ffmpeg).
- `studio/`: Luau implementation of the same engine for Roblox Studio (Rojo).
- `stories/<id>/`: one folder per video. `ops/`: config, ElevenLabs ledger, history, media manifests.

## Secrets

The ElevenLabs key is injected by the environment's network proxy for `api.elevenlabs.io` (header `xi-api-key`);
send the placeholder `proxy-injected`. Never write a key into the repo, a commit, or a log. The repo is public.
