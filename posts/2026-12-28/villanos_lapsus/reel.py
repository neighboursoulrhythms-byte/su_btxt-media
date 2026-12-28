"""su_btxt · reel lun 28/12 · Lapsus (LAUT) se queda la dirección artística de Club Villanos (Madrid).
1080x1920, SIN MÚSICA (lo sube Diego con su música). Fotos: RA (noticia y ficha de la sala) y flyers oficiales de las fiestas de enero en RA."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/media/engine")
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import kit
from kit import LIME, BLACK, WHITE, F, wordmark, grain

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = HERE + "/img/"
VID = ""
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def load(name, box, focus=(0.5, 0.5)):
    return ImageOps.fit(Image.open(IMG + name).convert("RGB"), box, Image.LANCZOS, centering=focus)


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



def load(name, box, focus=(0.5, 0.5)):
    return ImageOps.fit(Image.open(IMG + name).convert("RGB"), box, Image.LANCZOS, centering=focus)

SALA = load("sala.jpg", (1080, 1240), (0.5, 0.5))
SALA2 = load("sala.jpg", (1080, 1240), (0.2, 0.5))
CLUB = load("club.png", (1080, 1240), (0.55, 0.5))
FF = load("flyer1.jpg", (1080, 1240), (0.5, 0.3))
DJRUM = load("flyer2.jpg", (1080, 1240), (0.5, 0.3))
MJ = load("flyer3.jpg", (1080, 1240), (0.5, 0.3))
_c = Image.open(IMG + "club.png").convert("RGB"); CLUB2 = ImageOps.fit(_c.crop((330, 0, 650, 365)), (1080, 1240), Image.LANCZOS)
_s = Image.open(IMG + "sala.jpg").convert("RGB"); SALA3 = ImageOps.fit(_s.crop((240, 60, 760, 575)), (1080, 1240), Image.LANCZOS)
SQ = ()

Y = 1560


def s1(im, d, lt):
    small(d, "CLUB VILLANOS · MADRID · LAPSUS", Y - 330)
    head(im, "La casa de LAUT ya programa un club de *Madrid.*", Y, 92, lt, anim=False)
    para(d, "Lapsus lleva la dirección artística de Club Villanos. Sin fecha de fin.", Y + 30)


def s2(im, d, lt):
    head(im, "«Que el club sea el *cabeza* de cartel.»", Y, 96, lt)
    if lt > 0.5: para(d, "Es su frase de siempre, dicen Albert Salinas y Mario G. Quelart. Ahora la prueban donde estuvo la Sala Caracol.", Y + 30)


def s3(im, d, lt):
    head(im, "Villanos ya iba por *libre.*", Y, 104, lt)
    if lt > 0.5: para(d, "En 2026, el propio club firmó 56 noches en su sala. Nacho Marco pinchó en 10.", Y + 30)


def s4(im, d, lt):
    head(im, "Enero suena *distinto.*", Y, 104, lt)
    if lt > 0.5: para(d, "Tras un año de mucho disco y house, ALTEREGO abre el martes 5 con Phase Fatale.", Y + 30)


def s4b(im, d, lt):
    head(im, "Mathew Jonson, en *directo.*", Y, 100, lt)
    if lt > 0.5: para(d, "Sábado 16 de enero. Photek, el 29.", Y + 30)


def s5(im, d, lt):
    head(im, "DjRUM *vuelve.*", Y, 112, lt)
    if lt > 0.5: para(d, "En marzo juntó 414 apuntados, una de las cuatro noches más seguidas del año en la sala. El 15 de enero viene con CEE, el sello de club de Lapsus.", Y + 30)


def s6(im, d, lt):
    head(im, "Y con los de *casa.*", Y, 104, lt)
    if lt > 0.5: para(d, "Relativa Radio, Casa Pangea y MATE también tendrán noche. Más sonido, más luz e imagen nueva del estudio madrileño Lamworld.", Y + 30)


def s7(im, d, lt):
    head(im, "Que llene el *club.*", Y, 108, lt)
    if lt > 0.5: para(d, "Lapsus dice que parte de la noche de Madrid se ha ido a las afueras. Si Villanos llena por su nombre y no por el del invitado, habrá ganado la apuesta.", Y + 30)


def end(im, d, lt):
    d.rectangle((0, 0, W, H), fill=LIME)
    f = F("head", 112); t = "Síguenos:"; d.text(((W - d.textlength(t, font=f)) / 2, 760), t, font=f, fill=BLACK)
    f2 = F("head", 120); t2 = "@su_btxt"; d.text(((W - d.textlength(t2, font=f2)) / 2, 900), t2, font=f2, fill=BLACK)
    f3 = F("ui", 34); t3 = "La letra pequeña de la música de club."; d.text(((W - d.textlength(t3, font=f3)) / 2, 1080), t3, font=f3, fill=BLACK)


SC = [("img", SALA, 4.6, s1), ("img", CLUB, 4.6, s2), ("img", SALA2, 4.2, s3), ("img", FF, 4.6, s4), ("img", MJ, 3.2, s4b),
      ("img", DJRUM, 4.8, s5), ("img", CLUB2, 4.6, s6), ("img", SALA3, 4.8, s7), (None, None, 2.2, end)]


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
                top = 120
                im = plate(src, lt, dur, top=top, zoom=0.06, dark=True)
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
    else: render(HERE + "/su_btxt_villanos_lapsus_sin_musica.mp4")
