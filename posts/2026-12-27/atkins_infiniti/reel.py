"""su_btxt · reel dom 27/12 · Juan Atkins e «Infiniti Collection» (Tresor, 30/10/2026): salió el viernes, él murió el domingo.
1080x1920. Fotos de prensa de RA (perfil y noticia) y portada oficial de Tresor (Bandcamp). Base propia engine/techno.py (dub)."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/media/engine")
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import kit
from kit import LIME, BLACK, WHITE, F, wordmark, grain

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = HERE + "/img/"
VID = "/home/claude/su_btxt-banco/videos/"
CREDITO = None  # base propia: sin crédito


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def load(name, box, focus=(0.5, 0.5)):
    return ImageOps.fit(Image.open(IMG + name).convert("RGB"), box, Image.LANCZOS, centering=focus)


# imágenes base
FACE = load("atkins_ra_news.png", (1080, 1240), (0.5, 0.35))       # primer plano
BODY = load("atkins_ra_perfil.jpg", (1080, 1240), (0.5, 0.45))     # cuerpo entero
COVER = load("infiniti_collection_2026.jpg", (1080, 1080))
COVER_D = Image.open(IMG + "infiniti_collection_2026.jpg").convert("RGB").crop((60, 330, 900, 1170)).resize((1080, 1080), Image.LANCZOS)  # detalle de la portada
LABEL = load("infiniti_collection_1996_tresor48.jpg", (1080, 1080), (0.5, 0.5))  # galleta del 12" de 1996 (Discogs)
_b = Image.open(IMG + "atkins_ra_perfil.jpg").convert("RGB"); BODY2 = ImageOps.fit(_b.crop((880, 120, 1680, 1440)), (1080, 1240), Image.LANCZOS, centering=(0.5, 0.2))


def plate(src, lt, dur, top=150, zoom=0.05, dark=False):
    """foto arriba con fundido a negro hacia el texto"""
    im = Image.new("RGB", (W, H), BLACK)
    z = 1 + zoom * lt / dur; w, h = src.size; cw, ch = int(w / z), int(h / z)
    p = src.crop(((w - cw) // 2, (h - ch) // 2, (w - cw) // 2 + cw, (h - ch) // 2 + ch)).resize((w, h))
    a = np.asarray(p).astype(np.float32)
    if dark: a *= 0.78
    y = np.linspace(0, 1, h)[:, None, None]
    m = np.clip((y - 0.55) / 0.45, 0, 1) ** 1.3
    a = a * (1 - m) + np.array(BLACK) * m
    im.paste(Image.fromarray(a.astype(np.uint8)), (0, top))
    return im


class Clip:
    def __init__(self, f, start, dur):
        self.n = int(round(dur * FPS))
        vf = (f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=contrast=1.06:saturation=0.9")
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(start), "-i", VID + f, "-t", str(dur + 0.4),
                                   "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-an", "-"], stdout=subprocess.PIPE)
        self.last = None

    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombuffer("RGB", (W, H), b)
        a = np.asarray(self.last).astype(np.float32); y = np.linspace(0, 1, H)[:, None, None]
        m = np.clip((y - 0.40) / 0.60, 0, 1) ** 1.2 * 0.9 + 0.15
        return Image.fromarray((a * (1 - np.clip(m, 0, 0.95))).astype(np.uint8))


def head(im, text, y_bottom, size, lt, anim=True):
    k = 1.0 if not anim else ease(lt / 0.35)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    kit.headline(layer, 64, y_bottom, text, size, maxw=W - 130)
    if k < 1: layer.putalpha(layer.split()[3].point(lambda v: int(v * k)))
    im.paste(layer, (0, int((1 - k) * 60)), layer)


def small(d, text, y, col=LIME, size=32):
    d.text((66, y), text, font=F("ui", size), fill=col)


def para(d, text, y, col=(236, 232, 222), size=40, maxw=W - 140):
    f = F("ui", size); line = ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) > maxw: d.text((66, y), line, font=f, fill=col); y += int(size * 1.32); line = w
        else: line = t
    if line: d.text((66, y), line, font=f, fill=col)


Y = 1560  # base del titular


def s1(im, d, lt):
    small(d, "JUAN ATKINS · INFINITI COLLECTION · TRESOR", Y - 330)
    head(im, "Tresor lo sacó un *viernes.* Atkins murió el domingo.", Y, 96, lt, anim=False)
    para(d, "30 de octubre y 1 de noviembre. Tenía 64 años.", Y + 30)


def s2(im, d, lt):
    head(im, "Murió en Ciudad de *México,* con una fecha por pinchar.", Y, 92, lt)
    if lt > 0.5: para(d, "Le esperaban en YuYu Cine Club. Dos días antes, su alias Infiniti había vuelto a las tiendas.", Y + 30)


def s3(im, d, lt):
    head(im, "Infiniti era su cara más *honda.*", Y, 100, lt)
    if lt > 0.5: para(d, "Menos electro que Model 500, más bucle y más noche. La recopilación salió en 1996; ahora vuelve remasterizada y en triple vinilo.", Y + 30)


def s4(im, d, lt):
    head(im, "«Game One», con Orlando *Voorn.*", Y, 100, lt)
    if lt > 0.5: para(d, "Y «Think Quick» pasada por Moritz von Oswald en el 94: dub de Berlín para un tema de Detroit.", Y + 30)


def s5(im, d, lt):
    head(im, "El hombre que le puso *nombre* al techno.", Y, 100, lt)
    if lt > 0.5: para(d, "Su «Techno Music» salió en 1988 en el recopilatorio británico que fijó la palabra.", Y + 30)


def s6(im, d, lt):
    head(im, "Menos esquela y más *plato.*", Y, 108, lt)
    if lt > 0.5: para(d, "Tresor 48, 1996. Cara A, primer surco: «Game One». Para despedirle, alto. Lo demás sobra.", Y + 30)


def end(im, d, lt):
    d.rectangle((0, 0, W, H), fill=LIME)
    f = F("head", 112); t = "Síguenos:"; d.text(((W - d.textlength(t, font=f)) / 2, 760), t, font=f, fill=BLACK)
    f2 = F("head", 120); t2 = "@su_btxt"; d.text(((W - d.textlength(t2, font=f2)) / 2, 900), t2, font=f2, fill=BLACK)
    f3 = F("ui", 34); t3 = "La letra pequeña de la música de club."; d.text(((W - d.textlength(t3, font=f3)) / 2, 1080), t3, font=f3, fill=BLACK)


SC = [("img", FACE, 4.6, s1), ("img", BODY, 4.6, s2), ("img", COVER, 4.8, s3), ("img", COVER_D, 4.4, s4),
      ("img", BODY2, 4.4, s5), ("img", LABEL, 4.6, s6), (None, None, 2.2, end)]


def render(out, stills=None):
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "14M", "-bufsize", "28M",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", out], stdin=subprocess.PIPE)
    want = set(int(round(s * FPS)) for s in (stills or [])); frames = []; fi = 0
    for kind, src, dur, draw in SC:
        n = int(round(dur * FPS)); c = Clip(src[0], src[1], dur) if kind == "vid" else None
        for k in range(n):
            lt = k / FPS
            if kind == "img":
                top = 190 if src in (COVER, COVER_D, LABEL) else 120
                im = plate(src, lt, dur, top=top, zoom=0.06 if src not in (COVER, COVER_D, LABEL) else 0.04, dark=src not in (COVER, COVER_D, LABEL))
                im = grain(im, 5, fi % 5); wordmark(ImageDraw.Draw(im), 64, 70, WHITE, 40)
            elif kind == "vid":
                im = grain(c.next(), 5, fi % 5); wordmark(ImageDraw.Draw(im), 64, 70, WHITE, 40)
            else:
                im = Image.new("RGB", (W, H), LIME)
            draw(im, ImageDraw.Draw(im), lt)
            if lt < 0.12 and fi > 0:
                a = np.asarray(im).astype(np.float32); k2 = 0.25 * (1 - lt / 0.12)
                im = Image.fromarray(np.clip(a * (1 - k2) + np.array(LIME) * k2, 0, 255).astype(np.uint8))
            if p: p.stdin.write(im.tobytes())
            elif fi in want: frames.append(im)
            fi += 1
        if c: c.p.kill()
    if p:
        p.stdin.close(); p.wait(); print("ok", out, fi / FPS)
    else:
        s = Image.new("RGB", (300 * len(frames), 533))
        for j, fr in enumerate(frames): s.paste(fr.resize((300, 533)), (j * 300, 0))
        s.save(out, quality=85); frames[0].save(HERE + "/frame0.jpg", quality=92); print("stills", out)


if __name__ == "__main__":
    if len(sys.argv) > 1: render(sys.argv[1], [float(x) for x in sys.argv[2:]])
    else: render(HERE + "/su_btxt_atkins_infiniti_mudo.mp4")
