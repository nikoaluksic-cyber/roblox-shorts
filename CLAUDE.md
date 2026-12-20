# Roblox "In This Town…" Shorts: daily factory

> **Open work (2026-12-14):** read `HANDOFF.md` (Roblox Studio move, outrageous scripts, faster voice, test video).

This repo makes **3 new YouTube Shorts every day**, fully automatically, and schedules them through Metricool.
The channel owner does not review anything, so every video you post must already be good. **Quality beats quantity**:
if a video can't reach the bar, post 2. (Owner, 2026-12-14: "switch to 3 a day": fewer, better videos;
use the extra time per video for better scripts, more shots and a slower review.)

## The owner's rules (non-negotiable)

1. **Style**: copy @ItsBaseplate / @Gneef. Roblox R6 blocky characters, smooth-plastic suburb, fast cuts every 1–2 s,
   camera punch-ins ("kicks") on keywords, 1–2 word pop-in captions. **Captions are ALWAYS white text with a black
   outline: never a coloured word** (`build_captions` enforces it). Use
   `stories/2026-12-13-truth-trees` (the owner approved it: "the quality looks great") and
   `stories/2026-12-14-thank-you-houses` as the quality reference.
2. **Voice**: always ElevenLabs "Adam – Dominant, Firm" (`ops/config.json`), **sped up to match the owner's reference Short** (2026-12-14): put `"speed_factor": 1.5, "max_pause": 0.16, "music": "trap"` in every `meta.json`. `lib/voice.py` does both (older stories used 1.4x).
3. **Background music under the voice in every video.** The owner specifically loves it. `lib/sound.py` makes a new
   seeded loop per story. Never turn it off.
4. **No sound may ever be louder than the narrator.** SFX/music stay ≥ 8 dB under the voice (the mixer enforces it,
   `check` verifies it). Never weaken this.
5. **Format: 1080×1920 vertical (9:16)**, so the same file works on YouTube Shorts, TikTok and Instagram Reels.
   (The owner said "1920x1080"; they mean full-HD *vertical*. `check` fails anything else.)
6. Post times: **12:00, 15:00, 18:00 America/New_York** (3 a day since 2026-12-15), public, not made for kids.
7. **Channel: Brickside (@Bricksidehq, `UClpkofpP9A3EC0yULK35oPg`)** (owner, 2026-12-16: "just keep it only on
   Brickside from now on"; this replaces the 2026-12-14 Townlore switch). Metricool brand `8786808` is connected to
   Brickside: that is correct, schedule normally and do NOT flag it in the report. Only if `getBrandSettings` ever shows
   a different YouTube id, still schedule, but say so first in the report.
   The other project's Townlore posts share the Metricool brand: never touch them, and if one is scheduled within 1 h
   of a slot, move ours 30–60 min away from it.

## Daily run (fired at 1:00 a.m. ET by a scheduled task)

```bash
bash scripts/setup.sh
```

1. **Budget.** Check the real usage first:
   `curl -s -H "xi-api-key: proxy-injected" https://api.elevenlabs.io/v1/user/subscription` (`character_count` /
   `character_limit`; the limit resets monthly). Also read `ops/elevenlabs_usage.json` (local ledger, fallback). Month limit 130,000 chars; 3 scripts × ≤750 chars a day fits easily.
   `voice.py` refuses to go over. Never re-voice a script that already has `narration.mp3` (it is hash-cached anyway).
1b. **Did the last posts actually go up? (owner, 2026-12-19: "You didn't tell me the videos were not posting").**
   Call Metricool `getScheduledPosts` for the previous 2 days and read each of our posts' `providers[].status`.
   Every post that is not `PUBLISHED` (ERROR, still PENDING after its time) goes FIRST in the report, with its
   `detailedStatus`, and in `ops/history.json`. If the error is the Metricool account limit, say so in the first line:
   new posts will fail too. After scheduling during a run, check again once each post's time has passed. Never report a
   video as posted because it was scheduled.
2. **How many to make.** Today's date is `TZ=America/New_York date +%F`. Call Metricool `getScheduledPosts` for today
   (00:00–23:59 ET). A slot counts as taken only by a **non-draft post of this pipeline** (YouTube title contains
   `#roblox`, category GAMING). The same Metricool brand also holds posts from another, unrelated "In this town" animation
   project (category FILM_ANIMATION, tags `townlore`): never edit, delete or count those. Make only as many videos as there are free slots, and also finish and schedule any story in
   `stories/` dated today that `ops/history.json` shows as not yet scheduled.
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
   - Short words, quoted one-liners, sound words (BOOM, SPLASH); 25–40 s when voiced (meta speed_factor 1.5); nothing a kid wouldn't get.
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
   - `script.txt`: 450–750 characters, starts "In this town,". Markup `*word*` / `~word~` / `^word^` marks a keyword
     (it gets its own caption beat and a camera kick; it is NOT coloured: captions are always white).
     Mark 1–2 words per sentence; write marked words in CAPS (they are spoken in lower case so Adam doesn't shout).
     Short sentences. A hook in the first 2 seconds. Under 45 s after speed-up (≈ 700 chars ≈ 35 s).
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
5. **Schedule** with Metricool `createScheduledPost` (blogId `8786808`), one post per video, in slot order:
   ```json
   {"autoPublish": true, "draft": false, "descendants": [], "firstCommentText": "", "hasNotReadNotes": false,
    "shortener": false, "mediaAltText": [], "media": ["<raw URL>"], "providers": [{"network": "youtube"}],
    "publicationDate": {"dateTime": "<YYYY-MM-DD>T12:00:00", "timezone": "America/New_York"},
    "text": "<description>",
    "youtubeData": {"title": "<youtube_title>", "type": "short", "privacy": "public", "tags": [...],
                    "category": "GAMING", "madeForKids": false}}
   ```
   `date` param: same time with the ET offset (`-05:00` in winter, `-04:00` in summer). Before scheduling, call
   `getScheduledPosts` for the day so you never double-book a slot (a re-run must not post twice).
   If a slot is less than 15 minutes away, use the next free slot instead.
6. **Record**: add each story to `ops/history.json` (id, premise, posted slot, metricool post id), commit the story
   sources + `ops/` to `main` and push. Rendered files are gitignored (they live on the media branches).
7. **Finish** with a short report: what was scheduled when, anything skipped and why, ElevenLabs chars left this month.

If something blocks the run (ElevenLabs error, Metricool error, push refused), schedule what you have, and say exactly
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
