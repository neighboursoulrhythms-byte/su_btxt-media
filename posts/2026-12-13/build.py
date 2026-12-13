"""su_btxt · domingo 13/12/2026 · M40 Records (T1 + nota + foto), Premio Ruido (portada negra + cartel + nota), Vault (nota única), stories."""
import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit
from kit import F, wordmark, WHITE, BLACK, LIME, grain, W, H

spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note, black, noir = b1.note, b1.black, b1.noir
spec4 = importlib.util.spec_from_file_location("b4", "/home/claude/media/posts/2026-12-04/build.py")
b4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(b4)
meme_story = b4.meme_story

OUT = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1213"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
ARCH = "Imagen de archivo de su_btxt · no es de esta fiesta"


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{video}" -frames:v 1 -q:v 2 "{out}"')
    return out


def photo_text(src, out, text, sub="", cred="", focus=(0.5, 0.5), size=88):
    im = kit.shade(grain(kit.warm(kit.fit(src, (W, H), focus))), bk=0.9)
    d = ImageDraw.Draw(im); wordmark(d)
    kit.headline(im, 56, H - 190 if sub else H - 130, text, size)
    d = ImageDraw.Draw(im)
    if sub: d.text((58, H - 170), sub, font=F("ui", 30), fill=(236, 232, 222))
    if cred: kit.credit(d, cred)
    im.save(out, quality=93)


def m40():
    o = OUT + "/m40"; os.makedirs(o, exist_ok=True)
    kit.t1(frame("IMG_1699.mp4", 6, TMP + "/m1.jpg"), o + "/s1.jpg",
           "Se llama como la *M-40* y su primer disco, como un barrio de Vallecas",
           kicker="M40 Records · nuevo sello de Madrid · sábado 19 en Cadavra",
           tagtxt="SELLO", cred=ARCH, size=88)
    note(o + "/s2.jpg",
         "Un solo vinilo en el catálogo. Y ya tiene fiesta propia.",
         "M40 Records se estrenó en julio con «Santa Eugenia EP», un vinilo de cuatro temas firmados por "
         "Victor Reyes, Mirko Felicioli, Stefano Andriezzi y Santiago Uribe. De momento es todo lo que han publicado.\n"
         "El sábado 19 lo bajan a la pista en Cadavra, y Resident Advisor ya ha metido la noche entre sus "
         "recomendaciones de la semana en Madrid.", seed=31)
    photo_text(frame("IMG_4008.mp4", 6, TMP + "/m3.jpg"), o + "/s3.jpg",
               "Del vinilo a la pista, con Andriezzi a los *mandos*",
               sub="Stefano Andriezzi, Victor Reyes, Pillen y Uri · Cadavra · sáb 19/12",
               cred=ARCH, size=86)


RUIDO = [("Aiko el grupo", "Señales brutales"), ("Alcalá Norte", "Dejémoslo como estaba"),
         ("Anni B Sweet", "Alegría"), ("Arde Bogotá", "Manufacturas del Club de la Gente Sola"),
         ("El Diablo de Shanghái", "Testamento"), ("Mala Gestión", "Hacemos lo que podemos"),
         ("Maria Arnal", "AMA"), ("Marina Herlop", "Dja Dja"),
         ("Nacho Vegas", "Vidas semipreciosas"), ("Paco, te quiero", "Hay un pez naranja en el suelo del metro"),
         ("Triángulo de Amor Bizarro", "Mi catedral"),
         ("Viva Belgrado", "Mientras el Guadalquivir fluye y fluye y fluye")]


def cartel(out):
    im = noir(9); d = ImageDraw.Draw(im)
    wordmark(d); kit.tag(d, "LOS 12")
    d.text((58, 150), "PREMIO RUIDO 2026 · ÁLBUM NACIONAL DEL AÑO", font=F("ui", 28), fill=LIME)
    fa, fb = F("head", 40), F("uim", 27)
    y = 212
    for a, t in RUIDO:
        d.text((58, y), a, font=fa, fill=(250, 250, 247))
        if a == "Marina Herlop":
            wa = d.textlength(a, font=fa)
            d.ellipse((58 + wa + 16, y + 18, 58 + wa + 30, y + 32), fill=LIME)
        d.text((60, y + 48), "«" + t + "»", font=fb, fill=(200, 196, 186))
        y += 85
    d.text((58, H - 98), "Por orden alfabético. Gala: 10 de febrero de 2027, Madrid. Fuente: PAM vía Que.es, 11/12.",
           font=F("uim", 21), fill=(160, 156, 146))
    im.save(out, quality=93)


def ruido():
    o = OUT + "/ruido"; os.makedirs(o, exist_ok=True)
    black(o + "/s1.jpg",
          "Doce discos, un solo premio. Y el único sin sello es el de *Marina Herlop*",
          kicker="Premio Ruido 2026 · finalistas al álbum nacional del año", tagtxt="ESPAÑA", size=88,
          foot="Desliza: los doce finalistas y nuestra apuesta.")
    cartel(o + "/s2.jpg")
    note(o + "/s3.jpg",
         "Nuestra apuesta: el disco que no cabe en ningún cajón.",
         "«Dja Dja», de Marina Herlop, es el único de los doce que sale autoeditado. Compite en la misma "
         "categoría que el rock de Arde Bogotá o el rap de Mala Gestión, porque en este premio no hay géneros: "
         "gana un disco y punto.\n"
         "Tres de los finalistas ya saben lo que es llevárselo. Nosotros queremos que este año gane el más raro de la lista.",
         seed=32)


def vault():
    o = OUT + "/vault"; os.makedirs(o, exist_ok=True)
    note(o + "/s1.jpg",
         "«Seguimos creyendo en el mundo por el que peleábamos». Vault, la plataforma de James Blake, cierra el 31 de diciembre.",
         "Pagabas una cuota al mes a un artista y escuchabas su música inédita. Así de sencillo. "
         "En su despedida lo reconocen sin rodeos: no consiguieron que el negocio funcionara.\n"
         "Fuente: comunicado de Vault, vía MusicRadar y Stereogum.", seed=33)


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    kit.story(frame("IMG_4586.mp4", 6, TMP + "/st1.jpg"), o + "/st1_1245.jpg",
              "Domingo de *bossa* en El Sótano",
              sub="Bossa Tardeo · Grau, toda la tarde · hoy, Madrid", sticker="PLAN DE DOMINGO",
              cred="Fuente: Resident Advisor · Imagen de archivo de su_btxt")
    kit.story(frame("IMG_1700.mp4", 6, TMP + "/st2.jpg"), o + "/st2_1305.jpg",
              "Un sello nuevo de Madrid con nombre de *carretera*",
              sub="M40 Records · sábado 19 en Cadavra", sticker="NUEVO POST",
              cred="Imagen de archivo de su_btxt")
    kit.story(frame("IMG_4009.mp4", 6, TMP + "/st3.jpg"), o + "/st3_1935.jpg",
              "Doce discos, un premio y nuestra *apuesta*",
              sub="Premio Ruido 2026 · los finalistas", sticker="NUEVO POST",
              cred="Imagen de archivo de su_btxt")
    meme_story(frame("IMG_6731.mp4", 6, TMP + "/st4.jpg"), o + "/st4_2200_meme.jpg",
               "cierra otra plataforma de música. tu usb de 2017 con la carpeta «martes» sigue vivo, sin cuota y sin anuncios.",
               None)


def contact():
    import glob
    rows = [("13:00 · M40", sorted(glob.glob(OUT + "/m40/s*.jpg"))),
            ("19:30 · Premio Ruido", sorted(glob.glob(OUT + "/ruido/s*.jpg"))),
            ("21:30 · Vault", sorted(glob.glob(OUT + "/vault/s*.jpg"))),
            ("Stories", sorted(glob.glob(OUT + "/stories/*.jpg")))]
    tw, th = 360, 450
    sheet = Image.new("RGB", (60 + 4 * (tw + 20), 40 + 4 * (th + 80)), (245, 242, 235)); d = ImageDraw.Draw(sheet)
    y = 30
    for name, fs in rows:
        d.text((30, y), name, font=F("ui", 30), fill=BLACK); y += 44
        x = 30
        for f in fs:
            im = Image.open(f); im.thumbnail((tw, th)); sheet.paste(im, (x, y)); x += tw + 20
        y += th + 36
    sheet.save(OUT + "/hoja_contacto_2026-12-13.jpg", quality=88)


if __name__ == "__main__":
    for f in sys.argv[1:] or ["m40", "ruido", "vault", "stories", "contact"]:
        globals()[f]()
