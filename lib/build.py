"""One entry point for making a video.  Run from the repo root.

  python3 lib/build.py voice  stories/<id>          script.txt -> narration.mp3 + words.json (spends ElevenLabs credits once)
  python3 lib/build.py story  stories/<id>          story.py -> story.json, then map.py -> map.json
  python3 lib/build.py stills stories/<id> 1.2,5,9  PNG stills -> <dir>/stills/ (fast visual checks)
  python3 lib/build.py sheet  stories/<id>          contact sheet of the whole timeline (every 0.7 s) -> <dir>/sheet.jpg
  python3 lib/build.py render stories/<id>          full 30 fps render -> <dir>/video_silent.mp4 (~20 s of wall time per video second)
  python3 lib/build.py mix    stories/<id>          SFX + music + narration -> <dir>/video.mp4
  python3 lib/build.py check  stories/<id>          automatic QA on video.mp4 (loudness, length, blank frames) -> <dir>/check.json
  python3 lib/build.py all    stories/<id>          story + render + mix + check (voice must exist)
"""
import json, os, subprocess, sys, math

LIB = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(LIB)
CFG = json.load(open(os.path.join(REPO, "ops", "config.json")))
RENDER = os.path.join(REPO, "preview", "render.mjs")


def run(*cmd, cwd=None, **kw):
    print("$", " ".join(cmd), flush=True)
    return subprocess.run(cmd, cwd=cwd or REPO, check=True, **kw)


def ffprobe_dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True, check=True).stdout)


def story(d):
    run(sys.executable, "story.py", cwd=d)
    run(sys.executable, "map.py", cwd=d)
    r = subprocess.run([sys.executable, os.path.join(LIB, "qa.py"), d])
    if r.returncode:
        print("Fix every QA problem above (move characters/props/camera), or add a justified qa_ok window in story.py.")
        sys.exit(1)


def stills(d, times):
    out = os.path.join(d, "stills")
    os.makedirs(out, exist_ok=True)
    run("node", RENDER, "--story", d, "--stills", times, out)
    print("stills in", out)


def sheet(d, step=0.7, cols=8):
    s = json.load(open(os.path.join(d, "story.json")))
    times = [round(i * step + 0.2, 2) for i in range(int((s["duration"] - 0.3) / step) + 1)]
    out = os.path.join(d, "stills")
    os.makedirs(out, exist_ok=True)
    run("node", RENDER, "--story", d, "--stills", ",".join(str(t) for t in times), out)
    from PIL import Image, ImageDraw
    w, h = 180, 320
    rows = math.ceil(len(times) / cols)
    img = Image.new("RGB", (cols * w, rows * h), (0, 0, 0))
    dr = ImageDraw.Draw(img)
    for i, t in enumerate(times):
        im = Image.open(os.path.join(out, f"t{t:.2f}.jpg")).resize((w, h))
        x, y = (i % cols) * w, (i // cols) * h
        img.paste(im, (x, y))
        dr.rectangle([x, y, x + 44, y + 16], fill=(0, 0, 0))
        dr.text((x + 3, y + 2), f"{t:.1f}", fill=(255, 255, 0))
    p = os.path.join(d, "sheet.jpg")
    img.save(p, quality=85)
    print("contact sheet:", p)


def render(d):
    run("node", RENDER, "--story", d, os.path.join(d, "video_silent.mp4"), "30")


def mix(d):
    run(sys.executable, os.path.join(LIB, "sound.py"), d)
    run("ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(d, "video_silent.mp4"), "-i", os.path.join(d, "final_mix.wav"),
        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        os.path.join(d, "video.mp4"))


def check(d):
    import numpy as np
    s = json.load(open(os.path.join(d, "story.json")))
    v = os.path.join(d, "video.mp4")
    problems = []
    sys.path.insert(0, LIB)
    import qa
    problems += ["QA " + p for p in qa.run(d)]
    dur = ffprobe_dur(v)
    if abs(dur - s["duration"]) > 0.2:
        problems.append(f"video is {dur:.2f}s, story says {s['duration']}")
    wh = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", v],
                        capture_output=True, text=True).stdout.strip()
    if wh != "1080,1920":
        problems.append(f"video is {wh}, must be 1080x1920 (vertical 9:16 for Shorts / TikTok / Reels)")
    if dur > 60:
        problems.append("longer than 60 s - YouTube would not treat it as a Short")
    # loudness
    lo = subprocess.run(["ffmpeg", "-i", v, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(lo.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
    if not -15.5 <= I <= -12.5:
        problems.append(f"integrated loudness {I} LUFS (want about -14)")

    def load(f):
        return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                                            capture_output=True).stdout, np.float32).astype(float)
    voice, bed = load(os.path.join(d, "narration.mp3")), load(os.path.join(d, "sfx_music.wav"))
    win = 4000
    vr = [np.sqrt(np.mean(voice[i:i + win] ** 2)) for i in range(0, len(voice) - win, win)]
    ref = 20 * np.log10(np.sqrt(np.mean(np.array([x for x in vr if x > max(vr) * 0.1]) ** 2)))
    loud = []
    for i in range(0, len(bed) - win, win):
        b = 20 * np.log10(np.sqrt(np.mean(bed[i:i + win] ** 2)) + 1e-9)
        if b > ref - CFG["loudness"]["bed_headroom_db"] + 2:
            loud.append(round(i / 8000, 1))
    if loud:
        problems.append(f"SFX/music too close to the narrator at {loud[:6]} s")
    # blank / broken frames (camera inside a part shows one flat colour)
    flat = []
    for t in np.arange(0.3, dur - 0.2, 0.5):
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", v, "-frames:v", "1", "-vf", "scale=54:96",
                              "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
        a = np.frombuffer(raw, np.uint8)
        if a.size and a.std() < 6:
            flat.append(round(float(t), 1))
    if flat:
        problems.append(f"flat/blank frames at {flat[:8]} s")
    res = {"duration": round(dur, 2), "lufs": I, "voice_ref_db": round(float(ref), 1), "problems": problems, "pass": not problems}
    json.dump(res, open(os.path.join(d, "check.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
    print("CHECK", "PASS" if not problems else "FAIL")
    return res


if __name__ == "__main__":
    cmd, d = sys.argv[1], os.path.abspath(sys.argv[2])
    if cmd == "voice":
        sys.path.insert(0, LIB)
        import voice
        voice.make(d, force="--force" in sys.argv)
    elif cmd == "story":
        story(d)
    elif cmd == "stills":
        stills(d, sys.argv[3])
    elif cmd == "sheet":
        sheet(d)
    elif cmd == "render":
        render(d)
    elif cmd == "mix":
        mix(d)
    elif cmd == "check":
        sys.exit(0 if check(d)["pass"] else 1)
    elif cmd == "all":
        story(d)
        render(d)
        mix(d)
        sys.exit(0 if check(d)["pass"] else 1)
    else:
        print(__doc__)
