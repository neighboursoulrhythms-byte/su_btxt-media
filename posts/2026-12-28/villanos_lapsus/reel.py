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
VID = "/home/claude/banco/videos/"
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def load(name, box, focus=(0.5, 0.5)):
    return ImageOps.fit(Image.open(IMG + name).convert("RGB"), box, Image.LANCZOS, centering=focus)


def plate(src, lt, dur, top=150, zoom=0.05, dark=False, sc=0, club=False, slide=False):
    """foto arriba con fundido a negro; cámara en movimiento, luz que late a 124 bpm en las fotos de la sala"""
    im = Image.new("RGB", (W, H), BLACK)
    u = lt / dur; z = 1 + 0.16 * (1 - (1 - u) ** 2); w, h = src.size; cw, ch = int(w / z), int(h / z)
    dirx = 1 if sc % 2 else -1; ox = int(dirx * (w - cw) * (u - 0.5)); oy = int(3 * np.sin(lt * 9.0))
    l = (w - cw) // 2 + ox; t = (h - ch) // 2 + oy
    p = src.crop((l, t, l + cw, t + ch)).resize((w, h), Image.BILINEAR)
    a = np.asarray(p).astype(np.float32)
    if dark: a *= 0.78
    if club:
        ph = (lt * 124 / 60) % 1.0; a = np.clip(a * (1 + 0.22 * np.exp(-ph * 7)), 0, 255)
    if slide and lt < 0.6:
        k = 1 - (1 - lt / 0.6) ** 3; sh = int((1 - k) * W * 0.6)
        a = np.roll(a, sh, axis=1); a[:, :sh] = 0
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
    top = kit.headline(layer, 64, y_bottom, text, size, maxw=W - 130)
    if k < 1: layer.putalpha(layer.split()[3].point(lambda v: int(v * k)))
    im.paste(layer, (0, int((1 - k) * 60)), layer)
    return top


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

Y = 1440
NAMES = ['Acid Hero', 'Acid Pauli', 'Andres Morales', 'Aries', 'Axel Boman', 'Cal Jader', 'CARISTA', 'Cinthie', 'Clyde', 'COEO', 'Crazy P', 'Dam Swindle', 'Damian Schwartz', 'Dan Shake', 'Danilo Plessow', 'Dave Lee', 'DJ Deep', 'DJ F', 'DJ Marcelle', 'DJ MBA', 'DJ Mois', 'DjRUM', 'ESTRELLA OR', 'Etienne De Crecy', 'F-on', 'Flaca', 'Floyd Lavine', 'freedomB', 'Hercules & Love Affair', 'Horse Meat Disco', 'ISAAC ARGA', 'Ivan Smagghe', 'Javi Frias', 'Jeremy Underground', 'Jimpster', 'Jose Rico', 'Kiko Navarro', 'KLAU', 'Kraak & Smaak', 'Kyle Hall', 'La Ind0', 'Laurence Guy', 'Lefto Early Bird', 'Lindstrom', 'Madame Excuse', 'Marcellus Pittman', 'Marcos Boricua', 'Mari.te', 'Matthew Herbert', 'Maya B', 'Mena G', 'Mount Kimbie', 'Nacho Marco', 'Nickodemus', 'Nil Cast', 'Nils Hoffmann', 'okgiorgio', 'Omar-S', 'Onelia', 'Paquita Gordon', 'Quantic', 'Rafa Santos', 'Rasto', 'Rayko', 'Romare', 'Sadar Bahar', 'Sama Yax', 'Satoshi Tomiie', 'SENDA FATAL', 'Specter', 'Steve Bug', 'Susobrino', 'System Olympia', 'Tarzsa', 'tINI', 'Tom Parada', 'Toni Aparisi', 'Tour-Maubourg', 'unsui', 'xacome', 'You_el', 'Yuksek']


def s1(im, d, lt):
    top = head(im, "Lapsus, el equipo de LAUT en Barcelona, se pone al frente de un club de *Madrid.*", Y, 80, lt, anim=False)
    small(d, "CLUB VILLANOS · MADRID · LAPSUS", top - 56)
    para(d, "Lapsus ha tomado la dirección artística de Club Villanos, la parte de club de la Sala Villanos. Empezaron a trabajar con la sala en octubre y el acuerdo no tiene fecha de fin.", Y + 30)


def s2(im, d, lt):
    head(im, "Su lema es que el mayor éxito de un club es que el propio club sea el *cabeza* de cartel.", Y, 76, lt)
    if lt > 0.5: para(d, "Lo dicen Albert Salinas, fundador de Lapsus, y Mario G. Quelart, su director artístico. Ahora lo ponen a prueba en el local de la calle Bernardino Obregón donde estuvo la Sala Caracol durante unos 30 años.", Y + 30)


def s3(im, d, lt):
    ov = Image.new("RGB", (W, H), BLACK); im.paste(Image.blend(im, ov, 0.82))
    d = ImageDraw.Draw(im); wordmark(d, 64, 70, WHITE, 40)
    head(im, "En 2026, Villanos ya se programaba casi todo por su *cuenta.*", 420, 72, 1.0, anim=False)
    para(d, "El propio club firmó 56 noches en su sala. Por sus carteles de este año han pasado %d artistas:" % len(NAMES), 445, size=38)
    f = F("ui", 31); x, y = 66, 600; lh = 44
    for i, n in enumerate(NAMES):
        t = n + ("  ·  " if i < len(NAMES) - 1 else "")
        k = min(1.0, max(0.0, (lt - 0.3 - i * 0.025) / 0.25))
        if k <= 0: break
        if x + d.textlength(n, font=f) > W - 66: x = 66; y += lh
        col = LIME if n in ("Nacho Marco", "Acid Hero") else (236, 232, 222)
        col = tuple(int(c * k) for c in col)
        d.text((x, y), t, font=f, fill=col); x += d.textlength(t, font=f)
    if lt > 3.2: para(d, "En lima, los dos que más repiten: Nacho Marco, en cartel 9 noches, y Acid Hero, en 5.", y + 70, col=LIME, size=32)


def s4(im, d, lt):
    head(im, "El sonido de enero no se va a parecer al del año que *acaba.*", Y, 78, lt)
    if lt > 0.5: para(d, "Después de un 2026 con mucho disco y mucho house, el ciclo nuevo lo abre ALTEREGO el martes 5 de enero, víspera de Reyes, con Phase Fatale en la cabina.", Y + 30)


def s4b(im, d, lt):
    head(im, "La segunda quincena trae a Mathew Jonson en *directo.*", Y, 80, lt)
    if lt > 0.5: para(d, "Será el sábado 16 de enero. Dos semanas después, el viernes 29, llega Photek, uno de los nombres grandes del drum and bass británico.", Y + 30)


def s5(im, d, lt):
    head(im, "DjRUM vuelve a Villanos, donde ya pinchó en *marzo.*", Y, 80, lt)
    if lt > 0.5: para(d, "Aquella noche del 28 de marzo fue una de las que más gente movió en la sala en todo el año. Repite el 15 de enero de la mano de CEE, el sello de club de Lapsus, y de momento es la fecha de enero que más interés despierta.", Y + 30)


def s6(im, d, lt):
    head(im, "Los colectivos de Madrid también van a tener su *noche.*", Y, 80, lt)
    if lt > 0.5: para(d, "Lapsus quiere trabajar de forma estable con ALTEREGO, Relativa Radio, Casa Pangea y MATE. Promete, además, mejor sonido, más luz y una imagen nueva firmada por el estudio madrileño Lamworld.", Y + 30)


def s7(im, d, lt):
    head(im, "La apuesta saldrá bien si la gente va a Villanos sin mirar el *cartel.*", Y, 78, lt)
    if lt > 0.5: para(d, "Lapsus cuenta que parte de la noche de Madrid se ha ido a salas de las afueras por las condiciones de algunos clubs. Si Villanos llena por su propio nombre, habrá ganado algo más que una buena temporada.", Y + 30)


def end(im, d, lt):
    d.rectangle((0, 0, W, H), fill=LIME)
    f = F("head", 112); t = "Síguenos:"; d.text(((W - d.textlength(t, font=f)) / 2, 760), t, font=f, fill=BLACK)
    f2 = F("head", 120); t2 = "@su_btxt"; d.text(((W - d.textlength(t2, font=f2)) / 2, 900), t2, font=f2, fill=BLACK)
    f3 = F("ui", 34); t3 = "La letra pequeña de la música de club."; d.text(((W - d.textlength(t3, font=f3)) / 2, 1080), t3, font=f3, fill=BLACK)


SC = [("vid", ("villanos_2026-10-16_IMG_0749.mp4", 2.0), 6.0, s1), ("vid", ("villanos_2026-10-16_IMG_0750.mp4", 3.0), 6.6, s2), ("vid", ("villanos_2026-10-16_IMG_0751.mp4", 20.0), 8.0, s3),
      ("img", FF, 6.0, s4), ("img", MJ, 5.4, s4b), ("img", DJRUM, 6.8, s5), ("vid", ("villanos_2026-10-16_IMG_0752.mp4", 4.0), 6.4, s6),
      ("vid", ("villanos_2026-10-16_IMG_0753.mp4", 2.0), 6.8, s7), (None, None, 2.4, end)]


def render(out, stills=None):
    p = None
    if not stills:
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "14M", "-bufsize", "28M",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", out], stdin=subprocess.PIPE)
    want = set(int(round(s * FPS)) for s in (stills or [])); frames = []; fi = 0
    for si, (kind, src, dur, draw) in enumerate(SC):
        n = int(round(dur * FPS)); c = Clip(src[0], src[1], dur) if kind == "vid" else None
        for k in range(n):
            lt = k / FPS
            if kind == "img":
                top = 120
                im = plate(src, lt, dur, top=top, zoom=0.06, dark=True, sc=si,
                           club=src is SALA or src is CLUB or src is SALA2 or src is CLUB2 or src is SALA3,
                           slide=(src is FF or src is DJRUM or src is MJ))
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
