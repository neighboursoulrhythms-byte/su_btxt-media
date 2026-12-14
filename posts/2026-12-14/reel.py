"""su_btxt · reel DJ Stingray 313 en ANFANG (Cadavra), jueves 17/12. Sin audio. 1080x1920."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/media/engine")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import kit
from kit import LIME, BLACK, WHITE, F, wordmark, grain

W, H, FPS = 1080, 1920, 30
VID = "/home/claude/banco/videos/"
OUT = os.path.dirname(os.path.abspath(__file__)) + "/reel"
os.makedirs(OUT, exist_ok=True)


class Clip:
    def __init__(self, f, start, dur):
        self.n = int(round(dur * FPS))
        vf = (f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              "eq=contrast=1.06:saturation=0.95")
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(start), "-i", VID + f, "-t", str(dur + 0.4),
                                   "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-an", "-"], stdout=subprocess.PIPE)
        self.last = None

    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombuffer("RGB", (W, H), b)
        return self.last.copy()


def shade(im):
    a = np.asarray(im).astype(np.float32); y = np.linspace(0, 1, H)[:, None, None]
    m = np.clip((0.12 - y) / 0.12, 0, 1) * 0.5 + np.clip((y - 0.45) / 0.55, 0, 1) ** 1.3 * 0.82
    return Image.fromarray((a * (1 - m)).astype(np.uint8))


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def head(im, text, y_bottom, size, lt, delay=0.0):
    """titular Bricolage con marcador lima; entra deslizando desde abajo"""
    k = ease((lt - delay) / 0.35)
    if k <= 0: return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    kit.headline(layer, 64, y_bottom, text, size, maxw=W - 130)
    off = int((1 - k) * 60)
    a = layer.split()[3].point(lambda v: int(v * k))
    layer.putalpha(a)
    im.paste(layer, (0, off), layer)


def small(d, text, y, col=(236, 232, 222), size=36):
    d.text((66, y), text, font=F("ui", size), fill=col)


SC = []
def scene(f, st, dur, draw, cr=""): SC.append((f, st, dur, draw, cr))


V1 = "IMG_1698.mp4"
V2 = "IMG_6731.mp4"
V3 = "IMG_1699.mp4"
V4 = "IMG_6730.mp4"
V5 = "IMG_1700.mp4"
CR_X = "Imágenes de archivo de su_btxt · no son de Cadavra"


def s1(im, d, lt):
    small(d, "MADRID · JUEVES 17/12", 870, col=LIME, size=34)
    head(im, "El DJ de *Drexciya* pincha este jueves en Madrid", 1420, 104, lt)
    if lt > 0.5: small(d, "DJ Stingray 313, en ANFANG (Cadavra)", 1480, size=36)


def s2(im, d, lt):
    small(d, "DETROIT · 1987", 975, col=LIME, size=34)
    head(im, "Sacó sus primeros discos en Detroit en 1987.", 1330, 96, lt)
    if lt > 0.5: small(d, "Luego, Urban Tribe, en el sello de Carl Craig.", 1390, size=36)


def s3(im, d, lt):
    head(im, "Acabó siendo el DJ oficial de gira de Drexciya.", 1330, 96, lt)
    if lt > 0.5: small(d, "El dúo de electro de James Stinson y Gerald Donald.", 1390, size=34)


def s4(im, d, lt):
    head(im, "Pasamontañas puesto y electro a una velocidad que no perdona.", 1380, 92, lt)


def s5(im, d, lt):
    head(im, "Con él, Dani Surco, Tremūl, ISA y Lukas Klötz.", 1330, 96, lt)
    if lt > 0.5: small(d, "De 23:59 a 5:30. Desde 12 €. Mayores de 18.", 1390, size=36)


def s6(im, d, lt):
    head(im, "Un jueves de los que se cuentan el *viernes.*", 1400, 108, lt)


scene(V1, 20.0, 3.4, s1, CR_X)
scene(V2, 40.0, 3.2, s2, CR_X)
scene(V3, 10.0, 3.2, s3, CR_X)
scene("IMG_4009.mp4", 13.0, 3.0, s4, CR_X)
scene(V4, 30.0, 3.2, s5, CR_X)
scene(V5, 15.0, 3.2, s6, CR_X)


def render(out, stills=None):
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", out], stdin=subprocess.PIPE)
    want = set(int(s * FPS) for s in (stills or [])); frames = []; fi = 0
    for f, st, dur, draw, cr in SC:
        c = Clip(f, st, dur)
        for k in range(c.n):
            lt = k / FPS
            im = shade(c.next())
            z = 1 + 0.04 * lt / dur
            cw, ch = int(W / z), int(H / z)
            im = im.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H))
            im = grain(im, 5, fi % 5)
            d = ImageDraw.Draw(im)
            wordmark(d, 64, 140, WHITE, 40)
            d.text((66, H - 150), cr, font=F("uim", 24), fill=(190, 186, 176))
            draw(im, ImageDraw.Draw(im), lt)
            if lt < 0.12 and fi > 0:  # corte con destello lima suave
                a = np.asarray(im).astype(np.float32); k2 = 0.25 * (1 - lt / 0.12)
                im = Image.fromarray(np.clip(a * (1 - k2) + np.array(LIME) * k2, 0, 255).astype(np.uint8))
            if p: p.stdin.write(im.tobytes())
            elif fi in want: frames.append(im)
            fi += 1
        c.p.kill()
    if p:
        p.stdin.close(); p.wait(); print("ok", out, fi / FPS)
    else:
        s = Image.new("RGB", (300 * len(frames), 533))
        for j, fr in enumerate(frames): s.paste(fr.resize((300, 533)), (j * 300, 0))
        s.save(out, quality=85); print("stills", out)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        render("/tmp/claude-0/d1214/st_reel.jpg", [float(x) for x in sys.argv[1:]])
    else:
        render(OUT + "/su_btxt_stingray_anfang.mp4")
