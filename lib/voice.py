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
    """-> (plain text sent to TTS, units [(display_with_marker, [token indices])], tokens)
    A marker may sit inside quotes/ellipses: "*T-REX*!"  "...*MOM*?"  *SMALL*!"  all work."""
    import re
    raw = text.split()
    tokens, units = [], []
    open_mark, group = None, []
    for tok in raw:
        m = re.match(r'^([\"\'.\u2026(]*)(.*?)([.,!?;:\"\'\u2026)]*)$', tok)
        pre, core, post = m.groups()
        if not core:                       # pure punctuation token
            pre, core, post = "", tok, ""
        start = core[:1] in MARKS and open_mark is None and len(core) > 1
        if start:
            open_mark = core[0]
            core = core[1:]
        close = False
        if open_mark and core.endswith(open_mark):
            close = True
            core = core[:-1]
        elif open_mark and core.rstrip(".,!?;:").endswith(open_mark):   # *WORD.* style
            c2 = core.rstrip(".,!?;:")
            post = core[len(c2):] + post
            core = c2[:-1]
            close = True
        t = pre + core + post
        tokens.append(t)
        if open_mark:
            group.append(len(tokens) - 1)
            if close:
                disp = " ".join(tokens[i] for i in group)
                mk = MARKS[open_mark]
                units.append((mk + disp + mk, list(group)))
                open_mark, group = None, []
        else:
            units.append((t, [len(tokens) - 1]))
    if open_mark:
        raise ValueError(f"unclosed marker {open_mark} in script")
    if any(c in t for t in tokens for c in "*~^"):
        raise ValueError("a markup character was left in the spoken text: " + " ".join(t for t in tokens if any(c in t for c in "*~^")))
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
    if "".join(al["characters"]) != spoken:
        raise SystemExit("alignment text does not match the script (unexpected); inspect the response")
    json.dump({"hash": h, "spoken": spoken, "alignment": al}, open(os.path.join(story_dir, "tts.json"), "w"))
    finish(story_dir)


def finish(story_dir):
    """raw narration + alignment -> narration.mp3 + words.json (no API call; re-run freely to change the speed).
    meta.json may set "speed_factor" (atempo) and "max_pause" (longest silence kept between words, in output
    seconds; owner 2026-12-14: match the reference's no-dead-air pace)."""
    story_dir = os.path.abspath(story_dir)
    text = open(os.path.join(story_dir, "script.txt")).read().strip()
    plain, units, tokens = parse_script(text)
    tj = json.load(open(os.path.join(story_dir, "tts.json")))
    al, h = tj["alignment"], tj["hash"]
    st, en = al["character_start_times_seconds"], al["character_end_times_seconds"]
    spans, pos = [], 0
    for tok in tokens:
        spans.append((pos, pos + len(tok)))
        pos += len(tok) + 1
    f, max_pause = CFG["voice"]["speed_factor"], None
    mp = os.path.join(story_dir, "meta.json")
    if os.path.exists(mp):
        m = json.load(open(mp))
        f, max_pause = m.get("speed_factor", f), m.get("max_pause")
    raw = []                                     # caption units in raw-audio seconds
    for disp, idx in units:
        a, b = spans[idx[0]][0], spans[idx[-1]][1]
        core_end = b
        while core_end - 1 > a and plain[core_end - 1] in ".,!?;:'\"":
            core_end -= 1
        raw.append([disp, st[a], en[core_end - 1]])
    raw_mp3 = os.path.join(story_dir, "narration_raw.mp3")
    src = raw_mp3
    if max_pause is not None:
        # cut every silence longer than max_pause (output s) down to it; 8 ms crossfades, timings remapped
        SR = 44100
        pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", raw_mp3, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                             capture_output=True, check=True).stdout
        import array
        x = array.array("h", pcm)
        keep = max_pause * f                     # raw seconds kept per gap
        cuts = []                                # (raw start, raw end) removed
        lead = raw[0][1]
        if lead > 0.06:
            cuts.append((0.0, lead - 0.06))
        for i in range(len(raw) - 1):
            g0, g1 = raw[i][2], raw[i + 1][1]
            if g1 - g0 > keep + 0.02:
                tail = min(0.06, keep / 2)       # let the word's release ring a little
                cuts.append((g0 + tail, g1 - (keep - tail)))
        out, last, fade = array.array("h"), 0, int(0.008 * SR)
        for c0, c1 in cuts:
            i0, i1 = int(c0 * SR), int(c1 * SR)
            seg = x[last:i0]
            if len(out) >= fade and len(seg) >= fade:
                for k in range(fade):           # crossfade the join
                    w = k / fade
                    out[len(out) - fade + k] = int(out[len(out) - fade + k] * (1 - w) + seg[k] * w)
                seg = seg[fade:]
            out.extend(seg)
            last = i1
        out.extend(x[last:])
        def remap(t):
            removed = sum(min(t, c1) - c0 for c0, c1 in cuts if t > c0)
            return t - removed
        for u in raw:
            u[1], u[2] = remap(u[1]), remap(u[2])
        src = os.path.join(story_dir, "narration_tight.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", src],
                       input=out.tobytes(), check=True)
    words = [[d, round(a / f, 3), round(b / f, 3)] for d, a, b in raw]
    out_mp3 = os.path.join(story_dir, "narration.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", f"atempo={f}", "-b:a", "192k", out_mp3], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out_mp3],
                               capture_output=True, text=True, check=True).stdout)
    wpath = os.path.join(story_dir, "words.json")
    json.dump({"hash": h, "duration": round(dur, 3), "chars": len(plain), "speed_factor": f, "max_pause": max_pause,
               "words": words}, open(wpath, "w"), indent=1)
    n = len(words)
    print(f"narration {dur:.2f}s at {f}x, {n} caption units, {n / dur:.2f} units/s, {len(plain)} chars")


if __name__ == "__main__":
    if "--retime" in sys.argv:
        finish(sys.argv[1])
    else:
        make(sys.argv[1], force="--force" in sys.argv)
