"""su_btxt · generador de bases de techno originales para reels (sustituye al beat único de reels2.make_audio).

Diego (20/12): «no pongas siempre esa música, se nota que es una biblioteca; algo más techno».
Cada reel lleva una base distinta: estilo, tempo, tonalidad y patrones salen de una semilla, y las semillas
usadas se apuntan en reels/musica_usada.json para no repetir (ni el mismo estilo dos reels seguidos).

Estilos: dub (chords con delay, a lo Basic Channel), rumble (bombo con cola grave, hipnótico),
acid (línea tipo 303 con filtro resonante), perc (minimal percusivo, toms y rim).

Uso:
    python3 techno.py salida.wav DURACION_S [--style dub|rumble|acid|perc] [--seed N]
    from techno import make_track; info = make_track("x.wav", 32.0)
"""
import json, os, sys, wave
import numpy as np
from scipy.signal import butter, lfilter, fftconvolve

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(os.path.dirname(HERE), "reels", "musica_usada.json")
STYLES = ["dub", "rumble", "acid", "perc"]
NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}


def hz(midi): return 440.0 * 2 ** ((midi - 69) / 12)
def lp(x, f, o=2): b, a = butter(o, min(f, SR / 2 - 100) / (SR / 2), "low"); return lfilter(b, a, x)
def hp(x, f, o=2): b, a = butter(o, f / (SR / 2), "high"); return lfilter(b, a, x)
def bp(x, lo, hi, o=2): b, a = butter(o, [lo / (SR / 2), min(hi, SR / 2 - 100) / (SR / 2)], "band"); return lfilter(b, a, x)


def saw(f, n, ph=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * f + ph) % 1.0) - 1


def reverb(x, secs=2.2, damp=4000, seed=7):
    r = np.random.default_rng(seed); n = int(secs * SR)
    ir = r.standard_normal(n) * np.exp(-np.arange(n) / SR * (6.9 / secs))
    ir = lp(ir, damp); ir /= np.sqrt(np.sum(ir ** 2))
    return fftconvolve(x, ir)[:len(x)]


def delay(x, d, fb=0.45, taps=8, damp=2500):
    out = x.copy(); y = x.copy(); k = int(d * SR)
    for _ in range(taps):
        y = lp(np.concatenate([np.zeros(k), y[:-k]]), damp, 1) * fb; out += y
    return out


def resfilter(x, cut, q=8.0, block=128):
    """paso bajo resonante variable en el tiempo (biquad por bloques con estado)"""
    out = np.zeros_like(x); z = np.zeros(2)
    for i in range(0, len(x), block):
        f = float(np.clip(cut[i], 60, 9000)); w = 2 * np.pi * f / SR; al = np.sin(w) / (2 * q); c = np.cos(w)
        b = np.array([(1 - c) / 2, 1 - c, (1 - c) / 2]); a = np.array([1 + al, -2 * c, 1 - al])
        out[i:i + block], z = lfilter(b / a[0], a / a[0], x[i:i + block], zi=z)
    return out


# ---------- sonidos ----------
def kick(r, punch=1.0):
    n = int(0.55 * SR); t = np.arange(n) / SR
    f0, f1 = r.uniform(140, 170), r.uniform(44, 52)
    ph = 2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * r.uniform(28, 40))) / SR
    body = np.sin(ph) * np.exp(-t * r.uniform(5, 7.5))
    click = hp(r.standard_normal(n) * np.exp(-t * 400), 2000) * 0.25 * punch
    return np.tanh((body + click) * 1.6) * 0.95


def hat(r, open_=False):
    n = int((0.22 if open_ else 0.045) * SR); t = np.arange(n) / SR
    metal = sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (205.3, 304.4, 369.6, 522.7, 540.0, 800.0))
    x = hp(metal * 0.3 + r.standard_normal(n) * 0.7, 7000, 3) * np.exp(-t * (14 if open_ else 80))
    return x * (0.55 if open_ else 0.45)


def ride(r):
    n = int(0.6 * SR); t = np.arange(n) / SR
    m = sum(np.sin(2 * np.pi * f * t) for f in (3150, 4377, 5190, 6312, 7010))
    return hp(m * 0.2 + r.standard_normal(n) * 0.25, 4500) * np.exp(-t * 6) * 0.24


def clap(r):
    n = int(0.3 * SR); t = np.arange(n) / SR; nz = bp(r.standard_normal(n), 900, 5000)
    env = sum(np.where(t >= o, np.exp(-(t - o) * 90), 0) for o in (0, 0.011, 0.022)) + np.where(t >= 0.03, np.exp(-(t - 0.03) * 18), 0)
    return nz * env * 0.35


def rim(r):
    n = int(0.08 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1700 * t) * 0.6 + bp(r.standard_normal(n), 2500, 6000) * 0.4) * np.exp(-t * 60) * 0.3


def tom(f, r):
    n = int(0.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(f * (1 + 0.6 * np.exp(-t * 30))) / SR) * np.exp(-t * 11) * 0.35


# ---------- pista ----------
def make_track(path, dur, style=None, seed=None, log=True):
    used = []
    if os.path.exists(LOG):
        try: used = json.load(open(LOG))
        except Exception: used = []
    r0 = np.random.default_rng()
    if seed is None:
        seen = {u.get("seed") for u in used}
        seed = int(r0.integers(1, 10 ** 6))
        while seed in seen: seed = int(r0.integers(1, 10 ** 6))
    r = np.random.default_rng(seed)
    if style is None:
        last = next((u["style"] for u in reversed(used) if "style" in u), None)
        style = r.choice([s for s in STYLES if s != last])
    bpm = {"dub": r.uniform(122, 127), "rumble": r.uniform(129, 135), "acid": r.uniform(127, 132), "perc": r.uniform(125, 130)}[style]
    bpm = round(float(bpm), 1)
    root_name = r.choice(list(NOTE)); root = 36 + NOTE[root_name]  # bajo en octava 2
    step = 60 / bpm / 4; n = int(dur * SR) + SR
    L = np.zeros(n); R = np.zeros(n); duck_src = np.zeros(n)
    steps = int(dur / step) + 1

    def put(buf, s, at, g=1.0):
        i = int(at * SR)
        if i >= n: return
        e = min(n, i + len(s)); buf[i:e] += s[:e - i] * g

    K = kick(r, 1.2 if style in ("rumble", "perc") else 0.9)
    H, OH, RD, CL, RM = hat(r), hat(r, True), ride(r), clap(r), rim(r)
    hat_vel = r.uniform(0.35, 1.0, 16); hat_vel[2::4] = 1.0
    hat_on = r.random(16) < (0.8 if style != "dub" else 0.55)
    swing = r.uniform(0, 0.12) * step
    rim_pat = r.random(16) < 0.22; rim_pat[[0, 4, 8, 12]] = False
    toms = [hz(root + 24 + x) for x in r.choice([0, 3, 5, 7, 10], 3)]
    tom_pat = {i: toms[int(r.integers(0, 3))] for i in r.choice(range(16), int(r.integers(3, 6)), replace=False) if i % 4}

    drums = np.zeros(n); kickbus = np.zeros(n); bassbus = np.zeros(n); synth = np.zeros(n)
    for i in range(steps):
        at = i * step + (swing if i % 2 else 0); bar = i // 16; s = i % 16
        if s % 4 == 0:
            put(kickbus, K, i * step); put(duck_src, np.exp(-np.arange(int(0.25 * SR)) / SR * 14), i * step)
        if hat_on[s] and (bar >= 1 or s % 4 == 2): put(drums, H, at, hat_vel[s])
        if s % 4 == 2 and bar >= 1: put(drums, OH, at, 0.8)
        if style in ("dub", "rumble") and s % 2 == 0 and bar >= 2: put(drums, RD, at, 0.7 if s % 4 else 1.0)
        if style in ("acid", "perc") and s in (4, 12) and bar >= 2: put(drums, CL, at)
        if style == "perc" or (style != "dub" and bar % 2 == 1):
            if rim_pat[s]: put(drums, RM, at)
        if style == "perc" and s in tom_pat and bar >= 1: put(drums, tom(tom_pat[s], r), at)

    # bajo / sintes por estilo
    scale = [0, 3, 5, 7, 10, 12]
    if style == "rumble":
        rum = lp(reverb(kickbus, 1.6, 900, seed), 140, 4) * 0.8
        bassbus += rum
        seq = r.choice([0, 0, 0, 7, 12, 3], 16)
        for i in range(steps):
            if i % 4 in (1, 2, 3) and i // 16 >= 1 and r.random() < 0.85:
                nn = int(0.09 * SR); f = hz(root + 12 + seq[i % 16])
                put(bassbus, lp(saw(f, nn), 300) * np.exp(-np.arange(nn) / SR * 30) * 0.5, i * step)
    elif style == "acid":
        notes = r.choice(scale, 16) + r.choice([0, 0, 12], 16); acc = r.random(16) < 0.3; gate = r.random(16) < 0.75
        raw = np.zeros(n); env = np.zeros(n); ph = 0.0
        for i in range(steps):
            if not gate[i % 16] or i // 16 < 1: continue
            nn = int(step * SR * 0.95); f = hz(root + 12 + notes[i % 16]); a = int(i * step * SR)
            if a >= n: break
            seg = saw(f, nn, ph) * 0.5; ph += f * nn / SR
            e = min(n, a + nn); raw[a:e] += seg[:e - a]
            env[a:e] += (np.exp(-np.arange(nn) / SR * (9 if acc[i % 16] else 16)) * (1.6 if acc[i % 16] else 1.0))[:e - a]
        tt = np.arange(n) / SR; sweep = 0.5 - 0.5 * np.cos(2 * np.pi * tt / (16 * 16 * step))
        cut = 220 + 2600 * env * (0.35 + 0.65 * sweep)
        acid = np.tanh(resfilter(raw, cut, q=9.0) * 2.0) * 0.32
        synth += acid; synth += delay(acid, 3 * step, 0.3, 4) * 0.25
        bassbus += lp(np.sign(saw(hz(root), n)), 120) * 0.0  # sin sub extra: el acid ya llena
    else:
        # bajo sub en contratiempo
        for i in range(steps):
            if i % 4 == 2 and i // 16 >= 1:
                nn = int(step * 1.8 * SR); t = np.arange(nn) / SR
                put(bassbus, np.sin(2 * np.pi * hz(root + 12) * t) * np.minimum(1, t * 200) * np.exp(-t * 6) * 0.55, i * step)
        if style == "dub":
            chord = [0, 3, 7, 10, 14] if r.random() < 0.6 else [0, 5, 7, 10, 15]
            pat = sorted(set([int(x) for x in r.choice([2, 3, 6, 7, 10, 11, 14], int(r.integers(2, 4)), replace=False)]))
            for i in range(steps):
                if i % 16 in pat and i // 16 >= 0:
                    nn = int(0.16 * SR); t = np.arange(nn) / SR
                    st = sum(saw(hz(root + 36 + c) * (1 + d), nn) for c in chord for d in (-0.004, 0.004)) / 10
                    put(synth, lp(st, 1400 + 500 * np.sin(i / 23)) * np.exp(-t * 18) * 0.9, i * step)
            synth = delay(synth, 3 * step, 0.55, 10, 1800) + reverb(synth, 2.5, 3000, seed) * 0.5
        else:  # perc: un stab corto y seco, poco
            nn = int(0.08 * SR); t = np.arange(nn) / SR; f = hz(root + 36 + int(r.choice([0, 7, 10])))
            blip = np.sin(2 * np.pi * f * t) * np.exp(-t * 40) * 0.25
            for i in range(steps):
                if i % 16 in (3, 11) and i // 16 >= 2: put(synth, blip, i * step)
            synth = delay(synth, 3 * step, 0.5, 6)

    # mezcla: sidechain, espacio, estéreo
    duck = 1 - 0.6 * np.clip(duck_src, 0, 1)
    room = reverb(drums, 0.9, 6000, seed + 1) * 0.18
    mono_low = kickbus + bassbus * duck
    pan = lambda x, p: (x * (1 - p), x * (1 + p))
    dl, dr = pan(drums * duck + room, 0.0)
    sl = synth * duck; sr_ = np.concatenate([np.zeros(int(0.012 * SR)), synth[:-int(0.012 * SR)]]) * duck
    L = mono_low + dl + sl; R = mono_low + dr + sr_
    # intro: hats con filtro que se abre el primer compás; final: fade 1 s
    tt = np.arange(n) / SR; fade_in = np.clip(tt / (16 * step), 0.35, 1.0)
    L = L * np.where(tt < 16 * step, fade_in, 1) + kickbus * np.where(tt < 16 * step, 1 - fade_in, 0)
    R = R * np.where(tt < 16 * step, fade_in, 1) + kickbus * np.where(tt < 16 * step, 1 - fade_in, 0)
    m = int(dur * SR); L, R = L[:m], R[:m]
    f = int(1.0 * SR); L[-f:] *= np.linspace(1, 0, f); R[-f:] *= np.linspace(1, 0, f)
    st = np.stack([L, R], 1); st = np.tanh(st / (np.max(np.abs(st)) + 1e-9) * 1.3); st = st / np.max(np.abs(st)) * 0.89
    with wave.open(path, "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
    info = {"seed": int(seed), "style": str(style), "bpm": bpm, "key": f"{root_name} menor", "dur": dur, "file": os.path.basename(path)}
    if log:
        used.append(info); os.makedirs(os.path.dirname(LOG), exist_ok=True)
        json.dump(used, open(LOG, "w"), ensure_ascii=False, indent=1)
    return info


if __name__ == "__main__":
    a = sys.argv[1:]; out, dur = a[0], float(a[1]); st = sd = None
    if "--style" in a: st = a[a.index("--style") + 1]
    if "--seed" in a: sd = int(a[a.index("--seed") + 1])
    print(make_track(out, dur, st, sd, log="--nolog" not in a))
