"""su_btxt · reel mié 30/12 · 1.731 cintas de raves británicas (1988-1995) en el Internet Archive, medidas por su_btxt.
1080x1920. Imágenes en movimiento: muro de flyers que se desliza, flyers que entran a tempo (139,7 bpm), barras de tempo.
Flyers: escaneos del archivo (Phatmedia), servidos por la web de fans ravetapes.bobolink.observer.
Música: tema libre de musica/ (electro, CC BY 3.0) con musica.mezclar; crédito en el rótulo final."""
import sys, os, subprocess, json
sys.path.insert(0, "/home/claude/media/engine")
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import kit
from kit import LIME, BLACK, WHITE, F, wordmark, grain

W, H, FPS = 1080, 1920, 30
BPM = 139.7
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = HERE + "/img/"
CRED = os.environ.get("CRED", "")
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def fl(h): return Image.open(IMG + h + ".jpg").convert("RGB")

WALL = ["ad0ae67add16", "ab6748700486", "df352b693975", "59aca5cff360", "675b996a48ed", "0d7cb20fd2ff", "80e76abe70cb",
        "224398728dda", "8c6d1a480280", "01ecf87fb55c", "e2d2cda9058a", "ffd1dac2c6ec", "abc2ad9b6f3e", "cd018c29059a",
        "36bdba162c65", "1a80f2604d01", "5d807b16c9ad", "327e17340cdc", "1c2ec3689e94", "4144ef37ef65", "961ea2e68b37",
        "86bb41747ebe", "c5930fcbfbe2", "fbc574f777f4", "7fd750d5100c", "d0ae2723cf14", "27a225b8faef"]

# muro: 4 columnas de flyers de 290 px de ancho, cada una a su velocidad
CW = 280; GAP = 10
COLS = []
for c in range(4):
    seq = WALL[c * 7:] + WALL[:c * 7]
    tiles = [ImageOps.contain(fl(h), (CW, 600)) for h in seq]
    hh = sum(t.height + GAP for t in tiles)
    strip = Image.new("RGB", (CW, hh * 2), BLACK); y = 0
    for _ in range(2):
        for t in tiles: strip.paste(t, ((CW - t.width) // 2, y)); y += t.height + GAP
    COLS.append((strip, hh))


def wall(lt, dark=0.0):
    im = Image.new("RGB", (W, H), BLACK); x0 = (W - 4 * CW - 3 * GAP) // 2
    for c, (strip, hh) in enumerate(COLS):
        sp = (38 + 14 * c) * (1 if c % 2 else -1)
        off = int((300 + lt * sp) % hh)
        im.paste(strip.crop((0, off, CW, off + H)), (x0 + c * (CW + GAP), 0))
    a = np.asarray(im).astype(np.float32)
    ph = (lt * BPM / 60) % 1.0; a *= (0.86 + 0.14 * np.exp(-ph * 6))
    y = np.linspace(0, 1, H)[:, None, None]
    m = np.clip((y - 0.38) / 0.42, 0, 1) ** 1.2 * 0.93
    a = a * (1 - m) * (1 - dark) + np.array(BLACK) * (m + (1 - m) * dark)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def stack(names, lt, dur, top=150, hmax=1060, every=None):
    """flyers que entran uno detrás de otro, a tempo, y se quedan apilados con un leve giro"""
    im = Image.new("RGB", (W, H), BLACK)
    beat = 60 / BPM; every = every or beat * 4
    rng = np.random.default_rng(7)
    angs = rng.uniform(-6, 6, len(names)); dx = rng.uniform(-90, 90, len(names))
    for i, h in enumerate(names):
        t0 = i * every
        if lt < t0: break
        k = ease((lt - t0) / 0.45)
        f = ImageOps.contain(fl(h), (int(hmax * 0.78), hmax))
        z = 1 + 0.03 * (lt - t0)
        f = f.resize((int(f.width * z), int(f.height * z)), Image.BILINEAR)
        r = f.convert("RGBA").rotate(angs[i] * k, expand=True, resample=Image.BICUBIC)
        x = int((W - r.width) / 2 + dx[i] + (1 - k) * (W * (1 if i % 2 else -1)))
        y = int(top + (hmax - r.height) / 2)
        im.paste(r, (x, y), r)
    a = np.asarray(im).astype(np.float32)
    ph = (lt * BPM / 60) % 1.0; a *= (0.90 + 0.10 * np.exp(-ph * 6))
    y = np.linspace(0, 1, H)[:, None, None]
    m = np.clip((y - 0.44) / 0.18, 0, 1) ** 1.3 * 0.96
    a = a * (1 - m) + np.array(BLACK) * m
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def head(im, text, y_bottom, size, lt, anim=True):
    k = 1.0 if not anim else ease(lt / 0.35)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    top = kit.headline(layer, 64, y_bottom, text, size, maxw=W - 130)
    if k < 1: layer.putalpha(layer.split()[3].point(lambda v: int(v * k)))
    im.paste(layer, (0, int((1 - k) * 60)), layer)
    return top


def small(d, text, y, col=LIME, size=30):
    d.text((66, y), text, font=F("ui", size), fill=col)


def para(d, text, y, col=(236, 232, 222), size=40, maxw=W - 140):
    f = F("ui", size); line = ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) > maxw: d.text((66, y), line, font=f, fill=col); y += int(size * 1.32); line = w
        else: line = t
    if line: d.text((66, y), line, font=f, fill=col); y += int(size * 1.32)
    return y


Y = 1330


def s1(im, d, lt):
    top = head(im, "Alguien ha reunido 1.731 cintas de raves británicas de 1988 a 1995, y las ha *ordenado.*", Y, 78, lt, anim=False)
    small(d, "RAVE · REINO UNIDO · 1988-1995 · INTERNET ARCHIVE", top - 52)
    para(d, "Las ha colgado en el Internet Archive un usuario que firma baguette4334. Cada grabación lleva la fecha, la fiesta y el sitio, y casi todas, el flyer escaneado dentro.", Y + 34)


YEARS = [("1989", 126.5, 24, "1c2ec3689e94"), ("1990", 128, 41, "4144ef37ef65"), ("1991", 132.5, 122, "961ea2e68b37"),
         ("1992", 148, 255, "ffd1dac2c6ec"), ("1993", 163, 383, "1a80f2604d01"), ("1994", 168, 585, "cd018c29059a"),
         ("1995", 174, 319, "ad0ae67add16")]
STEP = 4 * 60 / BPM * 0.5  # un año cada dos tiempos de compás


def s2_bg(lt, dur):
    return stack([y[3] for y in YEARS], lt, dur, top=140, hmax=700, every=STEP)


def s2(im, d, lt):
    top = head(im, "Las hemos medido: en estas cintas, el tempo sube año tras año.", 1150, 72, lt)
    x0, y0, rh = 66, 1190, 74; fmax = 180; fmin = 110
    fy = F("head", 44); fv = F("ui", 38)
    for i, (yr, b, n, _) in enumerate(YEARS):
        k = ease((lt - i * STEP) / 0.5)
        if k <= 0: break
        y = y0 + i * rh
        d.text((x0, y), yr, font=fy, fill=WHITE)
        L = int((b - fmin) / (fmax - fmin) * 640 * k)
        d.rectangle((x0 + 150, y + 14, x0 + 150 + L, y + 50), fill=LIME if yr == "1995" else (236, 232, 222))
        val = ("%.1f" % b).replace(".", ",").replace(",0", "") + " bpm"
        d.text((x0 + 170 + L, y + 8), val, font=fv, fill=WHITE)
    if lt > 7 * STEP + 0.3:
        para(d, "Mediana de cada año, con el tempo medido por ordenador. Del acid house al jungle en siete años.", y0 + 7 * rh + 6, size=34, col=(200, 196, 186))


def s3(im, d, lt):
    top = head(im, "La capital de este archivo no es Londres: es una sala de Milton *Keynes.*", Y, 78, lt)
    if lt > 0.5:
        para(d, "The Sanctuary aparece en 387 grabaciones, más del doble que todo Londres, que suma 159. Allí se hacían Dreamscape, la fiesta que más se repite en el archivo, y Helter Skelter.", Y + 34)


def s4(im, d, lt):
    top = head(im, "El DJ que más suena en las cintas es Grooverider: está en 94 noches *distintas.*", 1210, 76, lt)
    if lt > 0.5:
        para(d, "Le siguen Micky Finn (75), DJ Ratty (64), Slipmatt (63), Randall (62), Kenny Ken (50), Ellis Dee (46), Jumping Jack Frost (45), Fabio (43) y, empatados, DJ Sy y DJ SS (42).", 1244)


def s5(im, d, lt):
    top = head(im, "Es la historia del rave grabada por la gente que estaba en la *pista.*", Y, 78, lt)
    if lt > 0.5:
        para(d, "El que las ha ordenado da las gracias a quienes ripearon las cintas, a Phatmedia por los flyers y al foro Rolldabeats por los tracklists. Hay hasta una web de fans para escucharlas y saltar de un set a otro que suene parecido.", Y + 34)


def end(im, d, lt):
    d.rectangle((0, 0, W, H), fill=LIME)
    f = F("head", 112); t = "Síguenos:"; d.text(((W - d.textlength(t, font=f)) / 2, 760), t, font=f, fill=BLACK)
    f2 = F("head", 120); t2 = "@su_btxt"; d.text(((W - d.textlength(t2, font=f2)) / 2, 900), t2, font=f2, fill=BLACK)
    f3 = F("ui", 34); t3 = "La letra pequeña de la música de club."; d.text(((W - d.textlength(t3, font=f3)) / 2, 1080), t3, font=f3, fill=BLACK)
    if CRED:
        f4 = F("uim", 23); lines = ["Música: " + CRED]
        if d.textlength(lines[0], font=f4) > W - 120:
            a, b = CRED.split(" – ", 1); lines = ["Música: " + a + " –", b]
        for j, l in enumerate(lines):
            d.text(((W - d.textlength(l, font=f4)) / 2, 1760 + j * 32), l, font=f4, fill=(70, 80, 40))


S3F = ["80e76abe70cb", "675b996a48ed", "224398728dda"]
S4F = ["8c6d1a480280", "7fd750d5100c", "fbc574f777f4"]
SC = [("wall", None, 7.0, s1), ("s2", None, 8.2, s2), ("stack", (S3F, 840), 7.0, s3), ("stack", (S4F, 700), 7.6, s4),
      ("wall2", None, 7.6, s5), (None, None, 2.6, end)]


def render(out, stills=None):
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "14M", "-bufsize", "28M",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", out], stdin=subprocess.PIPE)
    want = set(int(round(s * FPS)) for s in (stills or [])); frames = []; fi = 0
    for si, (kind, src, dur, draw) in enumerate(SC):
        n = int(round(dur * FPS))
        for k in range(n):
            lt = k / FPS
            if not p and fi not in want: fi += 1; continue
            if kind == "wall": im = wall(lt + 0.0)
            elif kind == "wall2": im = wall(lt + 20.0, dark=0.15)
            elif kind == "s2": im = s2_bg(lt, dur)
            elif kind == "stack": im = stack(src[0], lt, dur, top=140, hmax=src[1])
            else: im = Image.new("RGB", (W, H), LIME)
            if kind: im = grain(im, 5, fi % 5); wordmark(ImageDraw.Draw(im), 64, 70, WHITE, 40)
            draw(im, ImageDraw.Draw(im), lt)
            if lt < 0.12 and fi > 0:
                a = np.asarray(im).astype(np.float32); k2 = 0.25 * (1 - lt / 0.12)
                im = Image.fromarray(np.clip(a * (1 - k2) + np.array(LIME) * k2, 0, 255).astype(np.uint8))
            if p: p.stdin.write(im.tobytes())
            else: frames.append(im)
            fi += 1
    if p:
        p.stdin.close(); p.wait(); print("ok", out, fi / FPS)
    else:
        s = Image.new("RGB", (300 * len(frames), 533))
        for j, fr in enumerate(frames): s.paste(fr.resize((300, 533)), (j * 300, 0))
        s.save(out, quality=85); frames[0].save(HERE + "/frame0.jpg", quality=92); print("stills", out)


if __name__ == "__main__":
    # python reel.py out.mp4 "<crédito>"   |   python reel.py stills.jpg t1 t2 ...
    if len(sys.argv) > 2 and sys.argv[2][0].isdigit(): render(sys.argv[1], [float(x) for x in sys.argv[2:]])
    else: render(sys.argv[1] if len(sys.argv) > 1 else HERE + "/su_btxt_rave_tapes_mudo.mp4")
