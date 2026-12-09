"""su_btxt · reel Carl Craig contra Suno + SOUNDIT 20/2. Sin audio. 1080x1920."""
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


CR_X = "Imagen de archivo de su_btxt"


def s1(im, d, lt):
    small(d, "LA DEMANDA CONTRA SUNO", 905, col=LIME, size=34)
    head(im, "Escribías «Carl Craig» y una IA te hacía la *canción*", 1400, 100, lt)
    if lt > 0.5: small(d, "Eso alega la demanda a la que él se acaba de sumar.", 1460, size=36)


def s2(im, d, lt):
    small(d, "DETROIT · 1969", 975, col=LIME, size=34)
    head(im, "Antes, un chaval de Detroit que tocaba la guitarra y escuchaba a Derrick May en la radio.", 1380, 78, lt)


def s3(im, d, lt):
    head(im, "Grababa en casa con una pletina doble de casete. Una de esas cintas llegó al propio May.", 1380, 80, lt)


def s4(im, d, lt):
    small(d, "1991", 975, col=LIME, size=34)
    head(im, "En 1991 ya tenía su propio sello, Planet E.", 1380, 92, lt)
    if lt > 0.5: small(d, "Por ahí pasarían Moodymann o Kevin Saunderson.", 1440, size=34)


def s5(im, d, lt):
    head(im, "En Inglaterra pinchaban su «Bug in the Bassbin» a 45 rpm. El drum'n'bass tomó nota.", 1380, 80, lt)


def s6(im, d, lt):
    head(im, "Llevó Detroit a Deutsche Grammophon y a las salas de un museo.", 1380, 90, lt)
    if lt > 0.5: small(d, "«Recomposed» (2008) y «Party/After-Party» en Dia:Beacon (2020).", 1440, size=30)


def s7(im, d, lt):
    small(d, "SUNO", 975, col=LIME, size=34)
    head(im, "Suno hace canciones con IA a partir de una frase escrita.", 1380, 92, lt)
    if lt > 0.5: small(d, "Dice tener más de 100 millones de usuarios.", 1440, size=34)


def s8(im, d, lt):
    small(d, "24 DE NOVIEMBRE", 905, col=LIME, size=34)
    head(im, "Carl Craig es ya uno de los 20 demandantes con nombre.", 1330, 92, lt)
    if lt > 0.5: small(d, "No va de copyright. Va de nombre, voz e identidad.", 1390, size=34)
    if lt > 0.5: small(d, "Suno dice que la demanda no tiene base. No hay sentencia.", 1436, size=30)


def s9(im, d, lt):
    head(im, "Media vida haciendo que las máquinas suenen a alguien. Con esta, no.", 1380, 92, lt)


def s10(im, d, lt):
    small(d, "BARCELONA · SÁBADO 20/2", 905, col=LIME, size=34)
    head(im, "En diez semanas, Carl Craig toca en la *Monumental* con Mike Banks.", 1380, 92, lt)
    if lt > 0.6: small(d, "SOUNDIT abre 2027 con Detroit. Fuentes: RA, Hypebot.", 1440, size=30)


scene("84963a6c-bf8fc158-945d-44cd-9d8b-9f0358f9a73b.mp4", 18.0, 3.6, s1, CR_X)
scene("e87969ee-2ec29c00-7c9b-472c-a661-1740f886198c.mp4", 20.0, 3.6, s2, CR_X)
scene("IMG_4008.mp4", 12.0, 3.4, s3, CR_X)
scene("4ccbc5f3-ccdf5887-4e12-45a1-87ce-fd23182b33b4.mp4", 10.0, 2.8, s4, CR_X)
scene("IMG_1701.mp4", 15.0, 3.4, s5, CR_X)
scene("37f7cbf9-518ecd77-59c7-4891-8415-53813905a9a9.mp4", 10.0, 3.2, s6, CR_X)
scene("f1eae73b-55ce05e6-79c9-43e5-baf2-76ed3ba135f8.mp4", 5.0, 2.9, s7, CR_X)
scene("IMG_4009.mp4", 13.0, 3.8, s8, CR_X)
scene("54c0b005-ac0ecb37-46e1-4342-b756-4cf992fbd68f.mp4", 12.0, 3.0, s9, CR_X)
scene("154613d9-bf4f65c0-28e6-494e-ab4b-27d2d953e8db.mp4", 12.0, 3.6, s10, CR_X)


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
        render("/tmp/claude-0/d1209/st_reel.jpg", [float(x) for x in sys.argv[1:]])
    else:
        render(OUT + "/reel.mp4")
