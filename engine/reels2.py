import math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
BG, CREAM, LIME, ORANGE, GREY, LINE = (13,13,11), (243,239,228), (210,255,61), (255,90,31), (138,133,120), (58,58,51)
BPM = 120.0; BEAT = 60 / BPM; STEP = BEAT / 4
FD = "/home/claude/reels/fonts/"; IN = "/usr/share/fonts/opentype/inter/"
_fc = {}
def F(name, size):
    k = (name, int(size))
    if k not in _fc:
        p = {"anton": FD+"Anton.ttf", "mono": FD+"SpaceMono-Bold.ttf", "monor": FD+"SpaceMono.ttf",
             "inter": IN+"Inter-Regular.otf", "interb": IN+"Inter-SemiBold.otf"}[name]
        _fc[k] = ImageFont.truetype(p, int(size))
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def ease(x): return 1 - (1 - x) ** 3
def back(x, s=1.9):
    x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def mix(c, a, bg=BG): return tuple(int(bg[i] + (c[i] - bg[i]) * a) for i in range(3))

def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out

def block(d, x, y, text, font, fill, maxw, lh, upper=False):
    for ln in wrap(d, text.upper() if upper else text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def pop(im, text, font, fill, xy, k, anchor="la"):
    """paste text scaled by k (overshoot) around its own centre"""
    if k <= 0.01: return
    d0 = ImageDraw.Draw(im)
    bb = d0.textbbox((0, 0), text, font=font, anchor=anchor)
    w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 40
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((20 - bb[0], 20 - bb[1]), text, font=font, fill=fill, anchor=anchor)
    sw, sh = max(1, int(w * k)), max(1, int(h * k))
    layer = layer.resize((sw, sh), Image.BICUBIC)
    cx, cy = xy[0] + w / 2 - 20, xy[1] + h / 2 - 20
    im.paste(layer, (int(cx - sw / 2), int(cy - sh / 2)), layer)

def logo(d, x=72, y=96, col=CREAM, s=1.0):
    for i, h in enumerate((12, 26, 18, 30, 10)):
        h = int(h * s); xx = x + int(i * 9 * s)
        d.rectangle((xx, y + int(15 * s) - h // 2, xx + int(5 * s), y + int(15 * s) + h // 2), fill=col)
    d.text((x + int(54 * s), y - int(6 * s)), "SU_BTXT", font=F("anton", 44 * s), fill=col)

def tag(d, text, bg=LIME, fg=BG):
    f = F("mono", 24); tw = d.textlength(text, font=f)
    d.rectangle((W - 72 - tw - 36, 90, W - 72, 142), fill=bg); d.text((W - 72 - tw - 18, 101), text, font=f, fill=fg)

def foot(d, text, col=GREY):
    d.text((72, H - 360), text, font=F("monor", 22), fill=col)

# ---------- post FX ----------
rng = np.random.default_rng(3)
GRAIN = [rng.normal(0, 9, (H // 2, W // 2, 1)).astype(np.float32) for _ in range(6)]
yy, xx = np.mgrid[0:H, 0:W]
VIG = (1 - 0.38 * (((xx - W / 2) / (W / 1.3)) ** 2 + ((yy - H / 2) / (H / 1.3)) ** 2)).clip(0.55, 1)[..., None].astype(np.float32)
SCAN = (1 - 0.05 * (np.arange(H) % 4 == 0))[:, None, None].astype(np.float32)

def kick_env(t, kicks):
    s = int(t / STEP); since = t - s * STEP
    # find last kick step
    for back_i in range(0, 16):
        st = s - back_i
        if st % 16 in kicks: return math.exp(-((t - st * STEP) * 9))
    return 0.0

def fx(im, t, zoom=1.0, shift=0.0, rgb=0.0, flash=0.0):
    if zoom != 1.0:
        cw, ch = int(W / zoom), int(H / zoom)
        x0, y0 = (W - cw) // 2, (H - ch) // 2
        im = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
    a = np.asarray(im).astype(np.float32)
    if abs(shift) > 1:  # whip with motion blur
        acc = np.zeros_like(a)
        for k in range(6):
            acc += np.roll(a, int(shift * (0.6 + k * 0.08)), axis=1)
        a = acc / 6
    if rgb > 0.5:
        r = int(rgb)
        a[..., 0] = np.roll(a[..., 0], r, axis=1); a[..., 2] = np.roll(a[..., 2], -r, axis=1)
        if rgb > 8:  # slice glitch
            for _ in range(5):
                y = random.randint(0, H - 60); h = random.randint(8, 50)
                a[y:y + h] = np.roll(a[y:y + h], random.randint(-int(rgb * 3), int(rgb * 3)), axis=1)
    g = GRAIN[int(t * FPS) % len(GRAIN)]
    g = np.repeat(np.repeat(g, 2, axis=0), 2, axis=1)
    a = a * VIG * SCAN + g
    if flash > 0: a = a * (1 - flash) + np.array(LIME, np.float32) * flash
    return np.clip(a, 0, 255).astype(np.uint8)

# ---------- scene engine ----------
class Reel:
    def __init__(self, scenes, kicks):
        self.scenes = scenes; self.kicks = kicks
        self.dur = sum(s[0] for s in scenes)
    def frame(self, t):
        acc = 0
        for i, (dur, fn) in enumerate(self.scenes):
            if t < acc + dur or i == len(self.scenes) - 1:
                lt = t - acc; break
            acc += dur
        im = Image.new("RGB", (W, H), BG); fn(im, ImageDraw.Draw(im), lt, t)
        ke = kick_env(t, self.kicks)
        zoom = 1.0 + 0.045 * (lt / dur) + 0.018 * ke
        tr = 0.22
        shift = 0.0; flash = 0.0
        if lt > dur - tr and i < len(self.scenes) - 1: shift = -((lt - (dur - tr)) / tr) ** 2 * 260
        if lt < tr and i > 0: shift = ((1 - lt / tr) ** 2) * 260; flash = 0.35 * (1 - lt / tr)
        rgb = 6 * ke + (14 if (lt < 0.12 and i > 0) else 0)
        return fx(im, t, zoom, shift, rgb, flash)

def end_card(im, d, lt, t, es, en):
    k = ease(prog(lt, 0, 0.35))
    d.rectangle((0, 0, W, H), fill=mix(LIME, k))
    if k < 0.6: return
    pop(im, "SU_BTXT", F("anton", 270), BG, (60, 700), back(prog(lt, 0.25, 0.75)))
    a = ease(prog(lt, 0.8, 1.2))
    if a > 0:
        block(d, 78, 1230, "MÚSICA ENTRE LÍNEAS", F("anton", 74), mix(BG, a, LIME), W - 150, 80)
        block(d, 78, 1330, es, F("interb", 38), mix(BG, a, LIME), W - 170, 50)
        block(d, 78, 1450, en, F("mono", 26), mix(BG, a, LIME), W - 170, 38)

# ===== REEL: HOLA (launch) =====
def h1(im, d, lt, t):
    logo(d); tag(d, "Nº 000")
    pop(im, "HOLA.", F("anton", 330), CREAM, (60, 430), back(prog(lt, 0.05, 0.45)))
    pop(im, "HELLO.", F("anton", 330), LIME, (60, 780), back(prog(lt, 1.0, 1.4)))
def h2(im, d, lt, t):
    logo(d); tag(d, "MANIFIESTO")
    a = ease(prog(lt, 0, 0.3))
    y = block(d, 72, 420, "Todo el mundo publica el titular.", F("anton", 128), mix(CREAM, a), W - 144, 134, True)
    b = ease(prog(lt, 1.1, 1.5))
    y = block(d, 72, y + 20, "Nosotros leemos entre líneas.", F("anton", 128), mix(LIME, b), W - 144, 134, True)
    block(d, 72, y + 40, "EN · Everyone posts the headline. We read between the lines.", F("mono", 30), mix(LIME, b), W - 160, 44)
PTS = [("01", "Contexto antes que ruido."), ("02", "Cada dato, con su fuente."), ("03", "Si es opinión, lo decimos."),
       ("04", "Underground no es una pose."), ("05", "Hacemos nuestros propios números.")]
def h3(im, d, lt, t):
    d.rectangle((0, 0, W, H), fill=CREAM); logo(d, col=BG); tag(d, "DECÁLOGO", BG, CREAM)
    i = min(len(PTS) - 1, int(lt / 0.62))
    n, txt = PTS[i]; k = back(prog(lt - i * 0.62, 0, 0.25))
    pop(im, n, F("anton", 420), ORANGE, (60, 360), k)
    block(d, 72, 900, txt, F("anton", 120), BG, W - 144, 126, True)
    d.text((72, 1360), f"{i+1}/10 · DECÁLOGO COMPLETO EN EL CARRUSEL", font=F("mono", 26), fill=BG)
def h4(im, d, lt, t):
    logo(d); tag(d, "SECCIONES")
    items = [("ÍNDICE SU_BTXT", LIME), ("SELECTOR", CREAM), ("CÁPSULA DEL TIEMPO", ORANGE), ("BLUEPRINT", CREAM), ("NUESTRA LECTURA", LIME)]
    for j, (s, c) in enumerate(items):
        k = ease(prog(lt, j * 0.28, j * 0.28 + 0.3))
        x = 72 - int((1 - k) * 300)
        d.text((x, 420 + j * 190), s, font=F("anton", 120), fill=mix(c, k))
def h5(im, d, lt, t): end_card(im, d, lt, t, "Un medio de música hecho para Instagram. Síguenos.", "EN · Music between the lines. Follow along.")

# ===== REEL: TIDAL =====
random.seed(7)
CELLS = [(c, r, random.random(), random.random()) for r in range(26) for c in range(16)]
def cells(d, t, die):
    for c, r, seed, keep in CELLS:
        x, y = 40 + c * 64, 330 + r * 56
        alive = keep < 0.04 or seed > die
        amp = 0.25 + 0.75 * abs(math.sin(t * 4 + seed * 20))
        col = mix(LIME if keep < 0.04 and die > 0.3 else CREAM, 0.20 if alive else 0.035)
        for b in range(5):
            h = int(6 + 30 * amp * abs(math.sin(seed * 9 + b)))
            d.rectangle((x + b * 10, y + 22 - h // 2, x + b * 10 + 6, y + 22 + h // 2), fill=col)
def t1(im, d, lt, t):
    cells(d, t, 0); logo(d); tag(d, "IA · STREAMING")
    n = int(29_000_000 * ease(prog(lt, 0.1, 2.6)))
    pop(im, f"{n:,}".replace(",", "."), F("anton", 200), LIME, (50, 640), 1 + 0.06 * (1 - prog(lt, 2.6, 2.9)) * (lt > 2.6))
    a = ease(prog(lt, 1.6, 2.1))
    y = block(d, 72, 900, "canciones van a desaparecer de TIDAL", F("anton", 108), mix(CREAM, a), W - 144, 114, True)
    block(d, 72, y + 24, "EN · 29 million tracks are leaving TIDAL", F("mono", 30), mix(LIME, a), W - 144, 44)
    foot(d, "VÍA MIXMAG · TECHCRUNCH")
def t2(im, d, lt, t):
    cells(d, t, ease(prog(lt, 0.0, 2.2))); logo(d); tag(d, "EL DATO")
    pop(im, "96%", F("anton", 470), LIME, (40, 520), back(prog(lt, 0.15, 0.55)))
    a = ease(prog(lt, 0.8, 1.2))
    y = block(d, 72, 1080, "nunca tuvo una sola escucha", F("anton", 108), mix(CREAM, a), W - 144, 114, True)
    block(d, 72, y + 24, "EN · 96% never got a single play", F("mono", 30), mix(LIME, a), W - 144, 44)
    foot(d, "VÍA MIXMAG")
def t3(im, d, lt, t):
    logo(d); tag(d, "¿Y AHORA?")
    pop(im, "CON IA:", F("anton", 170), LIME, (72, 520), back(prog(lt, 0.05, 0.4)))
    pop(im, "SE QUEDA", F("anton", 170), CREAM, (72, 700), back(prog(lt, 0.25, 0.6)))
    pop(im, "100% IA:", F("anton", 170), ORANGE, (72, 950), back(prog(lt, 1.0, 1.35)))
    pop(im, "FUERA", F("anton", 170), CREAM, (72, 1130), back(prog(lt, 1.2, 1.55)))
    a = ease(prog(lt, 1.6, 2.0))
    d.text((72, 1400), "EN · AI-assisted stays. Fully AI-made goes.", font=F("mono", 30), fill=mix(LIME, a))
def t4(im, d, lt, t): end_card(im, d, lt, t, "La historia completa, en el carrusel.", "EN · Full story in the carousel.")

# ===== REEL: INDICE =====
FEST = [("PRIMAVERA SOUND", 116.7, ORANGE), ("MAD COOL", 70.0, CREAM), ("BBK LIVE", 58.3, CREAM), ("SÓNAR", 53.3, LIME),
        ("RESURRECTION", 48.8, CREAM), ("PRIMAVERA PORTO", 47.5, CREAM), ("FIB", 19.2, CREAM), ("ARENAL SOUND", 16.8, CREAM)]
def i1(im, d, lt, t):
    logo(d); tag(d, "INFORME Nº 01")
    for j, w in enumerate(["¿CUÁNTO", "CUESTA", "UN DÍA DE", "FESTIVAL", "EN 2027?"]):
        pop(im, w, F("anton", 170), LIME if j == 4 else CREAM, (60, 380 + j * 190), back(prog(lt, j * 0.3, j * 0.3 + 0.35)))
def i2(im, d, lt, t):
    logo(d); tag(d, "EL RANKING")
    d.text((72, 230), "€ POR DÍA DE ABONO 2027", font=F("anton", 80), fill=CREAM)
    d.text((72, 330), "EN · COST PER FESTIVAL DAY", font=F("mono", 28), fill=LIME)
    for j, (n, v, c) in enumerate(FEST):
        y = 440 + j * 135; k = ease(prog(lt, 0.15 + j * 0.22, 0.85 + j * 0.22))
        d.text((72, y), n, font=F("mono", 28), fill=CREAM)
        bw = int(640 * v / 116.7 * k); d.rectangle((72, y + 44, 72 + max(bw, 2), y + 96), fill=c)
        if k > 0: d.text((92 + bw, y + 38), f"{v * k:.1f} €".replace(".", ","), font=F("anton", 54), fill=c)
    m = ease(prog(lt, 2.6, 3.1))
    if m > 0:
        mx = 72 + int(640 * 51 / 116.7)
        d.line((mx, 430, mx, 430 + int(1100 * m)), fill=LIME, width=6)
        d.rectangle((mx + 12, 1470, mx + 430, 1540), fill=LIME); d.text((mx + 26, 1480), "MEDIANA 51 €/DÍA", font=F("mono", 30), fill=BG)
def i3(im, d, lt, t):
    d.rectangle((0, 0, W, H), fill=ORANGE); logo(d, col=BG); tag(d, "LOS EXTREMOS", BG, ORANGE)
    pop(im, "×7", F("anton", 560), BG, (40, 360), back(prog(lt, 0.05, 0.45)))
    a = ease(prog(lt, 0.7, 1.1))
    y = block(d, 72, 1050, "Un día en Primavera Sound cuesta casi 7 veces uno en Arenal Sound", F("anton", 96), mix(BG, a, ORANGE), W - 144, 104, True)
    d.text((72, y + 20), "EN · Almost 7x the price per day", font=F("mono", 30), fill=mix(BG, a, ORANGE))
def i4(im, d, lt, t): end_card(im, d, lt, t, "Índice su_btxt Nº 01. Datos propios, metodología en el carrusel.", "EN · Our own data. Method in the carousel.")

# ===== REEL: TR-808 =====
KICKS808 = {0, 4, 8, 11, 14}
def grid(d, t):
    off = int(t * 50) % 60
    for x in range(-60 + off, W, 60): d.line((x, 0, x, H), fill=(26, 32, 16))
    for y in range(-60 + off, H, 60): d.line((0, y, W, y), fill=(26, 32, 16))
def seq(d, t, y=1180):
    step = int(t / STEP) % 16; since = (t % STEP) / STEP
    cols = [ORANGE] * 4 + [LIME] * 4 + [CREAM] * 8
    if step in KICKS808:
        r = int(120 + 260 * since); d.ellipse((W // 2 - r, 980 - r, W // 2 + r, 980 + r), outline=mix(LIME, (1 - since) * 0.7), width=6)
    for i in range(16):
        x = 72 + i * 53; on = i in KICKS808
        fill = cols[i] if i == step else (mix(cols[i], 0.4) if on else BG)
        d.rectangle((x, y, x + 44, y + 84), fill=fill, outline=cols[i], width=3)
    d.text((72, y + 110), "16 PASOS · 16 STEPS", font=F("mono", 26), fill=LIME)
def mk808(big, es, en):
    def f(im, d, lt, t):
        grid(d, t); logo(d); tag(d, "BLUEPRINT")
        pop(im, big, F("anton", 260), LIME, (60, 300), back(prog(lt, 0.0, 0.35)))
        a = ease(prog(lt, 0.3, 0.6))
        y = block(d, 72, 640, es, F("anton", 92), mix(CREAM, a), W - 144, 98, True)
        block(d, 72, y + 20, en, F("mono", 28), mix(LIME, a), W - 144, 40)
        seq(d, t); foot(d, "VÍA SMITHSONIAN MAGAZINE · WIKIPEDIA")
    return f
def e808(im, d, lt, t): end_card(im, d, lt, t, "Guárdalo: la anatomía completa, en el carrusel.", "EN · Save it. Full anatomy in the carousel.")

REELS = {
 "subtext_hola":   (Reel([(2.5, h1), (3.0, h2), (3.2, h3), (2.2, h4), (3.0, h5)], {0, 4, 8, 12}), ),
 "subtext_tidal":  (Reel([(3.6, t1), (3.4, t2), (3.0, t3), (3.0, t4)], {0, 4, 8, 12}), ),
 "subtext_indice": (Reel([(2.6, i1), (4.6, i2), (3.0, i3), (3.0, i4)], {0, 4, 8, 12}), ),
 "subtext_808":    (Reel([(2.8, mk808("TR-808", "Anatomía de una leyenda", "EN · Anatomy of a legend")),
                          (2.8, mk808("1980", "Salió por 1.195 $", "EN · Launched at $1,195")),
                          (2.8, mk808("~12.000", "Unidades. Solo hasta 1983", "EN · About 12,000 made, until 1983")),
                          (3.0, mk808("ADREDE", "Transistores defectuosos, a propósito", "EN · Faulty transistors, on purpose")),
                          (3.0, e808)], KICKS808), ),
}

def make_audio(path, dur, kicks, sr=44100):
    n = int(dur * sr); out = np.zeros(n)
    tk = np.arange(int(0.6 * sr)) / sr
    kick = np.sin(2 * np.pi * (45 * tk + 75 * (1 - np.exp(-tk * 25)) / 25)) * np.exp(-tk * 4.5)
    r = np.random.default_rng(1); th = np.arange(int(0.05 * sr)) / sr
    hat = np.diff(np.concatenate([[0], r.standard_normal(len(th)) * np.exp(-th * 90)])) * 0.5
    tc = np.arange(int(0.18 * sr)) / sr
    chord = sum(np.sign(np.sin(2 * np.pi * f * tc)) for f in (220.0, 261.63, 329.63, 392.0)) * np.exp(-tc * 18) * 0.05
    i = 0
    while True:
        s = int(i * STEP * sr)
        if s >= n: break
        def add(sig, g):
            e = min(n, s + len(sig)); out[s:e] += sig[:e - s] * g
        if i % 16 in kicks: add(kick, 0.9)
        if i % 4 == 2: add(hat, 1.0)
        if i % 16 in (3, 6, 10): add(chord, 1.0)
        i += 1
    rs = int(1.2 * sr); riser = r.standard_normal(rs) * np.linspace(0, 0.25, rs)
    e = max(0, n - int(3.2 * sr)); out[e - rs:e] += riser if e - rs > 0 else 0
    fade = int(0.8 * sr); out[-fade:] *= np.linspace(1, 0, fade)
    out = np.tanh(out * 1.2) * 0.8
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out * 32767).astype(np.int16).tobytes())

def render(name):
    reel = REELS[name][0]; out = f"/home/claude/reels/{name}.mp4"; tmp = out[:-4] + ".tmp.mp4"; wav = out[:-4] + ".wav"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(reel.dur * FPS)):
        p.stdin.write(reel.frame(f / FPS).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, out); print("ok", out, reel.dur)

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        name = sys.argv[2]; reel = REELS[name][0]
        ims = [Image.fromarray(reel.frame(float(x))).resize((360, 640)) for x in sys.argv[3:]]
        sheet = Image.new("RGB", (360 * len(ims), 640)); [sheet.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]
        sheet.save(f"/home/claude/reels/st_{name}.jpg", quality=85)
    else:
        for n in sys.argv[2:]: render(n)
