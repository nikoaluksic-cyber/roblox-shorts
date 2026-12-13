"""Synthesise the SFX + a light music bed from story.json cues and mix them under the narration.

usage: python3 lib/sound.py stories/<id>
in:  <dir>/story.json (sfx cues), <dir>/narration.mp3
out: <dir>/sfx_music.wav (no voice) and <dir>/final_mix.wav (voice + sfx + music, -14 LUFS)
SFX cue names: whoosh pop hit boom (times) and rumble rise plane alarm slide ([start, end] ranges).
Loudness rule: the SFX/music bed always stays >= 8 dB under the narrator (cap_under_voice).
"""
import json, os, sys, zlib, subprocess, numpy as np

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'stories', '2026-12-13-truth-trees')
SR = 48000
story = json.load(open(os.path.join(ROOT, 'story.json')))
SEED = zlib.crc32(os.path.basename(ROOT).encode())
DUR = story['duration'] + 0.6
N = int(DUR * SR)
rng = np.random.default_rng(7)


def env(n, a, d, curve=3.0):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) * curve / max(d, 1e-4))
    return e


def lp(x, cutoff):
    # one-pole low-pass (cutoff may be an array)
    a = np.exp(-2 * np.pi * np.asarray(cutoff) / SR) * np.ones_like(x)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y


def bp_noise(n, f0, f1):
    """noise swept from f0 to f1 through a resonant band-pass (2-pole)."""
    x = rng.standard_normal(n)
    f = np.linspace(f0, f1, n)
    y = np.zeros(n)
    y1 = y2 = 0.0
    r = 0.985
    for i in range(n):
        w = 2 * np.pi * f[i] / SR
        yy = (1 - r) * x[i] + 2 * r * np.cos(w) * y1 - r * r * y2
        y2, y1 = y1, yy
        y[i] = yy
    return y / (np.max(np.abs(y)) + 1e-9)


def whoosh():
    n = int(0.32 * SR)
    t = np.arange(n) / n
    s = bp_noise(n, 500, 2600) * np.sin(np.pi * t) ** 1.6
    return 0.22 * s


def pop():
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    f = 380 + 900 * np.exp(-t * 40)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.05, 3)
    return 0.42 * s


def hit():
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(120 * np.exp(-t * 10) + 55) / SR) * env(n, 0.002, 0.12, 3)
    click = rng.standard_normal(n) * env(n, 0.001, 0.02, 3)
    return 0.55 * body + 0.18 * click


def ding():
    """church-bell strike: inharmonic partials with long decay"""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for f, a, d in ((523, 1.0, 1.2), (1046, 0.5, 0.9), (1308, 0.35, 0.7), (1568, 0.25, 0.5), (2090, 0.15, 0.35), (262, 0.4, 1.6)):
        out += a * np.sin(2 * np.pi * f * t) * np.exp(-t / d)
    return 0.32 * out * env(n, 0.002, 2.0, 1.5)


def boom():
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 2.5) + 32) / SR) * env(n, 0.004, 0.6, 3)
    crack = lp(rng.standard_normal(n), 1800) * env(n, 0.002, 0.18, 3) * 2.5
    return 0.75 * sub + 0.3 * crack


def rumble(n):
    t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 90) * 9
    x += 0.4 * np.sin(2 * np.pi * 41 * t)
    fade = np.minimum(1, t / 0.08) * np.minimum(1, (n / SR - t) / 0.5)
    return 0.2 * x * fade


def rise(n):
    t = np.arange(n) / SR
    T = n / SR
    f = 180 * (2 ** (2.6 * t / T))
    s = 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.25 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    s += 0.35 * bp_noise(n, 400, 5000)
    return 0.12 * s * (t / T) ** 1.5 * np.minimum(1, (T - t) / 0.05)


def plane(n):
    t = np.arange(n) / SR
    T = n / SR
    s = lp(rng.standard_normal(n), 600 + 900 * np.sin(np.pi * t / T)) * 6
    s += 0.15 * np.sin(2 * np.pi * 115 * t)
    return 0.07 * s * np.sin(np.pi * t / T) ** 1.2


def alarm(n):
    t = np.arange(n) / SR
    gate = ((t * 8) % 1) < 0.55
    s = np.sign(np.sin(2 * np.pi * 2100 * t)) * 0.5 + np.sin(2 * np.pi * 2100 * t) * 0.5
    return 0.07 * s * gate * np.minimum(1, (n / SR - t) / 0.03)


def slide(n):
    t = np.arange(n) / SR
    T = n / SR
    s = bp_noise(n, 900, 1500) * 0.6 + 0.25 * np.sin(2 * np.pi * np.cumsum(300 + 80 * t) / SR)
    return 0.12 * s * np.minimum(1, t / 0.1) * np.minimum(1, (T - t) / 0.2)


def place(buf, sig, t):
    i = int(t * SR)
    j = min(N, i + len(sig))
    if i < N:
        buf[i:j] += sig[: j - i]


def music():
    """Light, bouncy pizzicato/marimba loop (110 bpm) with soft bass, typical of these shorts."""
    PROGS = [
        [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 52, 55]), (55, [55, 59, 62])],   # Am F C G
        [(48, [48, 52, 55]), (55, [55, 59, 62]), (57, [57, 60, 64]), (53, [53, 57, 60])],   # C G Am F
        [(50, [50, 53, 57]), (55, [55, 59, 62]), (48, [48, 52, 55]), (57, [57, 61, 64])],   # Dm G C A
        [(52, [52, 55, 59]), (48, [48, 52, 55]), (55, [55, 59, 62]), (50, [50, 54, 57])],   # Em C G D
    ]
    MELS = [[0, 2, 1, 2, 0, 2, 1, 2], [0, 1, 2, 1, 0, 1, 2, 1], [2, 1, 0, 1, 2, 0, 1, 0], [0, 2, 0, 1, 0, 2, 0, 1]]
    if os.path.basename(ROOT) == '2026-12-13-truth-trees':
        bpm, prog, mel, shift = 110, PROGS[0], MELS[0], 0
    else:
        r = np.random.default_rng(SEED)
        bpm = int(r.integers(100, 124))
        prog, mel = PROGS[int(r.integers(len(PROGS)))], MELS[int(r.integers(len(MELS)))]
        shift = int(r.integers(-2, 3))
    beat = 60 / bpm
    out = np.zeros(N)
    prog = [(root + shift, [n + shift for n in ch]) for root, ch in prog]
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)

    def pluck(f, dur, amp):
        n = int(dur * SR)
        t = np.arange(n) / SR
        return amp * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 9)

    def bass(f, dur, amp):
        n = int(dur * SR)
        t = np.arange(n) / SR
        return amp * np.sin(2 * np.pi * f * t) * np.minimum(1, t / 0.01) * np.exp(-t * 2.5)

    bar = 0
    t = 0.0
    while t < DUR:
        root, chord = prog[bar % 4]
        for k in range(8):
            note = chord[mel[k]] + 12
            place(out, pluck(hz(note), beat * 0.9, 0.09), t + k * beat / 2)
        place(out, bass(hz(root - 12), beat * 2, 0.16), t)
        place(out, bass(hz(root - 12), beat * 2, 0.12), t + beat * 2)
        # soft hat
        for k in range(8):
            n = int(0.03 * SR)
            place(out, rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 120) * (0.02 if k % 2 else 0.012), t + k * beat / 2)
        t += beat * 4
        bar += 1
    return out


HEADROOM_DB = 8.0  # every SFX/music moment stays at least this far under the narrator's speaking level


def load_voice():
    voice = os.path.join(ROOT, 'narration.mp3')
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', voice, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.float32).astype(np.float64)
    out = np.zeros(N)
    out[:min(N, len(v))] = v[:N]
    return out


def short_rms(x, win=0.05):
    n = int(win * SR)
    k = np.ones(n) / n
    return np.sqrt(np.convolve(x * x, k, mode='same') + 1e-12)


def cap_under_voice(bed):
    """Loudness rule: the bed's level never exceeds (narrator speech level - HEADROOM_DB),
    and its peaks never exceed half the narrator's peak. Smooth gain so nothing pumps.
    Speech level is measured exactly like `build.py check` (RMS of 0.5 s windows that contain speech)."""
    v = load_voice()
    win = SR // 2
    vr = np.array([np.sqrt(np.mean(v[i:i + win] ** 2)) for i in range(0, len(v) - win, win)])
    ref = np.sqrt(np.mean(vr[vr > vr.max() * 0.1] ** 2))
    limit = ref * 10 ** (-HEADROOM_DB / 20)
    br = short_rms(bed, 0.25)
    g = np.minimum(1.0, limit / br)
    a_att, a_rel = np.exp(-1 / (0.01 * SR)), np.exp(-1 / (0.3 * SR))
    sm = np.empty_like(g)
    cur = 1.0
    for i in range(len(g)):
        a = a_att if g[i] < cur else a_rel
        cur = a * cur + (1 - a) * g[i]
        sm[i] = cur
    out = bed * sm
    peak_cap = 0.5 * np.max(np.abs(v))
    pk = np.max(np.abs(out))
    if pk > peak_cap:
        out *= peak_cap / pk
    return out


def main():
    sfx = story['sfx']
    fx = np.zeros(N)
    w = whoosh()
    for t in sfx.get('whoosh', []):
        place(fx, w, t - 0.12)
    for t in sfx.get('pop', []):
        place(fx, pop(), t)
    for t in sfx.get('hit', []):
        place(fx, hit(), t)
    for t in sfx.get('ding', []):
        place(fx, ding(), t)
    for t in sfx.get('boom', []):
        place(fx, boom(), t)
    for name, fn in [('rumble', rumble), ('rise', rise), ('plane', plane), ('alarm', alarm), ('slide', slide)]:
        for a, b in sfx.get(name, []):
            place(fx, fn(int((b - a) * SR)), a)

    mus = music()
    # music: duck to silence for the boom / growth moment, then back; fade out at the end
    tt = np.arange(N) / SR
    gain = np.ones(N)
    # optional story key sfx.duck = [[t0, t1], ...]; default: from the first boom to the end of the rise
    duck = sfx.get('duck')
    if duck is None:
        duck = [[33.6, 37.3]] if os.path.basename(ROOT.rstrip('/')) == '2026-12-13-truth-trees' else []
        if not duck and sfx.get('boom') and sfx.get('rise'):
            duck = [[sfx['boom'][0] - 0.05, max(b for a, b in sfx['rise'])]]
    for a, b in duck:
        gain[(tt > a) & (tt < b)] = 0.25
    gain *= np.minimum(1, (DUR - tt) / 1.5)
    mus *= gain

    bed = fx + mus * 0.4
    bed = cap_under_voice(bed)
    tmp = os.path.join(ROOT, 'sfx_music_raw.f32')
    bed.astype(np.float32).tofile(tmp)
    out_bed = os.path.join(ROOT, 'sfx_music.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', tmp,
                    '-af', 'alimiter=limit=0.7:level=0', '-ac', '2', out_bed], check=True)
    os.remove(tmp)
    voice = os.path.join(ROOT, 'narration.mp3')
    mix = os.path.join(ROOT, 'final_mix.wav')
    # voice on top, bed sidechain-ducked under the voice
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', voice, '-i', out_bed, '-filter_complex',
                    '[0:a]aresample=48000,apad=whole_dur=' + str(round(DUR, 2)) + ',asplit=2[v][sc];'
                    '[1:a][sc]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=250[bd];'
                    '[v][bd]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=9',
                    '-ar', '48000', mix], check=True)
    print('wrote', out_bed, mix)


if __name__ == '__main__':
    main()
