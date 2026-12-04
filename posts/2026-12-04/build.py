"""su_btxt · viernes 4/12/2026 · Jeff Mills en la Monumental (T1 negro + notas), Maceo Parker (T4 tres discos), stories."""
import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit, v4
from kit import W, H, LIME, BLACK, WHITE, F, wordmark, headline, grain

spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note, black, vinyl, para = b1.note, b1.black, b1.vinyl, b1.para
NOIR = b1.NOIR

OUT = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1204"; os.makedirs(TMP, exist_ok=True)


# ---------------- JEFF MILLS · MONUMENTAL ----------------
def mills():
    o = OUT + "/mills"; os.makedirs(o, exist_ok=True)
    frame("IMG_3950.mp4", 14, TMP + "/m1.jpg")
    kit.t1(TMP + "/m1.jpg", o + "/s1.jpg", "Jeff Mills va a pinchar en una antigua *plaza de toros*",
           kicker="SOUNDIT · sábado 12 de diciembre · Barcelona", tagtxt="BARCELONA",
           cred="Imagen de archivo de su_btxt, no es de SOUNDIT", size=92)
    note(o + "/s2.jpg",
         "A las ocho de la tarde, cuando un club todavía está vacío, sube Detroit a la cabina.",
         "SOUNDIT lleva a Jeff Mills a la Monumental de Barcelona el sábado 12. "
         "Antes calientan zizi k (16:00), Imox (17:30) y el directo a cuatro manos de Surgeon y Nørbak (19:00).", seed=5)
    black(o + "/s3.jpg", "Más de 3.300 personas ya lo tienen marcado en RA. Y faltan *ocho días.*",
          foot="Apuntados en Resident Advisor a 4/12, no entradas vendidas.", size=84, seed=7)
    note(o + "/s4.jpg",
         "Techno de Detroit con el cielo de diciembre encima. Abrígate y lleva tapones.",
         "Entradas desde 22 €. Para mayores de 18.\n"
         "Quien quiera seguir tiene afterparty: Function, Voiski y DJ Fra en Astin, y Ben Sterling e Indra Traferri en Nitsa.\n"
         "Fuente: ficha oficial del evento en Resident Advisor.", seed=9)


# ---------------- MACEO PARKER · TRES DISCOS ----------------
def disc(out, num, title, meta, label, paras, seed):
    im = Image.new("RGB", (W, H), v4.BG)
    vinyl(im, W - 330, 470, 300, label, seed)
    v4.sparkle(im, seed, 3, (60, 150, 520, 330))
    d = ImageDraw.Draw(im)
    wordmark(d, 56, 52, WHITE, 34)
    y = v4.head(d, 58, 800, f"{num}. {title}", 84, (250, 250, 247), W - 110)
    d.text((62, y + 6), meta, font=v4.F("tiny", 28), fill=(175, 172, 165))
    bw = 640
    hgt = v4.box_h(bw, paras)
    v4.textbox(im, W - bw - 40, H - 90 - hgt, bw, paras)
    im = grain(im, 4, seed)
    im.save(out, quality=93)


def maceo():
    o = OUT + "/maceo"; os.makedirs(o, exist_ok=True)
    im = Image.new("RGB", (W, H), v4.BG)
    vinyl(im, W // 2, 430, 330, "MACEO PARKER\nSAXO", 4)
    v4.sparkle(im, 11, 4, (60, 120, W - 60, 300))
    im = grain(im, 4, 2); d = ImageDraw.Draw(im)
    wordmark(d)
    kit.tag(d, "3 DISCOS")
    top = headline(im, 56, H - 130, "El saxo de James Brown se ha ido a los 83. Se queda en la *pista*", 80)
    d = ImageDraw.Draw(im)
    d.text((58, top - 50), "Maceo Parker, en tres discos", font=F("ui", 27), fill=(225, 222, 212))
    im.save(o + "/s1.jpg", quality=93)

    disc(o + "/s2.jpg", "01", "Papa's Got a Brand New Bag", "James Brown", "JAMES BROWN\nPAPA'S GOT…",
         ["Maceo entró en la banda de James Brown en 1964 y aquí ya está soplando.",
          "Es el momento en que el soul empieza a convertirse en otra cosa."], 21)
    disc(o + "/s3.jpg", "02", "Cold Sweat", "James Brown", "JAMES BROWN\nCOLD SWEAT",
         ["Si alguna vez has bailado funk en un club, es muy probable que te la hayan puesto.",
          "Escucha los vientos: ahí está él."], 33)
    disc(o + "/s4.jpg", "03", "Roots Revisited", "Maceo Parker, 1990", "MACEO PARKER\n1990",
         ["Ya con su nombre en la portada.",
          "Soul-jazz que llegó al número 1 de la lista de jazz de Billboard. Para ponerlo en casa, con tiempo."], 45)
    note(o + "/s5.jpg",
         "Gracias por tanto swing, Maceo.",
         "Después de Brown tocó con las bandas de George Clinton y, desde finales de los noventa, "
         "grabó y salió de gira con Prince y The New Power Generation.\n"
         "Su muerte se anunció el miércoles 2 en sus perfiles oficiales.\n"
         "Fuente: Associated Press.", seed=13)


# ---------------- STORIES ----------------
SW, SH = 1080, 1920


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "/home/claude/banco/videos/{video}" -frames:v 1 -q:v 2 "{out}"')


def meme_story(src, out, text, t):
    """tarjeta blanca tipo post sobre foto de club a sangre (formato favorito de Diego)"""
    base = grain(kit.warm(kit.fit(src, (SW, SH))), 5)
    im = base.copy(); d = ImageDraw.Draw(im)
    f = F("post", 52); ls = []
    for p in text.split("\n"):
        ls += [" ".join(w for w, _ in l) for l in kit.lines_of(d, p, f, SW - 260)]
    ch = 150 + len(ls) * 68 + 60
    x0, y0 = 70, (SH - ch) // 2 - 80
    d.rounded_rectangle((x0, y0, SW - 70, y0 + ch), 28, fill=WHITE)
    d.ellipse((x0 + 40, y0 + 36, x0 + 104, y0 + 100), fill=BLACK)
    wordmark(d, x0 + 52, y0 + 50, WHITE, 20)
    d.text((x0 + 124, y0 + 44), "su_btxt", font=F("ui", 30), fill=BLACK)
    d.text((x0 + 124, y0 + 80), "@su_btxt", font=F("uim", 24), fill=(120, 120, 120))
    y = y0 + 150
    for ln in ls:
        d.text((x0 + 44, y), ln, font=f, fill=BLACK); y += 68
    d.text((66, SH - 120), "Imagen de archivo", font=F("uim", 22), fill=(220, 215, 205))
    im.save(out, quality=92)


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    frame("IMG_6719.mp4", 12, TMP + "/f1.jpg")
    kit.story(TMP + "/f1.jpg", o + "/st1_1030.jpg", title="El plan más apuntado del puente en Madrid empieza a las *17:00*",
              sub="A las 13:00, Madrid contra Barcelona en RA.", sticker="PUENTE", cred="Imagen de archivo")
    frame("IMG_1699.mp4", 20, TMP + "/f2.jpg")
    kit.story(TMP + "/f2.jpg", o + "/st2_1305.jpg", title="Madrid tira de gildas. Barcelona, hasta las *seis*",
              sub="El puente según RA. Reel nuevo.", sticker="NUEVO REEL", cred="Imagen de archivo")
    frame("IMG_3952.mp4", 8, TMP + "/f3.jpg")
    kit.story(TMP + "/f3.jpg", o + "/st3_1935.jpg", title="Jeff Mills en la *Monumental*",
              sub="Sábado 12 · SOUNDIT · Barcelona", sticker="NUEVO POST", cred="Imagen de archivo")
    frame("IMG_1701.mp4", 20, TMP + "/f4.jpg")
    meme_story(TMP + "/f4.jpg", o + "/st4_2200_meme.jpg",
               "el puente de diciembre es el único finde del año en que «el lunes no curro» es verdad. y aun así llegas tarde a todo.", 0)
    # alternativa si no hay OK al meme: aviso de Maceo
    im = Image.new("RGB", (W, H), NOIR)
    vinyl(im, W // 2, H // 2 - 40, 380, "MACEO PARKER\nSAXO", 7)
    big = Image.new("RGB", (SW, SH), NOIR); big.paste(im, (0, 120)); big.save(TMP + "/vin.jpg", quality=95)
    kit.story(TMP + "/vin.jpg", o + "/st4_2200_maceo.jpg", title="Tres discos de *Maceo Parker*",
              sub="Para despedirle esta noche, con volumen.", sticker="NUEVO POST")


if __name__ == "__main__":
    mills(); maceo(); stories(); print("ok")
