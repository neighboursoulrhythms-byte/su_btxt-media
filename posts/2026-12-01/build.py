"""su_btxt · 1/12/2026 · Ombra (carrusel tipográfico), Delano Smith (T4 radar tipográfico), stories."""
import sys, os
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw, ImageOps
import numpy as np
import kit, v4
from kit import W, H, LIME, BLACK, WHITE, F, wordmark, headline, grain

OUT = os.path.dirname(os.path.abspath(__file__))
CREAM = (243, 238, 226)
INK = (20, 19, 17)
NOIR = (12, 12, 12)


def paper(seed=1):
    im = Image.new("RGB", (W, H), CREAM)
    return grain(im, 4, seed)


def noir(seed=2):
    return grain(Image.new("RGB", (W, H), NOIR), 5, seed)


def para(d, x, y, text, font, col, maxw, lh):
    for p in text.split("\n"):
        for ln in kit.lines_of(d, p, font, maxw):
            d.text((x, y), " ".join(w for w, _ in ln), font=font, fill=col); y += lh
        y += lh // 2
    return y


def note(out, big, small="", seed=1):
    """nota crema: titular negro Bricolage, texto Inter, wordmark negro"""
    im = paper(seed); d = ImageDraw.Draw(im)
    wordmark(d, 56, 52, INK, 34)
    y = 230
    y = para(d, 64, y, big, F("head", 74), INK, W - 140, 84)
    if small:
        para(d, 66, y + 30, small, F("uim", 36), (55, 52, 47), W - 150, 50)
    im.save(out, quality=93)


def black(out, text, kicker="", tagtxt="", size=84, foot="", seed=2, y_bottom=None):
    """slide negra: texto blanco grande (Bricolage) con *marcador* lima opcional"""
    im = noir(seed); d = ImageDraw.Draw(im)
    wordmark(d)
    if tagtxt: kit.tag(d, tagtxt)
    top = headline(im, 56, y_bottom or H - 170, text, size)
    d = ImageDraw.Draw(im)
    if kicker: d.text((58, top - 52), kicker, font=F("ui", 27), fill=(225, 222, 212))
    if foot: d.text((58, H - 110), foot, font=F("uim", 24), fill=(170, 166, 156))
    im.save(out, quality=93)


# ---------------- OMBRA ----------------
def ombra():
    o = OUT + "/ombra"; os.makedirs(o, exist_ok=True)
    black(o + "/s1.jpg",
          "La escena oscura de Barcelona pidió algo más que un comunicado. Lo tuvo en *cuatro días*",
          kicker="Ombra Festival se queda sin director artístico", tagtxt="BARCELONA", size=86)
    note(o + "/s2.jpg",
         "Dos stories bastaron.",
         "Sergi Ribó (Serx Einheri), director artístico de Ombra desde su primera edición en 2018, "
         "compartió dos gráficos de Save Europe Act, una campaña europea de ultraderecha contra la inmigración.\n"
         "En uno salía un avión despegando sobre «Send Them Back». En el otro, «Remigration Saves Europe».", seed=3)
    black(o + "/s3.jpg",
          "El 26 de noviembre el festival dijo que en Ombra no caben el racismo ni la xenofobia. Sin nombrarle.",
          foot="Artistas como EKATA, Venus Fatale o Clement Haktion (law and haktion) pidieron más.\n", size=72, seed=5,
          y_bottom=H - 330)
    im = Image.open(o + "/s3.jpg"); d = ImageDraw.Draw(im)
    para(d, 58, H - 250, "«El silencio no es una opción», escribió EKATA.", F("ui", 34), (240, 236, 226), W - 120, 44)
    im.save(o + "/s3.jpg", quality=93)
    note(o + "/s4.jpg",
         "El lunes 30 se fue.",
         "Ribó comunicó a Resident Advisor que deja Ombra con efecto inmediato. Dice que sus posts son personales, "
         "que asume toda la responsabilidad y que no apoya las deportaciones indiscriminadas.\n"
         "El director del festival, Raúl Gayo, insiste en que Ombra rechaza y condena ese discurso.", seed=7)
    note(o + "/s5.jpg",
         "La pista oscura siempre fue de los que no encajaban en otro sitio. Que siga siéndolo.",
         "Ombra vuelve del 8 al 10 de octubre de 2027.\nFuente: Resident Advisor y comunicados de Ombra.", seed=9)


# ---------------- DELANO SMITH (T4 tipográfico) ----------------
def vinyl(im, cx, cy, r, label_txt="", seed=0):
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(8, 8, 8))
    for k in range(18, int(r * 0.98), 5):
        c = 22 + (k * 7 + seed) % 14
        d.ellipse((cx - k - r * 0.36 + 18, cy - k - r * 0.36 + 18, cx + k + r * 0.36 - 18, cy + k + r * 0.36 - 18), outline=(c, c, c), width=1) if False else None
    for rr in range(int(r * 0.38), int(r * 0.985), 4):
        c = 18 + (rr * 13 + seed) % 16
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(c, c, c), width=1)
    # brillo
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    ang = np.arctan2(yy - cy, xx - cx); dist = np.hypot(yy - cy, xx - cx)
    mask = (dist < r * 0.985) & (dist > r * 0.38)
    shine = (np.cos(2 * (ang + 0.7)) ** 8) * 26
    a[mask] += shine[mask][:, None]
    im.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
    d = ImageDraw.Draw(im)
    lr = int(r * 0.34)
    d.ellipse((cx - lr, cy - lr, cx + lr, cy + lr), fill=LIME)
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(8, 8, 8))
    if label_txt:
        f = v4.F("box", 22)
        for i, ln in enumerate(label_txt.split("\n")):
            tw = d.textlength(ln, font=f)
            d.text((cx - tw / 2, cy - lr * 0.62 + i * 28), ln, font=f, fill=(14, 14, 14))


def t4_disc(out, num, title, meta, paras, seed):
    im = Image.new("RGB", (W, H), v4.BG)
    vinyl(im, W - 330, 470, 300, "DELANO SMITH\n" + meta.upper(), seed)
    v4.sparkle(im, seed, 3, (60, 150, 520, 330))
    d = ImageDraw.Draw(im)
    wordmark(d, 56, 52, WHITE, 34)
    y = v4.head(d, 58, 800, f"{num}. {title}", 92, (250, 250, 247), W - 110)
    d.text((62, y + 6), meta, font=v4.F("tiny", 28), fill=(175, 172, 165))
    bw = 640
    hgt = v4.box_h(bw, paras)
    v4.textbox(im, W - bw - 40, H - 90 - hgt, bw, paras)
    im = grain(im, 4, seed)
    im.save(out, quality=93)


def delano():
    o = OUT + "/delano"; os.makedirs(o, exist_ok=True)
    # portada
    im = Image.new("RGB", (W, H), v4.BG)
    vinyl(im, W // 2, 430, 330, "DELANO SMITH\nDETROIT", 4)
    v4.sparkle(im, 11, 4, (60, 120, W - 60, 300))
    im = grain(im, 4, 2); d = ImageDraw.Draw(im)
    wordmark(d)
    kit.tag(d, "3 DISCOS")
    top = headline(im, 56, H - 130, "Delano Smith ya pinchaba en *Detroit* cuando el house todavía no tenía nombre", 78)
    d = ImageDraw.Draw(im)
    d.text((58, top - 50), "Tres discos para entenderle", font=F("ui", 27), fill=(225, 222, 212))
    im.save(o + "/s1.jpg", quality=93)

    t4_disc(o + "/s2.jpg", "01", "An Odyssey", "Sushitech, 2012",
            ["Su primer álbum llegó treinta y cuatro años después de su primera sesión.",
             "Es el disco que sacó su house profundo de Detroit al resto del mundo."], 21)
    t4_disc(o + "/s3.jpg", "02", "Twilight", "Sushitech, 2014",
            ["Bucles sin prisa, graves con aire de dub.",
             "Para la hora en la que ya nadie mira el móvil."], 33)
    t4_disc(o + "/s4.jpg", "03", "Detroit Lost Tapes", "Sushitech, 2017",
            ["Un disco de archivo. El título ya lo cuenta: cintas de Detroit que estaban perdidas."], 45)
    note(o + "/s5.jpg",
         "Gracias por tanto groove, Delano.",
         "Con Norm Talley y Mike «Agent X» Clark montó Detroit Beatdown. Con Tony Foster, el sello Mixmode. "
         "Empezó a pinchar en 1978, a la sombra de Ken Collier, y no paró de llevar Detroit por medio mundo.\n"
         "Fuentes: Resident Advisor, Discogs y el comunicado de su familia.", seed=13)


# ---------------- STORIES ----------------
SW, SH = 1080, 1920


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "/home/claude/banco/videos/{video}" -frames:v 1 -q:v 2 "{out}"')


def solid(out, col=NOIR):
    grain(Image.new("RGB", (SW, SH), col), 5, 4).save(out, quality=95)


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    tmp = "/tmp/claude-0/st"; os.makedirs(tmp, exist_ok=True)
    frame("IMG_1698.mp4", 20, tmp + "/f1.jpg")
    kit.story(tmp + "/f1.jpg", o + "/st1_1030.jpg", title="Hasta las *8:00*",
              sub="Mondo Disko alarga el puente. Domingo 6 y lunes 7.", sticker="PUENTE EN MADRID",
              cred="Imagen de archivo")
    solid(tmp + "/black.jpg")
    kit.story(tmp + "/black.jpg", o + "/st2_1305.jpg", title="Ombra se queda sin *director* artístico",
              sub="Cuatro días, del comunicado a la salida.", sticker="NUEVO POST")
    frame("IMG_4009.mp4", 12, tmp + "/f3.jpg")
    kit.story(tmp + "/f3.jpg", o + "/st3_1935.jpg", title="El lunes es *festivo*",
              sub="Y Mondo Disko lo sabe. Reel nuevo.", sticker="NUEVO REEL", cred="Imagen de archivo")
    # Delano: vinilo
    im = Image.new("RGB", (SW, SH), NOIR)
    global H
    vinyl_story = Image.new("RGB", (W, H), NOIR); vinyl(vinyl_story, W // 2, H // 2 - 40, 380, "DELANO SMITH\nDETROIT", 7)
    im.paste(vinyl_story, (0, 120))
    im.save(tmp + "/vin.jpg", quality=95)
    kit.story(tmp + "/vin.jpg", o + "/st4_2200.jpg", title="Tres discos de *Delano Smith*",
              sub="Para escuchar esta noche, mejor en vinilo.", sticker="NUEVO POST")


if __name__ == "__main__":
    ombra(); delano(); stories(); print("ok")
