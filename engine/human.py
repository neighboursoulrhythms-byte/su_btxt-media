"""Plantillas 'humanas' estilo revista impresa: serif, papel, fotos a sangre, sin pills ni barras."""
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
import numpy as np, random

W, H = 1080, 1350
FD = "/home/claude/fonts2/"
PAPER = (238, 233, 222)
INK = (24, 22, 20)
CREAM = (246, 241, 230)
SOFT = (120, 112, 100)


def F(k, s):
    return ImageFont.truetype(FD + {"serif": "is.ttf", "ital": "isi.ttf", "sans": "it.ttf", "sansb": "itb.ttf"}[k], s)


def wrap(d, text, font, maxw):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if d.textlength(t, font=font) <= maxw:
                line = t
            else:
                out.append(line); line = w
        out.append(line)
    return out


def grain(im, amt=7):
    a = np.asarray(im).astype(np.int16)
    n = np.random.default_rng(3).normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def photo(src, focus=(0.5, 0.5)):
    im = ImageOps.fit(Image.open(src).convert("RGB"), (W, H), Image.LANCZOS, centering=focus)
    im = grain(im, 6)
    a = np.asarray(im).astype(np.float32); y = np.linspace(0, 1, H)[:, None, None]
    m = np.clip((0.14 - y) / 0.14, 0, 1) * 0.55
    return Image.fromarray((a * (1 - m)).astype(np.uint8))


def fade(im, start=0.55, strength=0.78):
    a = np.asarray(im).astype(np.float32)
    y = np.linspace(0, 1, H)[:, None, None]
    m = np.clip((y - start) / (1 - start), 0, 1) ** 1.3 * strength
    return Image.fromarray((a * (1 - m)).astype(np.uint8))


def mark(d, col, i, n):
    d.text((64, 58), "su_btxt", font=F("sansb", 26), fill=col)
    if n:
        t = f"{i}/{n}"
        d.text((W - 64 - d.textlength(t, font=F("sans", 22)), 62), t, font=F("sans", 22), fill=col)


def rich(d, x, y, parts, maxw, size, col, lh=1.08):
    """parts: list of (text, italic?) -> dibuja con cambios a cursiva, hace wrap palabra a palabra"""
    words = []
    for t, it in parts:
        for w in t.split(" "):
            if w: words.append((w, it))
    cx, cy = x, y
    for w, it in words:
        f = F("ital" if it else "serif", size)
        ww = d.textlength(w + " ", font=f)
        if cx + d.textlength(w, font=f) > x + maxw:
            cx = x; cy += int(size * lh)
        d.text((cx, cy), w, font=f, fill=col)
        cx += ww
    return cy + int(size * lh)


def cover(src, out, parts, kicker, credit, n, focus=(0.5, 0.5), size=104):
    im = fade(photo(src, focus), 0.42, 0.85); d = ImageDraw.Draw(im)
    mark(d, CREAM, 1, n)
    # medimos altura del titular dibujando en falso
    tmp = Image.new("RGB", (W, H)); td = ImageDraw.Draw(tmp)
    h = rich(td, 64, 0, parts, W - 150, size, CREAM)
    y0 = H - 150 - h
    d.text((66, y0 - 54), kicker, font=F("sans", 27), fill=(225, 218, 204))
    rich(d, 64, y0, parts, W - 150, size, CREAM)
    d.text((66, H - 78), credit, font=F("sans", 19), fill=(190, 182, 168))
    im.save(out, quality=93)


def caption(src, out, text, credit, i, n, focus=(0.5, 0.5), size=46):
    im = fade(photo(src, focus), 0.6, 0.8); d = ImageDraw.Draw(im)
    mark(d, CREAM, i, n)
    f = F("serif", size)
    lines = wrap(d, text, f, W - 180)
    y = H - 120 - len(lines) * int(size * 1.15)
    for ln in lines:
        d.text((64, y), ln, font=f, fill=CREAM); y += int(size * 1.15)
    d.text((66, H - 78), credit, font=F("sans", 19), fill=(190, 182, 168))
    im.save(out, quality=93)


def paper(out, label, body, i, n, inset=None, inset_focus=(0.5, 0.5), tilt=-2.2, size=50, foot=""):
    im = Image.new("RGB", (W, H), PAPER); im = grain(im, 4); d = ImageDraw.Draw(im)
    mark(d, INK, i, n)
    y = 190
    d.text((66, y), label, font=F("ital", 44), fill=SOFT); y += 90
    for ln in wrap(d, body, F("serif", size), W - 150):
        d.text((64, y), ln, font=F("serif", size), fill=INK); y += int(size * 1.22)
    if inset:
        p = ImageOps.fit(Image.open(inset).convert("RGB"), (520, 400), Image.LANCZOS, centering=inset_focus)
        p = ImageOps.expand(p, border=18, fill=(250, 248, 242))
        sh = Image.new("RGBA", (p.width + 40, p.height + 40), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((20, 26, p.width + 20, p.height + 26), fill=(0, 0, 0, 70))
        sh = sh.filter(ImageFilter.GaussianBlur(10))
        sh.paste(p, (20, 20)); sh = sh.rotate(tilt, expand=True, resample=Image.BICUBIC)
        im.paste(sh, (W - sh.width - 40, H - sh.height - 90), sh)
    if foot:
        d.text((66, H - 78), foot, font=F("sans", 19), fill=SOFT)
    im.save(out, quality=93)
