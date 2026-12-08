"""su_btxt · reel 8/12 · '7 segundos' (debate Mixmag España: técnica vs pista). Sin audio."""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, "/home/claude/su_btxt-media/engine")
W, H, FPS = 1080, 1920, 30
LIME = (212, 255, 58); WHITE = (255, 255, 255); BLACK = (14, 14, 14); CREAM = (243, 239, 228)
FD = "/home/claude/fonts2/"; ID = "/usr/share/fonts/opentype/inter/"
V = "/home/claude/su_btxt-banco/videos/"
_fc = {}
def F(k, s):
    key = (k, s)
    if key not in _fc:
        _fc[key] = ImageFont.truetype({"head": FD + "bric8.ttf", "ui": ID + "Inter-SemiBold.otf", "uim": ID + "Inter-Medium.otf"}[k], s)
    return _fc[key]

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

class Clip:
    def __init__(self, f, start, dur, speed=1.0):
        vf = (f"setpts=PTS/{speed},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              "eq=contrast=1.06:saturation=1.0")
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(start), "-i", V + f, "-t", str(dur + 0.4),
                                   "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-an", "-"], stdout=subprocess.PIPE)
        self.last = None
    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombuffer("RGB", (W, H), b).copy()
        return self.last.copy()

def shade(im, k=0.9):
    a = np.asarray(im).astype(np.float32)
    y = np.linspace(0, 1, H)[:, None, None]
    m = 1 - (np.clip((0.12 - y) / 0.12, 0, 1) * 0.5 + np.clip((y - 0.30) / 0.45, 0, 1) ** 0.9 * k)
    return Image.fromarray(np.clip(a * m, 0, 255).astype(np.uint8))

def grain(im, amt=5, seed=0):
    a = np.asarray(im).astype(np.int16)
    n = np.random.default_rng(seed).integers(-amt, amt + 1, (H, W, 1))
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))

def wordmark(d, x=72, y=110, col=WHITE, size=40):
    f = F("head", size)
    d.text((x, y), "su", font=f, fill=col)
    wx = x + d.textlength("su", font=f)
    d.rectangle((wx + 2, y + size * 0.86, wx + size * 0.55, y + size * 0.98), fill=LIME)
    d.text((wx + size * 0.6, y), "btxt", font=f, fill=col)

def wrap(d, text, f, maxw):
    out, line = [], ""
    for w in text.split(" "):
        t = (line + " " + w).strip()
        if d.textlength(t.replace("*", ""), font=f) <= maxw: line = t
        else: out.append(line); line = w
    out.append(line); return out

def head(im, d, text, y_bottom, size, a=1.0, col=WHITE, maxw=W - 150):
    """titular; las palabras entre *asteriscos* llevan marcador lima"""
    f = F("head", size); lh = int(size * 1.08)
    lines = wrap(d, text, f, maxw)
    y = y_bottom - lh * len(lines)
    dy = int((1 - a) * 40)
    for ln in lines:
        x = 72
        for w in ln.split(" "):
            mk = w.startswith("*")
            ww = w.replace("*", "")
            tw = d.textlength(ww, font=f)
            if mk and a > 0.05:
                d.rectangle((x - 8, y + dy + size * 0.12, x + tw + 8, y + dy + size * 1.06), fill=LIME)
                d.text((x, y + dy), ww, font=f, fill=BLACK)
            else:
                d.text((x, y + dy), ww, font=f, fill=col if a >= 1 else tuple(int(c * a) for c in col))
            x += tw + d.textlength(" ", font=f)
        y += lh
    return y

def body(d, text, y, size=40, a=1.0, col=CREAM, maxw=W - 150):
    f = F("ui", size)
    for ln in wrap(d, text, f, maxw):
        d.text((74, y), ln, font=f, fill=tuple(int(c * a) for c in col)); y += int(size * 1.32)
    return y

def small(d, text, y=H - 120, a=1.0):
    d.text((74, y), text, font=F("uim", 24), fill=tuple(int(c * a) for c in (205, 200, 190)))

CRED_A = "Imagen: Daria Kolosova b2b Dax J · Monegros 2026 · I AM JOHANNES"
CRED_B = "Imagen: archivo su_btxt"

def s1(im, d, lt):
    head(im, d, "7 *segundos*", 1360, 190, ease(lt / 0.35))
    a = ease((lt - 0.5) / 0.4)
    if a > 0: body(d, "por canción. Haz la cuenta.", 1420, 50, a)
    small(d, CRED_A)

def s2(im, d, lt):
    a = ease(lt / 0.35)
    y = head(im, d, "1.000 temas en dos horas", 1250, 104, a)
    b = ease((lt - 0.6) / 0.4)
    if b > 0: body(d, "Es lo que se retransmitió la semana pasada: un intento de récord con 16 platos, cuatro mesas y todas las transiciones a mano. Sale a una canción cada siete segundos.", y + 30, 40, b)
    small(d, CRED_A)

def s3(im, d, lt):
    a = ease(lt / 0.35)
    y = head(im, d, "Mixmag España se hace la pregunta", 1180, 96, a)
    b = ease((lt - 0.5) / 0.4)
    if b > 0: body(d, "«¿Mezclar mil canciones en dos horas convierte a alguien en mejor DJ?»", y + 30, 46, b, WHITE)
    small(d, CRED_B)

def s4(im, d, lt):
    a = ease(lt / 0.35)
    y = head(im, d, "«A veces, lo único que queremos es que ese temazo siga sonando.»", 1330, 92, a)
    b = ease((lt - 0.5) / 0.4)
    if b > 0: body(d, "Juanma Molina, en Mixmag España (7/12)", y + 24, 36, b)
    small(d, CRED_B)

def s5(im, d, lt):
    a = ease(lt / 0.4)
    head(im, d, "Nosotros nos quedamos con el temazo. *Entero.*", 1080, 104, a)
    b = ease((lt - 0.6) / 0.4)
    if b > 0: body(d, "Música entre líneas", 1150, 40, b, (170, 165, 150))

SCENES = [  # (archivo, inicio, duración, dibujo)
    ("OW26-MDF_Daria-Kolosova_b2b_Dax-J_3_I-AM-JOHANNES.mp4", 18.85, 3.0, s1, 0.42),
    ("OW26-MDF_Daria-Kolosova_b2b_Dax-J_2_I-AM-JOHANNES.mp4", 9.8, 4.0, s2),
    ("IMG_1698.mp4", 18.0, 4.0, s3),
    ("IMG_4586.mp4", 12.0, 4.5, s4),
    (None, 0, 2.5, s5),
]

def main(out):
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    fi = 0
    for sc in SCENES:
        f, st, du, draw = sc[:4]; sp = sc[4] if len(sc) > 4 else 1.0
        c = Clip(f, st, du, sp) if f else None
        n = int(round(du * FPS))
        for i in range(n):
            lt = i / FPS
            im = shade(c.next()) if c else Image.new("RGB", (W, H), BLACK)
            im = grain(im, 5, fi % 7)
            d = ImageDraw.Draw(im)
            wordmark(d)
            draw(im, d, lt)
            enc.stdin.write(im.tobytes()); fi += 1
            if i == int(n * 0.75) and out.endswith(".mp4"):
                im.save(out.replace(".mp4", f"_f{SCENES.index(sc)}.jpg"), quality=88)
    enc.stdin.close(); enc.wait()

if __name__ == "__main__":
    main(sys.argv[1])
