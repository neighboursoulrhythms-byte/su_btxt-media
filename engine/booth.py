"""su_btxt · Reel 'Desde la cabina' a partir de vídeos propios de Diego (sin audio)."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
sys.argv_backup = sys.argv
from reels2 import (W, H, FPS, BG, CREAM, LIME, ORANGE, GREY, F, prog, ease, back, mix, pop, logo,
                    block, end_card, fx, kick_env)

UP = "/mnt/user-data/uploads/"
KICKS = {0, 4, 8, 12}

class Clip:
    """lee un tramo de vídeo a 30 fps, escalado a cubrir 1080x1920"""
    def __init__(self, f, start, dur):
        self.n = int(round(dur * FPS))
        vf = (f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              "eq=contrast=1.08:saturation=0.86:gamma=0.97,colorbalance=rs=0.04:bs=-0.03:rh=0.03")
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(start), "-i", UP + f, "-t", str(dur + 0.3),
                                   "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-an", "-"], stdout=subprocess.PIPE)
        self.last = None
    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombuffer("RGB", (W, H), b)
        return self.last.copy()

def shade(im, top=520, bottom=760):
    a = np.asarray(im).astype(np.float32)
    y = np.arange(H)[:, None, None]
    m = np.ones((H, 1, 1), np.float32)
    m = np.where(y < top, 0.35 + 0.65 * (y / top), m)
    m = np.where(y > H - bottom, 0.12 + 0.88 * ((H - y) / bottom) ** 1.4, m)
    return Image.fromarray(np.clip(a * m, 0, 255).astype(np.uint8))

def head(d, n=None):
    logo(d, 72, 96)
    if n:
        f = F("mono", 26); txt = f"{n:02d} / 04"
        d.text((W - 72 - d.textlength(txt, font=f), 100), txt, font=f, fill=LIME)

def name_card(im, d, lt, name, sub):
    k = back(prog(lt, 0.05, 0.45))
    f = F("anton", 104 if len(name) < 16 else 84)
    tw = d.textlength(name, font=f)
    if k > 0.01:
        # barra lima que crece
        bw = int((tw + 60) * ease(prog(lt, 0.0, 0.3)))
        d.rectangle((60, 1430, 60 + bw, 1430 + (128 if len(name) < 16 else 106)), fill=LIME)
        pop(im, name, f, BG, (90, 1438), k)
    a = ease(prog(lt, 0.35, 0.7))
    if a > 0: d.text((72, 1590), sub, font=F("mono", 28), fill=mix(CREAM, a, (40, 40, 36)))

SCENES = []
def scene(f, start, dur, draw):
    SCENES.append((f, start, dur, draw))

def s_open(im, d, lt):
    head(d)
    pop(im, "DESDE", F("anton", 210), CREAM, (64, 1180), back(prog(lt, 0.1, 0.5)))
    pop(im, "LA CABINA", F("anton", 210), LIME, (64, 1400), back(prog(lt, 0.3, 0.7)))
    a = ease(prog(lt, 0.7, 1.1))
    if a: d.text((72, 1660), "VIEW FROM THE BOOTH ↓", font=F("mono", 30), fill=mix(CREAM, a, (40, 40, 36)))

def s_dj(n, name, sub):
    def f(im, d, lt):
        head(d, n); name_card(im, d, lt, name, sub)
    return f

def s_close(im, d, lt):
    head(d)
    pop(im, "¿A CUÁL", F("anton", 170), CREAM, (64, 1250), back(prog(lt, 0.1, 0.5)))
    pop(im, "TE SUBES?", F("anton", 170), LIME, (64, 1430), back(prog(lt, 0.3, 0.7)))
    a = ease(prog(lt, 0.7, 1.0))
    if a: d.text((72, 1650), "WHICH BOOTH ARE YOU JUMPING IN?", font=F("mono", 26), fill=mix(CREAM, a, (40, 40, 36)))

scene("SUNSET_DRONE__1_.mp4", 4.0, 2.6, s_open)
scene("KARLKBRENNER_3__1_.mov", 0.5, 2.4, s_dj(1, "PAUL KALKBRENNER", "LIVE · GOLDEN HOUR"))
scene("CLOONE_B2B_PACO_3__1_.mp4", 0.2, 2.4, s_dj(2, "CLOONEE B2B PACO OSUNA", "B2B · NIGHT SHIFT"))
scene("ANDRES_CAMPO_closing1.mp4", 3.6, 2.4, s_dj(3, "ANDRÉS CAMPO", "CLOSING SET"))
scene("horrorstage_indira_fpv.mp4", 3.4, 2.4, s_dj(4, "INDIRA PAGANOTTO", "FPV · DENTRO DEL ESCENARIO"))
scene("PASOOSUNA_CLOONE_CONFETI.mov", 12.0, 2.6, s_close)
END = 2.6

def render(out, stills=None):
    total = sum(s[2] for s in SCENES) + END
    tmp = out[:-4] + ".tmp.mp4"
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", tmp], stdin=subprocess.PIPE)
    t = 0.0; frames = []; fi = 0
    want = set(int(s * FPS) for s in (stills or []))
    for i, (f, st, dur, draw) in enumerate(SCENES):
        c = Clip(f, st, dur)
        for k in range(c.n):
            lt = k / FPS
            im = shade(c.next()); d = ImageDraw.Draw(im); draw(im, d, lt)
            ke = kick_env(t, KICKS)
            zoom = 1.0 + 0.05 * (lt / dur) + 0.02 * ke
            tr = 0.2; shift = 0.0; flash = 0.0
            if lt > dur - tr: shift = -((lt - (dur - tr)) / tr) ** 2 * 240
            if lt < tr and i > 0: shift = ((1 - lt / tr) ** 2) * 240; flash = 0.3 * (1 - lt / tr)
            rgb = 4 * ke + (12 if (lt < 0.1 and i > 0) else 0)
            a = fx(im, t, zoom, shift, rgb, flash)
            if p: p.stdin.write(a.tobytes())
            elif fi in want: frames.append(Image.fromarray(a))
            t += 1 / FPS; fi += 1
        c.p.kill()
    for k in range(int(END * FPS)):
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        end_card(im, d, k / FPS, t, "Vídeos propios. Síguenos para más cabinas.", "EN · More booths, more stories. Follow along.")
        a = fx(im, t, 1.0 + 0.03 * k / (END * FPS), 0, 0, 0)
        if p: p.stdin.write(a.tobytes())
        elif fi in want: frames.append(Image.fromarray(a))
        t += 1 / FPS; fi += 1
    if p:
        p.stdin.close(); p.wait()
        if p.returncode == 0: os.replace(tmp, out); print("ok", out, round(total, 2))
    else:
        sheet = Image.new("RGB", (360 * len(frames), 640))
        for j, fr in enumerate(frames): sheet.paste(fr.resize((360, 640)), (j * 360, 0))
        sheet.save(out, quality=85); print("stills", out)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        render("/home/claude/reels/st_booth.jpg", [float(x) for x in sys.argv[2:]])
    else:
        render("/home/claude/reels/su_btxt_cabina.mp4")
