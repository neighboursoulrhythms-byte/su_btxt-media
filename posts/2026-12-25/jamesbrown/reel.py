"""su_btxt · reel 25/12 · 20 años sin James Brown: Funky Drummer, Stubblefield y Krivit. 1080x1920. Sin música (la pone Diego)."""
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + "/../../.."); IMG = HERE + "/img/"
sys.path.insert(0, ROOT + "/engine")
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import kit
from kit import LIME, BLACK, WHITE, F, wordmark, grain

W, H, FPS = 1080, 1920, 30
S = 1.06  # margen para zoom
PH = 1270  # alto de la foto; debajo, negro para el texto


def full(path):
    """foto a sangre: altura completa, el ancho sobrante se usa para el paneo"""
    src = Image.open(path).convert("RGB"); r = max(PH * S / src.height, W * S / src.width)
    im = src.resize((int(src.width * r) + 1, int(src.height * r) + 1), Image.LANCZOS)
    out = Image.new("RGB", (im.width, int(H * S)), (8, 8, 10)); out.paste(im, (0, 0)); return out


def poster(path, y=190, wk=0.70):
    src = Image.open(path).convert("RGB"); tw, th = int(W * S), int(H * S)
    r = th / src.height; bg = src.resize((int(src.width * r), th)).filter(ImageFilter.GaussianBlur(50))
    bg = Image.eval(bg.crop(((bg.width - tw) // 2, 0, (bg.width - tw) // 2 + tw, th)), lambda v: int(v * 0.32))
    fw = int(tw * wk); fg = src.resize((fw, int(src.height * fw / src.width)), Image.LANCZOS)
    bg.paste(fg, ((tw - fw) // 2, int(y * S))); return bg


def window(base, u, x0, x1, z0, z1):
    z = z0 + (z1 - z0) * u; cw, ch = W * S / z, H * S / z
    cx = (x0 + (x1 - x0) * u) * (base.width - W * S) + W * S / 2; cy = base.height / 2
    l = min(max(cx - cw / 2, 0), base.width - cw); t = 0
    return base.resize((W, H), Image.BILINEAR, box=(max(l, 0), t, min(l + cw, base.width), min(t + ch, base.height)))


def shade(im, start=0.46, k=0.96):
    a = np.asarray(im).astype(np.float32); y = np.linspace(0, 1, H)[:, None, None]
    m = np.clip((0.14 - y) / 0.14, 0, 1) * 0.5 + np.clip((y - start) / (0.655 - start), 0, 1) ** 1.1 * k
    return Image.fromarray((a * (1 - np.clip(m, 0, 0.97))).astype(np.uint8))


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def head(im, text, yb, size, lt, anim=True):
    k = ease(lt / 0.35) if anim else 1.0
    if k <= 0: return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); kit.headline(layer, 64, yb, text, size, maxw=W - 130)
    if k < 1: layer.putalpha(layer.split()[3].point(lambda v: int(v * k)))
    im.paste(layer, (0, int((1 - k) * 50)), layer)


def para(d, text, y=1396, size=40, maxw=W - 150):
    f = F("ui", size); line = ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) > maxw: d.text((66, y), line, font=f, fill=(240, 236, 226)); y += int(size * 1.3); line = w
        else: line = t
    d.text((66, y), line, font=f, fill=(240, 236, 226))


def card(title, sub, size=100, kicker=None, first=False):
    def draw(im, lt):
        d = ImageDraw.Draw(im)
        head(im, title, 1370, size, lt, anim=not first)
        if first or lt > 0.45: para(d, sub)
        if kicker:
            n = len(kit.lines_of(d, title, F("head", size), W - 130)); d.text((66, 1370 - n * size - 62), kicker, font=F("ui", 34), fill=LIME)
    return draw


def end(im, lt):
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, H), fill=LIME)
    for t, s, y, k in (("Síguenos:", 112, 760, "head"), ("@su_btxt", 120, 900, "head"), ("La letra pequeña de la música de club.", 34, 1080, "ui")):
        f = F(k, s); d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=BLACK)


# (base, duración, dibujo, paneo x0→x1, zoom z0→z1)
SC = [
    (full(IMG + "hamburg.jpg"), 6.2, card("James Brown murió hace 20 años, pero su *batería* sigue sonando cada noche.", "Murió el día de Navidad de 2006 en Atlanta, con 73 años. Desde entonces su música no ha dejado de sonar en las cabinas, aunque muchas veces lo haga a trozos.", 80, "JAMES BROWN · 20 AÑOS · FUNK", True), 0.45, 0.55, 1.0, 1.05),
    (poster(IMG + "fd7.jpg", y=230, wk=0.78), 6.4, card("El break más famoso de su carrera no lo tocó *él.*", "Lo tocó su batería, Clyde Stubblefield, en «Funky Drummer», que grabaron en Cincinnati en noviembre de 1969. Y su nombre ni siquiera aparecía en el single.", 80), 0.5, 0.5, 1.0, 1.04),
    (poster(IMG + "jb_discogs.jpg", y=260, wk=0.92), 6.2, card("WhoSampled encuentra ese mismo break en 2.288 *canciones.*", "Va de Public Enemy a Dr. Dre, y lo contamos el día de Navidad. Con los años, a Stubblefield se le acabó conociendo como el batería más sampleado del mundo.", 80), 0.5, 0.5, 1.0, 1.04),
    (full(IMG + "anefo77.jpg"), 6.2, card("En 1971, James Brown le regaló sus promos a un *chaval* de Nueva York.", "Se llamaba Danny Krivit y con el tiempo acabaría pinchando en Body & Soul, la fiesta neoyorquina que arrancó en 1996.", 80), 0.35, 0.6, 1.0, 1.04),
    (poster(IMG + "jungle_us.jpg", y=230, wk=0.78), 6.4, card("Quince años después, aquel chaval estiró el break para la *pista.*", "Krivit firmó la «Bonus Beat Reprise» de «In The Jungle Groove», el recopilatorio de 1986: casi tres minutos solo de batería, una herramienta perfecta para mezclar.", 80), 0.5, 0.5, 1.0, 1.04),
    (full(IMG + "hamburg.jpg"), 6.2, card("En total, WhoSampled le cuenta a James Brown 19.607 *samples.*", "Esta noche alguien volverá a pinchar ese break en algún club, y es muy posible que buena parte de la pista no sepa de quién es.", 80), 0.9, 0.75, 1.04, 1.1),
    (None, 2.2, end, 0, 0, 1, 1),
]
DUR = sum(s[1] for s in SC)


def frame(k):
    t = k / FPS; acc = 0
    for i, (b, dur, draw, x0, x1, z0, z1) in enumerate(SC):
        if t < acc + dur - 1e-6 or i == len(SC) - 1: break
        acc += dur
    lt = t - acc
    if b is None: im = Image.new("RGB", (W, H), LIME); draw(im, lt); return im
    im = grain(shade(window(b, lt / dur, x0, x1, z0, z1)), 4, 3)
    wordmark(ImageDraw.Draw(im), 64, 140, WHITE, 40); draw(im, lt); return im


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = []; a = 0
        for s in SC: ts.append(a + min(1.6, s[1] - 0.2)); a += s[1]
        ts[0] = 0; sh = Image.new("RGB", (450 * 4, 800 * 2))
        for j, x in enumerate(ts): sh.paste(frame(int(x * FPS)).resize((450, 800)), (j % 4 * 450, j // 4 * 800))
        sh.save(HERE + "/stills.jpg", quality=85); frame(0).save(HERE + "/cover.jpg", quality=92); print(DUR)
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "7M", "-bufsize", "14M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                              "-t", str(DUR), "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
        for k in range(int(round(DUR * FPS))): p.stdin.write(frame(k).tobytes())
        p.stdin.close(); p.wait(); print(p.returncode, DUR)
