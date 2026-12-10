"""su_btxt · reel Jeff Mills agota la Monumental (SOUNDIT Plaza, 12/12). Sin audio. 1080x1920."""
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


V1 = "5f0a52df-19b6c6fa-1553-4cb5-9491-817db681aecd.mp4"
V2 = "84963a6c-bf8fc158-945d-44cd-9d8b-9f0358f9a73b.mp4"
V3 = "b4169ccc-c1a014c2-27a4-4a31-93d2-26fee5e4d687.mp4"
V4 = "e87969ee-2ec29c00-7c9b-472c-a661-1740f886198c.mp4"
V5 = "IMG_6725.mp4"
CR_X = "Imágenes de archivo de su_btxt · no son de este evento"


def s1(im, d, lt):
    small(d, "BARCELONA · SÁBADO 12/12", 1000, col=LIME, size=34)
    head(im, "Jeff Mills agota la antigua plaza de *toros* de Barcelona", 1420, 98, lt)


def s2(im, d, lt):
    head(im, "Siete tipos de entrada, de 22 a 57 euros. Ni uno a la venta.", 1330, 92, lt)
    if lt > 0.5: small(d, "Ficha de SOUNDIT Plaza en RA, 10/12.", 1390, size=36)


def s3(im, d, lt):
    head(im, "Y no es una noche: empieza a las cuatro de la tarde.", 1300, 96, lt)
    if lt > 0.5: small(d, "zizi k, Imox, y Surgeon y Nørbak en directo.", 1360, size=38)


def s4(im, d, lt):
    head(im, "A las ocho sube Jeff Mills. A las diez, se acabó.", 1330, 98, lt)


def s5(im, d, lt):
    head(im, "Techno a la hora de la *merienda.*", 1400, 108, lt)
    if lt > 0.6: small(d, "Quien tenga entrada, que no llegue tarde.", 1460, size=36)


scene(V1, 6.0, 3.2, s1, CR_X)
scene(V2, 10.0, 3.0, s2, CR_X)
scene(V3, 20.0, 3.2, s3, CR_X)
scene(V4, 30.0, 3.0, s4, CR_X)
scene(V5, 40.0, 3.4, s5, CR_X)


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
        render("/tmp/claude-0/d1210/st_reel.jpg", [float(x) for x in sys.argv[1:]])
    else:
        render(OUT + "/su_btxt_jeff_mills_monumental.mp4")
