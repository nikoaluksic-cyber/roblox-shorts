"""Narration: stories/<id>/script.txt -> ElevenLabs (Adam) -> narration.mp3 at the configured speed (1.4x) + words.json (word timings for captions).

Script markup (one story per file, plain sentences):
    *WORD*  yellow caption     ~WORD~  red caption     ^WORD^  cyan caption
    A marked phrase can span words: *SHOT UP*   (it becomes one caption unit)
The API key is injected by the session's network proxy for api.elevenlabs.io (never stored in the repo).
Every request is logged in ops/elevenlabs_usage.json so a month can't overspend the plan.
"""
import base64, datetime, hashlib, json, os, subprocess, sys, urllib.request, urllib.error

LIB = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(LIB)
CFG = json.load(open(os.path.join(REPO, "ops", "config.json")))
LEDGER = os.path.join(REPO, "ops", "elevenlabs_usage.json")
MARKS = {"*": "*", "~": "!", "^": "^"}  # script marker -> caption marker used by storykit.styled()


def parse_script(text):
    """-> (plain text sent to TTS, units [(display_with_marker, [token indices])], tokens)"""
    raw = text.split()
    tokens, units = [], []
    open_mark, group = None, []
    for tok in raw:
        t = tok
        start = t[0] in MARKS and open_mark is None and len(t) > 1
        if start:
            open_mark = t[0]
            t = t[1:]
        # closing marker can sit before trailing punctuation: *TRUTH*, -> TRUTH,
        close = False
        if open_mark:
            stripped = t.rstrip(".,!?;:")
            if stripped.endswith(open_mark):
                close = True
                t = stripped[:-1] + t[len(stripped):]
        tokens.append(t)
        if open_mark:
            group.append(len(tokens) - 1)
            if close:
                disp = " ".join(tokens[i] for i in group)
                m = MARKS[open_mark]
                units.append((m + disp + m, list(group)))
                open_mark, group = None, []
        else:
            units.append((t, [len(tokens) - 1]))
    if open_mark:
        raise ValueError(f"unclosed marker {open_mark} in script")
    return " ".join(tokens), units, tokens


def usage_this_month():
    led = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
    return led, led.get(datetime.date.today().strftime("%Y-%m"), 0)


def tts(plain):
    v = CFG["voice"]
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{v['voice_id']}/with-timestamps?output_format=mp3_44100_192"
    body = json.dumps({"text": plain, "model_id": v["model_id"],
                       "voice_settings": {"stability": v["stability"], "similarity_boost": v["similarity_boost"]}}).encode()
    # the proxy replaces this placeholder with the real key
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "xi-api-key": "proxy-injected"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise SystemExit(f"ElevenLabs error {e.code}: {e.read()[:500]!r}")


def make(story_dir, force=False):
    story_dir = os.path.abspath(story_dir)
    text = open(os.path.join(story_dir, "script.txt")).read().strip()
    plain, units, tokens = parse_script(text)
    lim = CFG["elevenlabs"]
    if not (lim["min_script_chars"] <= len(plain) <= lim["max_script_chars"]):
        raise SystemExit(f"script is {len(plain)} chars; must be {lim['min_script_chars']}-{lim['max_script_chars']}")
    h = hashlib.sha1((plain + json.dumps(CFG["voice"], sort_keys=True)).encode()).hexdigest()[:12]
    wpath = os.path.join(story_dir, "words.json")
    if not force and os.path.exists(wpath) and json.load(open(wpath)).get("hash") == h:
        print("narration up to date (no credits spent)")
        return
    led, used = usage_this_month()
    if used + len(plain) > lim["monthly_character_limit"]:
        raise SystemExit(f"monthly ElevenLabs budget would be exceeded ({used} used + {len(plain)})")

    # marked keywords are written in CAPS for the captions; send them in lowercase so Adam doesn't shout them
    marked = {i for disp, idx in units if disp[0] in "*!^" for i in idx}
    spoken = " ".join(t.lower() if i in marked and t.upper() == t and any(c.isalpha() for c in t) else t
                      for i, t in enumerate(tokens))
    res = tts(spoken)
    month = datetime.date.today().strftime("%Y-%m")
    led[month] = led.get(month, 0) + len(plain)
    json.dump(led, open(LEDGER, "w"), indent=1)

    raw_mp3 = os.path.join(story_dir, "narration_raw.mp3")
    open(raw_mp3, "wb").write(base64.b64decode(res["audio_base64"]))
    al = res.get("alignment") or res["normalized_alignment"]
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    if "".join(chars) != spoken:
        raise SystemExit("alignment text does not match the script (unexpected); inspect the response")
    # token char spans
    spans, pos = [], 0
    for tok in tokens:
        spans.append((pos, pos + len(tok)))
        pos += len(tok) + 1
    f = CFG["voice"]["speed_factor"]
    mp = os.path.join(story_dir, "meta.json")
    if os.path.exists(mp):                      # per-video override, e.g. "speed_factor": 1.4
        f = json.load(open(mp)).get("speed_factor", f)
    words = []
    for disp, idx in units:
        a = spans[idx[0]][0]
        b = spans[idx[-1]][1]
        core_end = b
        while core_end - 1 > a and plain[core_end - 1] in ".,!?;:'\"":
            core_end -= 1
        words.append([disp, round(st[a] / f, 3), round(en[core_end - 1] / f, 3)])
    out_mp3 = os.path.join(story_dir, "narration.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw_mp3, "-af", f"atempo={f}", "-b:a", "192k", out_mp3], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out_mp3],
                               capture_output=True, text=True, check=True).stdout)
    json.dump({"hash": h, "duration": round(dur, 3), "chars": len(plain), "words": words}, open(wpath, "w"), indent=1)
    print(f"narration {dur:.2f}s, {len(words)} caption units, {len(plain)} chars (month total {led[month]})")


if __name__ == "__main__":
    make(sys.argv[1], force="--force" in sys.argv)
