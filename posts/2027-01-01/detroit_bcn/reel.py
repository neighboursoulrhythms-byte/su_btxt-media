"""su_btxt · reel vie 1/1/2027 · Detroit en Barcelona dos noches seguidas (19 y 20/2/2027).
1080x1920, SIN MÚSICA PROPIA: la canción de la biblioteca de Instagram se pone por la API al programar.
Fotos: prensa de los artistas y flyers oficiales de las dos fiestas. Vinilo dibujado (imagen en movimiento)."""
import sys, os, subprocess, math
sys.path.insert(0, "/home/claude/su_btxt-media/engine")
import numpy as np
from PIL import Image, ImageDraw, ImageOps, ImageFilter
import kit
from kit import LIME, BLACK, WHITE, F, wordmark, grain

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = HERE + "/img/"
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def load(name, box, focus=(0.5, 0.5)):
    return ImageOps.fit(Image.open(IMG + name).convert("RGB"), box, Image.LANCZOS, centering=focus)

def plate(src, lt, dur, top=120, sc=0, slide=False, pulse=False):
    im = Image.new("RGB", (W, H), BLACK)
    u = lt / dur; z = 1 + 0.14 * (1 - (1 - u) ** 2); w, h = src.size; cw, ch = int(w / z), int(h / z)
    dirx = 1 if sc % 2 else -1; ox = int(dirx * (w - cw) * (u - 0.5))
    l = (w - cw) // 2 + ox; t = (h - ch) // 2
    a = np.asarray(src.crop((l, t, l + cw, t + ch)).resize((w, h), Image.BILINEAR)).astype(np.float32) * 0.86
    if pulse:
        ph = (lt * 128 / 60) % 1.0; a = np.clip(a * (1 + 0.16 * np.exp(-ph * 7)), 0, 255)
    if slide and lt < 0.6:
        k = ease(lt / 0.6); sh = int((1 - k) * W * 0.6); a = np.roll(a, sh, axis=1); a[:, :sh] = 0
    y = np.linspace(0, 1, h)[:, None, None]; m = np.clip((y - 0.55) / 0.45, 0, 1) ** 1.3
    a = a * (1 - m) + np.array(BLACK) * m
    im.paste(Image.fromarray(a.astype(np.uint8)), (0, top)); return im

def head(im, text, y_bottom, size, lt, anim=True):
    k = 1.0 if not anim else ease(lt / 0.35)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    top = kit.headline(layer, 64, y_bottom, text, size, maxw=W - 130)
    if k < 1: layer.putalpha(layer.split()[3].point(lambda v: int(v * k)))
    im.paste(layer, (0, int((1 - k) * 60)), layer); return top

def small(d, text, y, col=LIME, size=32): d.text((66, y), text, font=F("ui", size), fill=col)

def para(d, text, y, col=(236, 232, 222), size=39, maxw=W - 140):
    f = F("ui", size); line = ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) > maxw: d.text((66, y), line, font=f, fill=col); y += int(size * 1.32); line = w
        else: line = t
    if line: d.text((66, y), line, font=f, fill=col); y += int(size * 1.32)
    return y

KS = load("lg_kevinsaunderson.jpg", (1080, 1240), (0.42, 0.4))
CC = load("lg_carlcraig.jpg", (1080, 1240), (0.66, 0.3))
O1 = load("lg_octaveone.jpg", (1080, 1240), (0.5, 0.35))
FB = load("flyer_bikini.jpg", (1080, 1240), (0.5, 0.35))
FS = load("flyer_soundit.jpg", (1080, 1240), (0.5, 0.3))
Y = 1400

def s1(im, d, lt):
    top = head(im, "Detroit se instala en Barcelona dos días seguidos este *febrero.*", Y, 80, lt, anim=False)
    small(d, "BARCELONA · 19 Y 20 DE FEBRERO", top - 56)
    para(d, "El viernes 19, Kevin Saunderson pincha en Bikini. El sábado 20, Carl Craig y Mike Banks abren la temporada de SOUNDIT en la Monumental.", Y + 30)

def s2(im, d, lt):
    head(im, "Saunderson, uno de los tres de Belleville, llega a Bikini con Mathew Jonson en *directo.*", Y, 74, lt)
    if lt > 0.5: para(d, "Comparten cabina con Laia, de 23:59 a 6:00. Las primeras entradas salen a 5,50 € y la última tanda se queda en 25 €.", Y + 30)

def s3(im, d, lt):
    head(im, "Al día siguiente, Carl Craig sube a la Monumental con Mike Banks a los *teclados.*", Y, 74, lt)
    if lt > 0.5: para(d, "Es la fiesta con la que SOUNDIT abre su temporada, dedicada entera a Detroit y de 15:00 a 22:00. La primera tanda está a 18 €.", Y + 30)

def s4(im, d, lt):
    head(im, "Octave One traen a la plaza su Mothership, el directo de los hermanos *Burden.*", Y, 74, lt)
    if lt > 0.5: para(d, "Sintetizadores, cajas de ritmos y secuenciadores para un directo que, según SOUNDIT, se basa en la improvisación. Completan el cartel HERMETICA y Klara Missyle.", Y + 30)

def vinyl(lt):
    im = Image.new("RGB", (W, H), BLACK); d = ImageDraw.Draw(im)
    cx, cy, R = W // 2, 700, 430
    rec = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); rd = ImageDraw.Draw(rec)
    rd.ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=(18, 18, 18))
    for r in range(R - 8, 150, -6):
        g = 26 + (r * 7) % 14; rd.ellipse((R - r, R - r, R + r, R + r), outline=(g, g, g), width=1)
    rd.ellipse((R - 150, R - 150, R + 150, R + 150), fill=LIME)
    f = F("head", 40); f2 = F("ui", 24)
    for txt, yy, ff in (("The Loft", R - 70, f), ("Razzmatazz", R - 18, f2), ("2009 · 2010", R + 26, f2)):
        tw = rd.textlength(txt, font=ff); rd.text((R - tw / 2, yy), txt, font=ff, fill=BLACK)
    rd.ellipse((R - 10, R - 10, R + 10, R + 10), fill=BLACK)
    ang = -lt * 200 * (1 + 0 * lt)  # 33 rpm ~ 200°/s
    rec = rec.rotate(ang, resample=Image.BICUBIC)
    # brillo fijo (no gira)
    sh = Image.new("L", (2 * R, 2 * R), 0); sd = ImageDraw.Draw(sh)
    sd.pieslice((0, 0, 2 * R - 1, 2 * R - 1), 200, 235, fill=40); sd.pieslice((0, 0, 2 * R - 1, 2 * R - 1), 20, 55, fill=30)
    sh = sh.filter(ImageFilter.GaussianBlur(30))
    im.paste(rec, (cx - R, cy - R), rec)
    white = Image.new("RGB", (2 * R, 2 * R), (255, 255, 255)); mask = Image.fromarray((np.asarray(sh) * (np.asarray(rec.split()[3]) > 0)).astype(np.uint8))
    im.paste(white, (cx - R, cy - R), mask)
    return im

def s5(im, d, lt):
    head(im, "No es la primera vez que Barcelona junta a esta gente en *febrero.*", Y, 76, lt)
    if lt > 0.5: para(d, "El 20 de febrero de 2009, The Loft celebró su séptimo aniversario en Razzmatazz con Carl Craig contra Kevin Saunderson. Un año después, el 19 de febrero de 2010, repitió con Carl Craig y Mike Banks.", Y + 30)

def s6(im, d, lt):
    ov = Image.new("RGB", (W, H), BLACK); im.paste(Image.blend(im, ov, 0.84))
    d = ImageDraw.Draw(im); wordmark(d, 64, 70, WHITE, 40)
    top = head(im, "Carl Craig ha pinchado en Barcelona muchas veces. Mike Banks, casi *nunca.*", 560, 74, 1.0, anim=False)
    y = para(d, "Fechas en Barcelona en nuestro recuento de carteles publicados:", 600, size=36, col=(200, 196, 186))
    rows = [("Carl Craig", "58 fechas desde 2005"), ("Octave One", "35 fechas desde 2007"), ("Kevin Saunderson", "24 fechas desde 2007"), ("Mike Banks", "3 fechas: Razzmatazz 2010, Bloc 2015 y Seaseaclub 2026")]
    y += 30
    for i, (n, v) in enumerate(rows):
        k = ease((lt - 0.4 - i * 0.5) / 0.4)
        if k <= 0: break
        col = LIME if n == "Mike Banks" else WHITE
        c = tuple(int(x * k) for x in col)
        d.text((66, y), n, font=F("head", 54), fill=c); y += 66
        y = para(d, v, y, col=tuple(int(x * k) for x in (236, 232, 222)), size=38) + 22
    if lt > 3.4: para(d, "Por eso la tarde del sábado 20 pesa más de lo que parece en el cartel.", y + 30, col=LIME, size=40)

def end(im, d, lt):
    d.rectangle((0, 0, W, H), fill=LIME)
    f = F("head", 112); t = "Síguenos:"; d.text(((W - d.textlength(t, font=f)) / 2, 760), t, font=f, fill=BLACK)
    f2 = F("head", 120); t2 = "@su_btxt"; d.text(((W - d.textlength(t2, font=f2)) / 2, 900), t2, font=f2, fill=BLACK)
    f3 = F("ui", 34); t3 = "La letra pequeña de la música de club."; d.text(((W - d.textlength(t3, font=f3)) / 2, 1080), t3, font=f3, fill=BLACK)

SC = [("img", KS, 6.8, s1, {}), ("img", FB, 6.6, s2, {"slide": True}), ("img", CC, 6.8, s3, {}), ("img", FS, 1.6, None, {"slide": True}),
      ("img", O1, 7.4, s4, {"pulse": True}), ("vin", None, 8.4, s5, {}), ("img", CC, 9.0, s6, {}), (None, None, 2.6, end, {})]

def render(out, stills=None):
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "14M", "-bufsize", "28M",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", out], stdin=subprocess.PIPE)
    want = set(int(round(s * FPS)) for s in (stills or [])); frames = []; fi = 0
    for si, (kind, src, dur, draw, kw) in enumerate(SC):
        n = int(round(dur * FPS))
        for k in range(n):
            lt = k / FPS
            if fi not in want and not p: fi += 1; continue
            if kind == "img": im = grain(plate(src, lt, dur, sc=si, **kw), 5, fi % 5); wordmark(ImageDraw.Draw(im), 64, 70, WHITE, 40)
            elif kind == "vin": im = grain(vinyl(lt), 4, fi % 5); wordmark(ImageDraw.Draw(im), 64, 70, WHITE, 40)
            else: im = Image.new("RGB", (W, H), LIME)
            if draw is s3 and False: pass
            if draw: draw(im, ImageDraw.Draw(im), lt)
            elif kind == "img":  # flyer de SOUNDIT sin texto encima: solo entra
                pass
            if lt < 0.12 and fi > 0:
                a = np.asarray(im).astype(np.float32); k2 = 0.25 * (1 - lt / 0.12)
                im = Image.fromarray(np.clip(a * (1 - k2) + np.array(LIME) * k2, 0, 255).astype(np.uint8))
            if p: p.stdin.write(im.tobytes())
            else: frames.append(im)
            fi += 1
    if p: p.stdin.close(); p.wait(); print("ok", out, fi / FPS)
    else:
        s = Image.new("RGB", (300 * len(frames), 533))
        for j, fr in enumerate(frames): s.paste(fr.resize((300, 533)), (j * 300, 0))
        s.save(out, quality=85); frames[0].save(HERE + "/frame0.jpg", quality=92); print("stills", out)

if __name__ == "__main__":
    if len(sys.argv) > 1: render(sys.argv[1], [float(x) for x in sys.argv[2:]])
    else: render(HERE + "/su_btxt_detroit_bcn_sin_musica.mp4")
