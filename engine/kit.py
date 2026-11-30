"""su_btxt KIT v5 — identidad fija + 4 plantillas.
Constantes de marca en TODAS las piezas:
  · wordmark "su_btxt" arriba-izquierda con el guion bajo en lima
  · lima #D4FF3A como único color de acento (subrayado-marcador de 1-3 palabras)
  · titulares Bricolage Grotesque 800 en minúscula normal; textos Inter
  · foto/vídeo a sangre con grano suave
Plantillas:
  T1 portada   — noticia: foto a sangre + titular abajo con palabras marcadas en lima
  T2 dump      — crónica/galería: fotos limpias, solo una etiqueta negra pequeña
  T3 charla    — meme/conversación: franja blanca arriba con texto tipo post, foto debajo
  T4 radar     — listas: ver v4.py (numerado, caja crema)
"""
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
import numpy as np

W, H = 1080, 1350
LIME = (212, 255, 58)
BLACK = (14, 14, 14)
WHITE = (255, 255, 255)
FD = "/home/claude/fonts2/"
ID = "/usr/share/fonts/opentype/inter/"


def F(k, s):
    path = {"head": FD + "bric8.ttf", "head6": FD + "bric6.ttf", "ui": ID + "Inter-SemiBold.otf",
            "uim": ID + "Inter-Medium.otf", "post": ID + "Inter-Medium.otf"}[k]
    return ImageFont.truetype(path, s)


def grain(im, amt=6, seed=3):
    a = np.asarray(im).astype(np.int16)
    n = np.random.default_rng(seed).normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def warm(im, k=0.04):
    a = np.asarray(im).astype(np.float32)
    a[..., 0] *= 1 + k; a[..., 2] *= 1 - k
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def fit(src, size, focus=(0.5, 0.5)):
    return ImageOps.fit(Image.open(src).convert("RGB"), size, Image.LANCZOS, centering=focus)


def shade(im, top=0.16, bottom=0.45, tk=0.45, bk=0.85):
    a = np.asarray(im).astype(np.float32); h = a.shape[0]
    y = np.linspace(0, 1, h)[:, None, None]
    m = np.clip((top - y) / top, 0, 1) * tk + np.clip((y - (1 - bottom)) / bottom, 0, 1) ** 1.4 * bk
    return Image.fromarray((a * (1 - np.clip(m, 0, 0.92))).astype(np.uint8))


def wordmark(d, x=56, y=52, col=WHITE, size=34):
    f = F("head", size)
    d.text((x, y), "su", font=f, fill=col)
    wx = x + d.textlength("su", font=f)
    # guion bajo lima como bloque
    d.rectangle((wx + 2, y + size * 0.86, wx + size * 0.55, y + size * 0.98), fill=LIME)
    d.text((wx + size * 0.6, y), "btxt", font=f, fill=col)


def tag(d, text, right=True, y=56):
    f = F("ui", 22); tw = d.textlength(text, font=f)
    x = W - 56 - tw - 24 if right else 56
    d.rectangle((x, y, x + tw + 24, y + 38), fill=BLACK)
    d.text((x + 12, y + 7), text, font=f, fill=WHITE)


def lines_of(d, text, f, maxw):
    """texto con *marcas* → lista de líneas; cada línea lista de (palabra, marcada)"""
    toks, mark = [], False
    for w in text.split(" "):
        m0 = w.startswith("*"); m1 = w.endswith("*")
        if m0: mark = True
        toks.append((w.strip("*"), mark))
        if m1: mark = False
    out, line = [], []
    for t in toks:
        trial = " ".join(x for x, _ in line + [t])
        if line and d.textlength(trial, font=f) > maxw:
            out.append(line); line = [t]
        else:
            line.append(t)
    out.append(line)
    return out


def headline(im, x, y_bottom, text, size, maxw=W - 120, col=WHITE):
    d = ImageDraw.Draw(im); f = F("head", size); lh = int(size * 1.0)
    ls = []
    for para in text.split("\n"):
        ls += lines_of(d, para, f, maxw)
    y = y_bottom - len(ls) * lh
    sp = d.textlength(" ", font=f)
    for line in ls:
        cx = x
        # marcador lima detrás de las palabras marcadas (tramos continuos)
        for i, (w, m) in enumerate(line):
            wl = d.textlength(w, font=f)
            if m:
                ext = sp if (i + 1 < len(line) and line[i + 1][1]) else 0
                d.rectangle((cx - 6, y + size * 0.18, cx + wl + ext + 6, y + size * 1.02), fill=LIME)
            cx += wl + sp
        cx = x
        for w, m in line:
            d.text((cx, y), w, font=f, fill=BLACK if m else col)
            cx += d.textlength(w, font=f) + sp
        y += lh
    return y_bottom - len(ls) * lh


def credit(d, text, col=(215, 210, 200)):
    d.text((56, H - 62), text, font=F("uim", 19), fill=col)


# ---------- T1 PORTADA ----------
def t1(src, out, title, kicker="", tagtxt="", cred="", focus=(0.5, 0.5), size=96):
    im = shade(grain(warm(fit(src, (W, H), focus))), bk=0.88)
    d = ImageDraw.Draw(im); wordmark(d)
    if tagtxt: tag(d, tagtxt)
    top = headline(im, 56, H - 120, title, size)
    if kicker:
        d.text((58, top - 50), kicker, font=F("ui", 26), fill=(240, 236, 226))
    credit(d, cred)
    im.save(out, quality=93)


# ---------- T2 DUMP ----------
def t2(src, out, label="", cred="", focus=(0.5, 0.5), first=False, title=""):
    im = grain(warm(fit(src, (W, H), focus)))
    if first or cred:
        im = shade(im, bottom=0.25 if not first else 0.4, bk=0.55 if not first else 0.8)
    d = ImageDraw.Draw(im); wordmark(d)
    if label: tag(d, label)
    if first and title:
        headline(im, 56, H - 120, title, 78)
    if cred: credit(d, cred)
    im.save(out, quality=93)


# ---------- T3 CHARLA (meme / conversación) ----------
def t3(src, out, post, cred="", focus=(0.5, 0.5), handle="su_btxt"):
    im = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(im)
    f = F("post", 46)
    ls = []
    for para in post.split("\n"):
        ls += [" ".join(w for w, _ in l) for l in lines_of(d, para, f, W - 140)]
    band = 150 + len(ls) * 58 + 40
    # cabecera tipo post: avatar + nombre
    d.ellipse((56, 50, 116, 110), fill=LIME)
    d.text((72, 57), "s_", font=F("head", 36), fill=BLACK)
    d.text((132, 56), handle, font=F("ui", 28), fill=BLACK)
    d.text((132, 90), "ahora", font=F("uim", 22), fill=(130, 130, 130))
    y = 150
    for ln in ls:
        d.text((58, y), ln, font=f, fill=BLACK); y += 58
    p = grain(warm(fit(src, (W, H - band), focus)), 5)
    im.paste(p, (0, band))
    if cred:
        dd = ImageDraw.Draw(im); credit(dd, cred, (235, 230, 220))
    im.save(out, quality=93)


# ---------- v5.1: blanco y negro de la casa + meme clásico ----------
def bw(im, contrast=1.18):
    from PIL import ImageEnhance
    g = ImageOps.grayscale(im).convert("RGB")
    return ImageEnhance.Contrast(g).enhance(contrast)


def t1(src, out, title, kicker="", tagtxt="", cred="", focus=(0.5, 0.5), size=96, mono=False):
    base = fit(src, (W, H), focus)
    base = bw(base) if mono else warm(base)
    im = shade(grain(base), bk=0.88)
    d = ImageDraw.Draw(im); wordmark(d)
    if tagtxt: tag(d, tagtxt)
    top = headline(im, 56, H - 120, title, size)
    if kicker:
        d.text((58, top - 50), kicker, font=F("ui", 26), fill=(240, 236, 226))
    credit(d, cred)
    im.save(out, quality=93)


def t2(src, out, label="", cred="", focus=(0.5, 0.5), first=False, title="", mono=None):
    mono = False if mono is None else mono
    base = fit(src, (W, H), focus)
    im = grain(bw(base) if mono else warm(base))
    if first or cred:
        im = shade(im, bottom=0.25 if not first else 0.4, bk=0.55 if not first else 0.8)
    d = ImageDraw.Draw(im); wordmark(d)
    if label: tag(d, label)
    if first and title:
        headline(im, 56, H - 120, title, 84)
    if cred: credit(d, cred)
    im.save(out, quality=93)


def t3(src, out, post, cred="", focus=(0.5, 0.5)):
    """meme clásico: franja blanca arriba con el texto, foto debajo, marca pequeña abajo"""
    im = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(im)
    f = F("post", 50)
    ls = []
    for para in post.split("\n"):
        ls += [" ".join(w for w, _ in l) for l in lines_of(d, para, f, W - 120)]
    band = 64 + len(ls) * 64 + 48
    y = 64
    for ln in ls:
        d.text((58, y), ln, font=f, fill=BLACK); y += 64
    p = grain(warm(fit(src, (W, H - band), focus)), 5)
    im.paste(p, (0, band))
    d = ImageDraw.Draw(im)
    wordmark(d, W - 190, H - 70, WHITE, 32)
    if cred: d.text((56, H - 62), cred, font=F("uim", 19), fill=(235, 230, 220))
    im.save(out, quality=93)


# ---------- STORIES 1080x1920 ----------
SW, SH = 1080, 1920
def story(src, out, title="", sub="", focus=(0.5, 0.5), sticker="NUEVO POST", cred=""):
    """story vertical: foto a sangre en color, pegatina negra, titular con marcador lima"""
    base = grain(warm(ImageOps.fit(Image.open(src).convert("RGB"), (SW, SH), Image.LANCZOS, centering=focus)))
    a = np.asarray(base).astype(np.float32); y = np.linspace(0, 1, SH)[:, None, None]
    m = np.clip((0.14 - y) / 0.14, 0, 1) * 0.5 + np.clip((y - 0.5) / 0.5, 0, 1) ** 1.4 * 0.85
    im = Image.fromarray((a * (1 - m)).astype(np.uint8)); d = ImageDraw.Draw(im)
    wordmark(d, 64, 140, WHITE, 40)
    if sticker:
        f = F("ui", 30); tw = d.textlength(sticker, font=f)
        d.rectangle((64, SH - 760, 64 + tw + 36, SH - 760 + 54), fill=LIME)
        d.text((82, SH - 760 + 10), sticker, font=f, fill=BLACK)
    if title:
        global H
        H0 = H; H = SH
        headline(im, 64, SH - 330, title, 92, maxw=SW - 130)
        H = H0
    if sub:
        d.text((66, SH - 290), sub, font=F("ui", 34), fill=(240, 236, 226))
    if cred: d.text((66, SH - 210), cred, font=F("uim", 22), fill=(210, 205, 195))
    im.save(out, quality=92)


def t3txt(out, post, bg=LIME, small=""):
    """meme de solo texto (formato 'post de texto' / notas): fondo de color, texto negro grande en minúscula"""
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    f = F("post", 66)
    ls = []
    for para in post.split("\n"):
        ls += [" ".join(w for w, _ in l) for l in lines_of(d, para, f, W - 150)] + [""]
    ls = ls[:-1]
    y = (H - len(ls) * 84) // 2 - 30
    for ln in ls:
        d.text((72, y), ln, font=f, fill=BLACK); y += 84
    wordmark(d, 72, H - 110, BLACK, 36)
    if bg == LIME:
        f = F('head', 36); wx = 72 + d.textlength('su', font=f)
        d.rectangle((wx + 2, H - 110 + 36 * 0.86, wx + 36 * 0.55, H - 110 + 36 * 0.98), fill=BLACK)
    if small: d.text((W - 72 - d.textlength(small, font=F("uim", 22)), H - 100), small, font=F("uim", 22), fill=(40, 40, 40))
    im.save(out, quality=93)
