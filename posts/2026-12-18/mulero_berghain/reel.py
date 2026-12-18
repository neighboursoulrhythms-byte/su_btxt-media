"""su_btxt · reel 18/12 · Oscar Mulero en Klubnacht ID (lo que la gente pregunta en Berghain). 1080x1920, fotos fijas."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/su_btxt-media/engine")
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import kit
from kit import LIME, BLACK, WHITE, F, wordmark, grain

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = HERE + "/img/"


def cover_fill(path, focus=(0.5, 0.5), scale=1.15, bwimg=False):
    """foto a pantalla completa con margen para el zoom; fondo desenfocado si la foto es pequeña"""
    src = Image.open(path).convert("RGB")
    if bwimg: src = src.convert("L").convert("RGB")
    tw, th = int(W * scale), int(H * scale)
    r = max(tw / src.width, th / src.height)
    big = src.resize((int(src.width * r) + 1, int(src.height * r) + 1), Image.LANCZOS)
    x0 = int((big.width - tw) * focus[0]); y0 = int((big.height - th) * focus[1])
    return big.crop((x0, y0, x0 + tw, y0 + th))


def framed(path, scale=1.15):
    """portada de disco: cuadrado nítido sobre su propia versión desenfocada"""
    src = Image.open(path).convert("RGB"); tw, th = int(W * scale), int(H * scale)
    bg = src.resize((th, th)).filter(ImageFilter.GaussianBlur(40)).crop(((th - tw) // 2, 0, (th - tw) // 2 + tw, th))
    bg = Image.eval(bg, lambda v: int(v * 0.45))
    s = int(880 * scale); sq = src.resize((s, s), Image.LANCZOS)
    bg.paste(sq, ((tw - s) // 2, int(300 * scale)))
    return bg


def wide(path, scale=1.15, y=330, bwimg=False):
    """foto apaisada entera en la mitad de arriba, sobre su versión desenfocada"""
    src = Image.open(path).convert("RGB")
    if bwimg: src = src.convert("L").convert("RGB")
    tw, th = int(W * scale), int(H * scale)
    r = th / src.height; bg = src.resize((int(src.width * r), th)).filter(ImageFilter.GaussianBlur(45))
    bg = Image.eval(bg.crop(((bg.width - tw) // 2, 0, (bg.width - tw) // 2 + tw, th)), lambda v: int(v * 0.4))
    r2 = tw * 1.25 / src.width; fg = src.resize((int(src.width * r2), int(src.height * r2)), Image.LANCZOS)
    bg.paste(fg, ((tw - fg.width) // 2, int(y * scale)))
    return bg


def shade(im):
    a = np.asarray(im).astype(np.float32); y = np.linspace(0, 1, H)[:, None, None]
    m = np.clip((0.12 - y) / 0.12, 0, 1) * 0.5 + np.clip((y - 0.42) / 0.58, 0, 1) ** 1.2 * 0.86
    return Image.fromarray((a * (1 - m)).astype(np.uint8))


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def head(im, text, y_bottom, size, lt, delay=0.0, anim=True):
    k = 1.0 if not anim else ease((lt - delay) / 0.35)
    if k <= 0: return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    kit.headline(layer, 64, y_bottom, text, size, maxw=W - 130)
    if k < 1:
        layer.putalpha(layer.split()[3].point(lambda v: int(v * k)))
    im.paste(layer, (0, int((1 - k) * 60)), layer)


def small(d, text, y, col=(236, 232, 222), size=36):
    d.text((66, y), text, font=F("ui", size), fill=col)


SC = []
def scene(base, dur, draw, zoom_from=1.0, zoom_to=1.06, pan=(0.5, 0.5)): SC.append((base, dur, draw, zoom_from, zoom_to, pan))


def s1(im, d, lt):
    small(d, "BERLÍN · BERGHAIN", 1050, col=LIME, size=34)
    head(im, "En Berghain suena *Mulero.*", 1300, 118, lt, anim=False)
    small(d, "Lo dicen los que estaban en la pista.", 1330, size=38)


def s2(im, d, lt):
    head(im, "Dentro no se graba. Al día siguiente, se pregunta.", 1330, 96, lt)
    if lt > 0.5: small(d, "En Reddit, cada semana: «¿qué era ese tema?»", 1360, size=36)


def s3(im, d, lt):
    head(im, "Una web lo ha juntado: 220 noches, 5.251 temas.", 1330, 96, lt)
    if lt > 0.5: small(d, "Klubnacht ID. Independiente, sin relación con el club.", 1360, size=34)


def s4(im, d, lt):
    head(im, "Contamos a los españoles. *Mulero* gana de calle.", 1330, 96, lt)
    if lt > 0.5: small(d, "18 veces, en 17 noches. Psyk, 10. Kwartz, 7.", 1360, size=36)


def s5(im, d, lt):
    head(im, "El que más se pregunta: «Take The Pleasures From The Serpent».", 1500, 80, lt)
    if lt > 0.5: small(d, "Warm Up, 2024. En cinco noches distintas.", 1530, size=36)


def s6(im, d, lt):
    head(im, "Lo pincharon Ben Klock, Dasha Rush y Developer.", 1330, 96, lt)
    if lt > 0.5: small(d, "Según los hilos de esas noches.", 1360, size=36)


def s7(im, d, lt):
    head(im, "Lo cuentan los que estaban *dentro.*", 1330, 108, lt)


def end(im, d, lt):
    d.rectangle((0, 0, W, H), fill=LIME)
    f = F("head", 112); t = "Síguenos:"; d.text(((W - d.textlength(t, font=f)) / 2, 760), t, font=f, fill=BLACK)
    f2 = F("head", 120); t2 = "@su_btxt"; d.text(((W - d.textlength(t2, font=f2)) / 2, 900), t2, font=f2, fill=BLACK)
    f3 = F("ui", 34); t3 = "La letra pequeña de la música de club."; d.text(((W - d.textlength(t3, font=f3)) / 2, 1080), t3, font=f3, fill=BLACK)


BH = cover_fill(IMG + "bh_club.jpg", (0.3, 0.5), scale=1.15)
AER = cover_fill(IMG + "bh_news.png", (0.55, 0.5))
AER2 = cover_fill(IMG + "bh_news.png", (0.25, 0.5), scale=1.35)
MU = cover_fill(IMG + "mulero600.jpg", (0.55, 0.2))
CV = framed(IMG + "cover600.jpg")
MU2 = cover_fill(IMG + "mulero600.jpg", (0.6, 0.1), scale=1.4)
BH2 = cover_fill(IMG + "bh_club.jpg", (0.8, 0.5), scale=1.3)

scene(MU, 3.6, s1, 1.0, 1.05)
scene(AER, 3.4, s2, 1.0, 1.06)
scene(wide(IMG + "bh_club.jpg"), 3.4, s3, 1.0, 1.05)
scene(MU2, 3.8, s4, 1.0, 1.07)
scene(CV, 3.8, s5, 1.0, 1.04)
scene(wide(IMG + "bh_news.png", y=280), 3.6, s6, 1.05, 1.0)
scene(BH, 3.0, s7, 1.0, 1.05)
scene(None, 1.6, end)


def frame_of(base, lt, dur, z0, z1):
    z = z0 + (z1 - z0) * lt / dur
    bw_, bh_ = base.size; cw, ch = int(W * 1.15 / z * (bw_ / (W * 1.15))), int(H * 1.15 / z * (bh_ / (H * 1.15)))
    cw, ch = min(cw, bw_), min(ch, bh_)
    x0, y0 = (bw_ - cw) // 2, (bh_ - ch) // 2
    return base.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)


def render(out, stills=None):
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", out], stdin=subprocess.PIPE)
    want = set(int(round(s * FPS)) for s in (stills or [])); frames = []; fi = 0
    for base, dur, draw, z0, z1, pan in SC:
        n = int(round(dur * FPS))
        for k in range(n):
            lt = k / FPS
            if base is None:
                im = Image.new("RGB", (W, H), LIME)
            else:
                im = shade(frame_of(base, lt, dur, z0 * 1.0, z1))
                im = grain(im, 5, fi % 5)
            d = ImageDraw.Draw(im)
            if base is not None: wordmark(d, 64, 140, WHITE, 40)
            draw(im, ImageDraw.Draw(im), lt)
            if lt < 0.12 and fi > 0:
                a = np.asarray(im).astype(np.float32); k2 = 0.25 * (1 - lt / 0.12)
                im = Image.fromarray(np.clip(a * (1 - k2) + np.array(LIME) * k2, 0, 255).astype(np.uint8))
            if p: p.stdin.write(im.tobytes())
            elif fi in want: frames.append(im)
            fi += 1
    if p:
        p.stdin.close(); p.wait(); print("ok", out, fi / FPS)
    else:
        s = Image.new("RGB", (300 * len(frames), 533))
        for j, fr in enumerate(frames): s.paste(fr.resize((300, 533)), (j * 300, 0))
        s.save(out, quality=85); print("stills", out)
        frames[0].save(HERE + "/frame0.jpg", quality=92)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        render(sys.argv[1], [float(x) for x in sys.argv[2:]])
    else:
        render(HERE + "/su_btxt_mulero_berghain.mp4")
