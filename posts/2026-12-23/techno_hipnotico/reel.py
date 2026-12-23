"""su_btxt · reel 23/12 · España compra techno hipnótico a 2,4x (Beatport Globetracking 2026) + recuento propio RA dic.
1080x1920, vídeo del banco de Diego (pistas sin identificar). Música: Colorcast (CC BY 4.0) con musica.mezclar."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/media/engine")
import numpy as np
from PIL import Image, ImageDraw
import kit
from kit import LIME, BLACK, WHITE, F, wordmark, grain

W, H, FPS = 1080, 1920, 30
VID = "/home/claude/su_btxt-banco/videos/"
HERE = os.path.dirname(os.path.abspath(__file__))
CREDITO = "Música: Colorcast – «The song that never ends» (CC BY 4.0)"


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
    m = np.clip((0.12 - y) / 0.12, 0, 1) * 0.5 + np.clip((y - 0.40) / 0.60, 0, 1) ** 1.2 * 0.88
    return Image.fromarray((a * (1 - m)).astype(np.uint8))


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def head(im, text, y_bottom, size, lt, anim=True):
    k = 1.0 if not anim else ease(lt / 0.35)
    if k <= 0: return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    kit.headline(layer, 64, y_bottom, text, size, maxw=W - 130)
    if k < 1: layer.putalpha(layer.split()[3].point(lambda v: int(v * k)))
    im.paste(layer, (0, int((1 - k) * 60)), layer)


def small(d, text, y, col=(236, 232, 222), size=36):
    d.text((66, y), text, font=F("ui", size), fill=col)


def para(d, text, y, col=(236, 232, 222), size=38, maxw=W - 140):
    f = F("ui", size); line = ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) > maxw: d.text((66, y), line, font=f, fill=col); y += int(size * 1.3); line = w
        else: line = t
    if line: d.text((66, y), line, font=f, fill=col)


def s1(im, d, lt):
    small(d, "BEATPORT · GLOBETRACKING 2026", 880, col=LIME, size=34)
    head(im, "España compra techno *hipnótico* a 2,4 veces la media mundial.", 1340, 92, lt, anim=False)
    para(d, "Y hard techno, al doble. Son las compras de DJs en Beatport este año.", 1370)


def s2(im, d, lt):
    head(im, "Aun así, lo que más se vende aquí es *tech house.*", 1340, 96, lt)
    if lt > 0.5: para(d, "Es el género número uno por volumen en España, según el mismo informe.", 1370)


def s3(im, d, lt):
    head(im, "Así que hemos mirado la *agenda.*", 1340, 100, lt)
    if lt > 0.5: para(d, "Todas las fiestas de diciembre en RA en Madrid y Barcelona: 982. De ellas, 716 llevan género.", 1370)


def s4(im, d, lt):
    head(im, "Techno, en 271. Tech house, en 89. *Tres* veces menos.", 1340, 92, lt)
    if lt > 0.5: para(d, "Y 35.673 apuntados en las de techno, frente a 5.687 en las de tech house.", 1370)


def s5(im, d, lt):
    head(im, "En Alemania, el hard techno va casi al *triple.*", 1340, 96, lt)
    if lt > 0.5: para(d, "Allí se compra casi uno de cada tres temas del género que se venden en el mundo.", 1370)


def s6(im, d, lt):
    head(im, "El tech house llena la *tienda.* El techno, el calendario.", 1340, 92, lt)
    if lt > 0.5: para(d, "Beatport no es la pista y RA no es toda la ciudad. Pero son dos pistas que van al mismo sitio.", 1370)


def end(im, d, lt):
    d.rectangle((0, 0, W, H), fill=LIME)
    f = F("head", 112); t = "Síguenos:"; d.text(((W - d.textlength(t, font=f)) / 2, 760), t, font=f, fill=BLACK)
    f2 = F("head", 120); t2 = "@su_btxt"; d.text(((W - d.textlength(t2, font=f2)) / 2, 900), t2, font=f2, fill=BLACK)
    f3 = F("ui", 34); t3 = "La letra pequeña de la música de club."; d.text(((W - d.textlength(t3, font=f3)) / 2, 1080), t3, font=f3, fill=BLACK)
    f4 = F("uim", 23); d.text(((W - d.textlength(CREDITO, font=f4)) / 2, H - 170), CREDITO, font=f4, fill=(70, 78, 40))


SC = [("IMG_6729.mp4", 29.5, 4.6, s1), ("IMG_6730.mp4", 30.0, 3.8, s2), ("IMG_4008.mp4", 26.0, 4.2, s3),
      ("IMG_6731.mp4", 36.0, 4.4, s4), ("IMG_4586.mp4", 14.0, 4.2, s5), ("IMG_6731.mp4", 70.0, 4.8, s6), (None, 0, 2.2, end)]


def render(out, stills=None):
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", out], stdin=subprocess.PIPE)
    want = set(int(round(s * FPS)) for s in (stills or [])); frames = []; fi = 0
    for f, st, dur, draw in SC:
        c = Clip(f, st, dur) if f else None; n = c.n if c else int(round(dur * FPS))
        for k in range(n):
            lt = k / FPS
            if c:
                im = shade(c.next()); z = 1 + 0.04 * lt / dur
                cw, ch = int(W / z), int(H / z)
                im = im.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H))
                im = grain(im, 5, fi % 5)
                wordmark(ImageDraw.Draw(im), 64, 140, WHITE, 40)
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
    else: render(HERE + "/su_btxt_techno_hipnotico_mudo.mp4")
