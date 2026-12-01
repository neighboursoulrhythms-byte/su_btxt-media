"""su_btxt · reel 'El lunes es festivo' · Mondo Disko horario extendido 6 y 7/12. Sin audio. 1080x1920."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/media/engine")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import kit
from kit import LIME, BLACK, WHITE, F, wordmark, grain

W, H, FPS = 1080, 1920, 30
VID = "/home/claude/banco/videos/"
OUT = os.path.dirname(os.path.abspath(__file__)) + "/mondo"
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
def scene(f, st, dur, draw): SC.append((f, st, dur, draw))


def s1(im, d, lt):
    head(im, "El lunes es festivo en Madrid.", 1200, 104, lt)
    head(im, "Y el martes *también.*", 1430, 104, lt, 0.7)


def s2(im, d, lt):
    head(im, "Mondo Disko cierra a las *8:00*", 1420, 112, lt)
    if lt > 0.4: small(d, "Horario extendido · Club Cocó, Madrid", 1470)


def s3(im, d, lt):
    head(im, "Domingo 6", 1220, 120, lt)
    if lt > 0.3: small(d, "DJ Heartstring", 1260, size=48)
    if lt > 0.5: small(d, "Gerardo Niva", 1325, size=48)
    if lt > 0.7: small(d, "Saidah", 1390, size=48)


def s4(im, d, lt):
    head(im, "Lunes 7", 1220, 120, lt)
    if lt > 0.3: small(d, "Hi-Lo", 1260, size=48)
    if lt > 0.5: small(d, "Gerardo Niva", 1325, size=48)
    if lt > 0.7: small(d, "S3ppa", 1390, size=48)


def s5(im, d, lt):
    head(im, "El miércoles, si eso, *hablamos.*", 1420, 104, lt)
    if lt > 0.5: small(d, "@mondo_disko · puertas a las 23:59", 1470)


scene("IMG_1698.mp4", 18.0, 2.8, s1)
scene("54c0b005-ac0ecb37-46e1-4342-b756-4cf992fbd68f.mp4", 20.0, 2.6, s2)
scene("IMG_1699.mp4", 12.0, 2.6, s3)
scene("IMG_4008.mp4", 14.0, 2.6, s4)
scene("IMG_1700.mp4", 30.0, 3.0, s5)


def render(out, stills=None):
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", out], stdin=subprocess.PIPE)
    want = set(int(s * FPS) for s in (stills or [])); frames = []; fi = 0
    for f, st, dur, draw in SC:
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
            d.text((66, H - 150), "Imágenes de archivo de su_btxt, no son de Mondo Disko", font=F("uim", 24), fill=(190, 186, 176))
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
        render("/tmp/claude-0/st_mondo.jpg", [float(x) for x in sys.argv[1:]])
    else:
        render(OUT + "/reel.mp4")
