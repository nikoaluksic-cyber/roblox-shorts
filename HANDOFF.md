# Handoff: cloud session → Claude Code session on the owner's PC (2026-12-14, evening ET)

Read `CLAUDE.md` first (all of the owner's rules live there). This note covers what the owner asked for tonight
that is not finished, so a session running on the owner's own PC can carry on.

## Why there is a new session
The owner wants the videos **built and filmed in Roblox Studio** for better quality. The cloud session could not
reach the PC (Remote Control showed no shared folders even with sharing on), so the work moves to a Claude Code
session that runs on the PC, in the folder `DocumentsRobloxShorts` in the owner's user folder.

## What the owner asked for (2026-12-14), in their words where it matters
1. **Roblox Studio**: "start using my Roblox Studio so that you can build out the town in Roblox Studio and then
   film the video in that Roblox Studio so everything has better quality."
2. **Scripts must be outrageous**: "fire whoever is making the scripts" — the first comment on the new channel was
   "This is the worst in this town video I've seen." Scripts must be "just so crazy that you just need to watch… why
   would you ever think to create this type of script?"
3. **Voice**: same voice (ElevenLabs Adam), but as fast as the reference Short
   https://www.youtube.com/shorts/ZRAa23L3b2c ("exactly the same as this").
4. **Background sound**: the owner said they will send a reference for the background music. Not received yet.
5. **Take as much time as needed on every step.** Run a **test video first** (do not post it).
6. **3 videos a day** at 12:00, 15:00, 18:00 ET (already in CLAUDE.md and `ops/config.json`).
7. **Post to the Townlore channel (@townlorehq)** (CLAUDE.md rule 7). Metricool brand 8786808 still points at
   Brickside until the owner reconnects YouTube at https://app.metricool.com/brands/connections?blogId=8786808

## The reference Short (studied with vidIQ)
"In this town, every word belongs to someone": first-person narrator, absurd world logic with very specific images
(mayor on a golden toilet, best friend crushed under his own gold chain, a rich goldfish), the narrator is the
underdog (got the word nobody wanted: "hush"), a running audio gag (the crowd chanting "hush hush hush"), an
unexpected turn (a kid training basketball chants it), the whole town flips, and a callback ending. 68 s, about
4.0 words/s, virtually no dead air, cuts every 1–2.5 s, white captions with a black outline, a bouncy comedy-trap
beat (~120–125 bpm, synth lead, 808, light snare) about 12 dB under the voice, coin-ding SFX.

## Done (all pushed to main)
- `lib/voice.py`: keeps the raw TTS + alignment (`tts.json`, `narration_raw.mp3`) so the speed can be changed for
  free with `python3 lib/voice.py stories/<id> --retime`. `meta.json` may set `speed_factor` and `max_pause`
  (seconds; trims silences). Test story uses **1.5x + max_pause 0.16 = 4.2 words/s** (old videos: 3.2–3.7).
  The parser now handles markers inside quotes (`"*T-REX*!"`). Script limit raised to 1100 chars.
- `lib/sound.py`: `"music": "trap"` in `meta.json` gives a comedy-trap bed (~124 bpm, 808, claps, hat rolls,
  bouncy lead), ~11 dB under the voice. Replace or retune it once the owner's background reference arrives.
- `preview/engine.js`: new group type `wag` (swing about a pivot: `base`, `axis`, `amp`, `freq`, `track`, `on`)
  and poses `dogStand`, `dogDrink`, `dogWalk` (a person on all fours like a dog). Not yet tested in a render.
- `stories/test-dog-names/`: script, meta, `ideas.md` (12 premises considered). Voiced (35.8 s).

## The test video: "In this town, whatever you name your dog… it becomes" (not built yet)
Script: `stories/test-dog-names/script.txt`. Word timings: `words.json` (needs the voice files; re-voice on the PC
with `python3 lib/build.py voice stories/test-dog-names` if they are missing, ~870 characters).
Shot plan (word index → time):
- 0–9 (0–2.4 s): girl holds up a puppy, bubble "CUPCAKE!", POOF at BECOMES → a cupcake with dog ears and a wagging tail.
- 10–20 (2.4–4.7): the mayor (suit, top hat) names his dog TIGER → POOF → walks a tiger on a leash.
- 21–37 (4.7–8.2): best friend in a yellow sports car with dog ears, tongue and a wagging tail; drives to school;
  it lifts a back wheel at a hydrant.
- 38–49 (8.2–11.4): grandma on her porch calls "GRANDPA!" → grandpa on all fours with a collar fetches her
  slipper in his mouth.
- 50–61 (11.4–14.2): rule sign "NEVER LET A 5-YEAR-OLD NAME THE DOG!" (mayor pointing at it).
- 62–76 (14.2–17.1): kitchen: little brother Benny (small) gets a puppy, holds it up, yells "T-REX!".
- 77–85 (17.1–19.8): BOOM, a T-Rex fills the kitchen; outside, its head bursts through the roof (debris).
- 86–102 (19.8–23.4): it sits on the mayor's limo (flattened into a giant skateboard the mayor rides away on);
  it chews the sports car like a bone.
- 103–109 (23.4–25.0): grandma alone; grandpa peeks out from under the porch.
- 110–119 (25.0–28.4): narrator yells "RENAME him! Something SMALL!"; Benny thinks… "MOUNTAIN!"
- 120–129 (28.4–30.5): POOF, a mountain on Main Street with a face, ears, a collar and a huge wagging tail.
- 130–133 (30.5–32.5): "SMALLER!" … Benny: "…MOM?" POOF.
- 134–150 (32.5–36.4): two identical moms (one on all fours with a collar); one cooks dinner; the other drinks
  out of the toilet… with grandpa.
Owner rules to watch: nobody inside anybody (spacing 2.2×(scale a + scale b), zoom out instead), people face who
they talk to, held props in the hand, one item per hand, no z-fighting, detailed backgrounds, nothing covers a face.

## Roblox Studio plan (the main job for the PC session)
1. Clone this repo into the PC folder; install Rojo; `rojo serve studio/default.project.json`.
2. Owner installs the Rojo plugin in Studio (Toolbox → Plugins → "Rojo") and clicks Connect.
3. `studio/` already has a Luau version of the engine (map, characters, `Cinematic.client.luau` camera, Future
   lighting); `lib/studio_export.py` exports a story's map. Extend it so a full story (cast, tracks, shots, groups,
   the new `wag` groups and dog poses) plays back in Studio.
4. Filming: record the Studio viewport at 1080×1920 (e.g. OBS) while the cinematic plays, then mux with
   `final_mix.wav` and captions. The PC must stay awake for the 1 a.m. runs.
5. Show the owner the test video before anything is posted.

## Still true
- The 1 a.m. daily run (scheduled task "Roblox Shorts: daily 3 videos") is bound to the **cloud** session, so it
  still renders with the three.js renderer there. Change that only when the owner says the Studio route works.
- Never touch the other project's Metricool posts (category FILM_ANIMATION, tag `townlore`).
- The ElevenLabs key is injected by a network proxy in the cloud environment only. On the PC there is no proxy:
  ask the owner how they want to provide the key, and never write it into the repo (the repo is public).
