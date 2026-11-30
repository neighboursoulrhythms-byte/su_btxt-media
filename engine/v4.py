"""su_btxt v4 'radar': listas numeradas estilo revista-collage.
Titular Inter Display fino y grande, caja crema con texto en mayúsculas justificado y subrayado,
dos maquetas que se alternan: foto a sangre (A) y foto enmarcada sobre crema (B). Estrellitas dibujadas."""
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
import numpy as np, random

W, H = 1080, 1350
BG = (243, 240, 234)
INK = (22, 22, 22)
DARK = True
MONO = False
if DARK:
    BG = (12, 12, 12)
    INK = (245, 245, 240)
BOX = (212, 255, 58)
BOXINK = (14, 14, 14)
ID = "/usr/share/fonts/opentype/inter/"


def F(k, s):
    return ImageFont.truetype(ID + {"head": "InterDisplay-Regular.otf", "light": "InterDisplay-Light.otf",
                                    "box": "Inter-SemiBold.otf", "tiny": "Inter-Medium.otf"}[k], s)


def grain(im, amt=5):
    a = np.asarray(im).astype(np.int16)
    n = np.random.default_rng(7).normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def fit(src, size, focus=(0.5, 0.5)):
    from kit import bw
    im = ImageOps.fit(Image.open(src).convert("RGB"), size, Image.LANCZOS, centering=focus)
    return bw(im) if MONO else im


def words_wrap(d, text, font, maxw):
    lines, line = [], []
    for w in text.split():
        t = " ".join(line + [w])
        if d.textlength(t, font=font) <= maxw or not line:
            line.append(w)
        else:
            lines.append(line); line = [w]
    lines.append(line)
    return lines


def box_h(w, paras, size=27, pad=22):
    d = ImageDraw.Draw(Image.new("RGB", (10, 10))); f = F("box", size); lh = int(size * 1.18)
    n = sum(len(words_wrap(d, p.upper(), f, w - 2 * pad)) for p in paras)
    return pad * 2 + n * lh + (len(paras) - 1) * lh


def textbox(im, x, y, w, paras, size=27, pad=22):
    """caja crema con texto en MAYÚSCULAS, justificado y subrayado (última línea de cada párrafo, a la izquierda)"""
    d = ImageDraw.Draw(im); f = F("box", size); lh = int(size * 1.18)
    blocks = []
    for p in paras:
        blocks.append(words_wrap(d, p.upper(), f, w - 2 * pad))
    hgt = pad * 2 + sum(len(b) for b in blocks) * lh + (len(blocks) - 1) * lh
    d.rectangle((x, y, x + w, y + hgt), fill=BOX)
    cy = y + pad
    for bi, b in enumerate(blocks):
        for li, ws in enumerate(b):
            last = li == len(b) - 1
            tw = sum(d.textlength(t, font=f) for t in ws)
            gap = d.textlength(" ", font=f) if (last or len(ws) == 1) else (w - 2 * pad - tw) / (len(ws) - 1)
            cx = x + pad
            for t in ws:
                d.text((cx, cy), t, font=f, fill=BOXINK)
                tl = d.textlength(t, font=f)
                end = cx + tl + (gap if t != ws[-1] else 0)
                d.line((cx, cy + size + 3, end, cy + size + 3), fill=BOXINK, width=2)
                cx += tl + gap
            cy += lh
        cy += lh
    return hgt


def star(d, cx, cy, r, col, thin=0.18):
    pts = []
    for k in range(8):
        ang = np.pi / 4 * k - np.pi / 2
        rr = r if k % 2 == 0 else r * thin
        pts.append((cx + rr * np.cos(ang), cy + rr * np.sin(ang)))
    d.polygon(pts, fill=col)


def sparkle(im, seed, n=3, area=None, cols=((255, 255, 255), (212, 255, 58))):
    rnd = random.Random(seed); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = area or (40, 160, W - 40, 700)
    for _ in range(n):
        star(d, rnd.randint(x0, x1), rnd.randint(y0, y1), rnd.randint(14, 34), rnd.choice(cols))


def head(d, x, y, text, size, col, maxw=W - 110):
    f = F("head", size)
    lines = []
    for para in text.split("\n"):
        lines += [" ".join(l) for l in words_wrap(d, para, f, maxw)]
    for ln in lines:
        d.text((x, y), ln, font=f, fill=col); y += int(size * 1.02)
    return y


def mark(d, col):
    from kit import wordmark
    wordmark(d, W - 175, H - 66, col=(245, 245, 240), size=30)


def layout_a(src, out, title, paras, credit="", focus=(0.5, 0.5), tsize=96, seed=1, stars=3):
    """foto a sangre hasta 1180, franja crema abajo; titular blanco arriba; caja abajo-derecha"""
    im = Image.new("RGB", (W, H), BG)
    p = fit(src, (W, 1180), focus)
    a = np.asarray(p).astype(np.float32); yy = np.linspace(0, 1, 1180)[:, None, None]
    p = Image.fromarray((a * (1 - np.clip((0.3 - yy) / 0.3, 0, 1) * 0.35)).astype(np.uint8))
    im.paste(grain(p), (0, 0))
    if stars: sparkle(im, seed, stars, (W - 260, 40, W - 50, 110))
    d = ImageDraw.Draw(im)
    head(d, 58, 120, title, tsize, (250, 250, 247))
    bw = 560
    hgt = box_h(bw, paras)
    textbox(im, W - bw - 40, H - 100 - hgt, bw, paras)
    d = ImageDraw.Draw(im)
    if credit: d.text((40, H - 52), credit, font=F("tiny", 19), fill=(160, 160, 155))
    mark(d, INK)
    im.save(out, quality=93)


def layout_b(src, out, title, paras, credit="", focus=(0.5, 0.5), tsize=96, seed=2, stars=2):
    """fondo crema, titular negro arriba, foto enmarcada a la izquierda y caja montada a la derecha"""
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    y = head(d, 40, 70, title, tsize, INK, W - 80)
    top = max(y + 20, 300)
    ph = H - top - 110
    p = fit(src, (800, ph), focus)
    im.paste(grain(p), (40, top))
    if stars: sparkle(im, seed, stars, (870, top + 10, W - 50, top + 150))
    bw = 470
    textbox(im, W - bw - 40, top + int(ph * 0.22), bw, paras, size=26)
    d = ImageDraw.Draw(im)
    if credit: d.text((40, H - 52), credit, font=F("tiny", 19), fill=(160, 160, 155))
    mark(d, (110, 105, 98))
    im.save(out, quality=93)
