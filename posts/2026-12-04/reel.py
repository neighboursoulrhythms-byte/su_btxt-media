"""su_btxt · reel 'El puente según RA' · Mondo Disko horario extendido 6 y 7/12. Sin audio. 1080x1920."""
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
def scene(f, st, dur, draw): SC.append((f, st, dur, draw))


def s1(im, d, lt):
    if lt > 0.0: small(d, "EL PUENTE, SEGÚN RA", 975, col=LIME, size=34)
    head(im, "El plan más apuntado del puente en Madrid empieza a las *5 de la tarde*", 1420, 92, lt)


def s2(im, d, lt):
    head(im, "Y es gratis.", 1180, 120, lt)
    if lt > 0.3: small(d, "Sunday Service · domingo 6 · de 17:00 a 23:00", 1240, size=40)
    if lt > 0.6: small(d, "House y disco en el patio del Reina Sofía", 1300, size=40)
    if lt > 0.9: small(d, "Yahaira y Cabin Luv Affair · 450 apuntados", 1360, size=40)


def s3(im, d, lt):
    head(im, "En Barcelona, el puente se baila *de madrugada*", 1260, 100, lt)
    if lt > 0.4: small(d, "Nick Warren en Bikini, el sábado · 609", 1320, size=40)
    if lt > 0.7: small(d, "PRISM Hard en INPUT: OGUZ hoy y SNTS el lunes", 1380, size=40)


def s4(im, d, lt):
    head(im, "Madrid tira de gildas. Barcelona, hasta las *seis.*", 1400, 104, lt)
    if lt > 0.5: small(d, "Apuntados en RA a 4/12. No son entradas vendidas.", 1460, size=32)


scene("IMG_6719.mp4", 6.0, 3.2, s1)
scene("IMG_6719.mp4", 30.0, 3.6, s2)
scene("IMG_1698.mp4", 18.0, 3.4, s3)
scene("IMG_1700.mp4", 30.0, 3.4, s4)


def render(out, stills=None):
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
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
            d.text((66, H - 150), "Imágenes de archivo de su_btxt", font=F("uim", 24), fill=(190, 186, 176))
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
        render("/tmp/claude-0/st_reel.jpg", [float(x) for x in sys.argv[1:]])
    else:
        render(OUT + "/reel.mp4")
