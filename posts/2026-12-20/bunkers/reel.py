"""su_btxt · reel 20/12 · Bunkers Collective se despide (Lasociaciøn, 26/12). 1080x1920, fotos fijas."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/media/engine")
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


def para(d, text, y, col=(236, 232, 222), size=36, maxw=W - 140):
    f = F("ui", size); words = text.split(); line = ""
    for w in words:
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) > maxw: d.text((66, y), line, font=f, fill=col); y += int(size * 1.3); line = w
        else: line = t
    if line: d.text((66, y), line, font=f, fill=col)


def s1(im, d, lt):
    small(d, "MADRID · SÁBADO 26 DE DICIEMBRE", 950, col=LIME, size=34)
    head(im, "Bunkers Collective se despide *bailando* 13 horas.", 1330, 96, lt, anim=False)
    para(d, "Su quinto aniversario será su última noche.", 1360, size=38)


def s2(im, d, lt):
    head(im, "Empezaron un jueves de 2021, en *Siroco.*", 1330, 96, lt)
    if lt > 0.5: para(d, "La primera noche suya que guarda RA: 2 de diciembre, 41 apuntados.", 1360)


def s3(im, d, lt):
    head(im, "Desde 2024, su casa ha sido *Lasociaciøn.*", 1330, 96, lt)
    if lt > 0.5: para(d, "Allí han hecho 12 de sus 25 noches en RA.", 1360)


def s4(im, d, lt):
    head(im, "Por su *cabina* pasaron Eduardo de la Calle, Beatrice o Dorisburg.", 1330, 86, lt)
    if lt > 0.5: para(d, "Y Zarco, cofundador y residente, en 11 de sus 25 fichas.", 1360)


def s5(im, d, lt):
    head(im, "De 41 apuntados a *309.*", 1330, 104, lt)
    if lt > 0.5: para(d, "Su cuarto aniversario, hace un año, fue su noche con más gente apuntada en RA.", 1360)


def s6(im, d, lt):
    head(im, "Para el final, dos horas de directo desde *Georgia.*", 1330, 92, lt)
    if lt > 0.5: para(d, "Hamatsuki y skyra, residentes de Bassiani y HÖRROOM. Antes, el holandés nthng.", 1360)


def s7(im, d, lt):
    head(im, "Y cierra *Eli Verveine.*", 1330, 104, lt)
    if lt > 0.5: para(d, "«La descubrimos hace mucho y casi al instante supimos que un día cerraría nuestra celebración más importante».", 1360, size=34)


def s8(im, d, lt):
    head(im, "«Bailemos juntos una *última* vez».", 1330, 100, lt)
    if lt > 0.5: para(d, "Lasociaciøn, de 23:59 a 13:00. Las tres primeras tandas, agotadas.", 1360)


def end(im, d, lt):
    d.rectangle((0, 0, W, H), fill=LIME)
    f = F("head", 112); t = "Síguenos:"; d.text(((W - d.textlength(t, font=f)) / 2, 760), t, font=f, fill=BLACK)
    f2 = F("head", 120); t2 = "@su_btxt"; d.text(((W - d.textlength(t2, font=f2)) / 2, 900), t2, font=f2, fill=BLACK)
    f3 = F("ui", 34); t3 = "La letra pequeña de la música de club."; d.text(((W - d.textlength(t3, font=f3)) / 2, 1080), t3, font=f3, fill=BLACK)


def portrait(path, scale=1.15, y=300, wk=0.92):
    """foto pequeña o cuadrada nítida arriba, sobre su versión desenfocada"""
    src = Image.open(path).convert("RGB"); tw, th = int(W * scale), int(H * scale)
    r = th / src.height; bg = src.resize((int(src.width * r), th)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg.crop(((bg.width - tw) // 2, 0, (bg.width - tw) // 2 + tw, th)), lambda v: int(v * 0.42))
    r2 = tw * wk / src.width; fg = src.resize((int(src.width * r2), int(src.height * r2)), Image.LANCZOS)
    bg.paste(fg, ((tw - fg.width) // 2, int(y * scale)))
    return bg


scene(cover_fill(IMG + "zarco_sq.jpg", (0.5, 0.25), scale=1.15), 3.8, s1, 1.0, 1.05)
scene(framed(IMG + "first.jpg"), 3.6, s2, 1.0, 1.04)
scene(framed(IMG + "venue.jpg"), 3.4, s3, 1.0, 1.04)
scene(portrait(IMG + "f_edlc.jpg", y=230, wk=0.62), 3.8, s4, 1.0, 1.04)
scene(portrait(IMG + "f_4y.jpg", y=230, wk=0.6), 3.6, s5, 1.0, 1.04)
scene(portrait(IMG + "skyra.jpg", y=330), 3.8, s6, 1.0, 1.05)
scene(cover_fill(IMG + "eli_lg.jpg", (0.45, 0.4)), 4.4, s7, 1.0, 1.05)
scene(portrait(IMG + "flyer.jpg", y=230, wk=0.42), 3.8, s8, 1.0, 1.04)
scene(None, 1.8, end)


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
        render(HERE + "/su_btxt_bunkers.mp4")
