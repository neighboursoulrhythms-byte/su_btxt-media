"""su_btxt · sábado 12/12/2026 · Pacho sin móviles (portada negra + nota + foto), Barcelona esta noche (T4), stories."""
import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit, v4
from kit import F, wordmark, WHITE, BLACK, LIME, grain

spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note, black, noir = b1.note, b1.black, b1.noir
spec4 = importlib.util.spec_from_file_location("b4", "/home/claude/media/posts/2026-12-04/build.py")
b4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(b4)
meme_story = b4.meme_story

OUT = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1212"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
W, H = 1080, 1350
ARCH = "Imagen de archivo de su_btxt · no es de esta fiesta"


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{video}" -frames:v 1 -q:v 2 "{out}"')
    return out


def photo_text(src, out, text, sub="", cred="", focus=(0.5, 0.5), size=88):
    """foto oscurecida a sangre con texto blanco grande abajo"""
    im = kit.shade(grain(kit.warm(kit.fit(src, (W, H), focus))), bk=0.9)
    d = ImageDraw.Draw(im); wordmark(d)
    top = kit.headline(im, 56, H - 190 if sub else H - 130, text, size)
    d = ImageDraw.Draw(im)
    if sub: d.text((58, H - 170), sub, font=F("ui", 30), fill=(236, 232, 222))
    if cred: kit.credit(d, cred)
    im.save(out, quality=93)


def pacho():
    o = OUT + "/pacho"; os.makedirs(o, exist_ok=True)
    black(o + "/s1.jpg",
          "Philippa Pacho pincha esta noche en Madrid y no vas a ver ni una *story*",
          kicker="Laster Club · The Bassement · hoy, de 23:00 a 6:00", tagtxt="CLUB", size=92,
          foot="Desliza: quién es y por qué no habrá vídeos.")
    note(o + "/s2.jpg",
         "Empezó en las raves ilegales de Estocolmo. Hoy cierra un sábado en Madrid.",
         "Philippa Pacho es DJ sueca y, según su biografía en RA, se hizo en las fiestas ilegales de su ciudad. "
         "Esta noche la trae Laster Club a The Bassement, en la calle Galileo, junto a Stef Mendesidis en directo "
         "y Shadow Hrym.\n"
         "La regla de la casa no cambia: «no phones on our dancefloor». Nada de móviles en la pista.", seed=21)
    photo_text(frame("IMG_1698.mp4", 30, TMP + "/p3.jpg"), o + "/s3.jpg",
               "Lo que suene ahí abajo solo lo va a saber *quien baje*",
               sub="Laster Club · The Bassement · sábado 12/12", cred=ARCH, size=90)


def barcelona():
    o = OUT + "/barcelona"; os.makedirs(o, exist_ok=True)
    v4.layout_a(frame("IMG_3950.mp4", 12, TMP + "/b0.jpg"), o + "/s1.jpg", "BARCELONA,\nESTA NOCHE",
                ["Jeff Mills tiene la Monumental agotada. Si te has quedado sin entrada, la ciudad no se acaba ahí.",
                 "Tres noches muy distintas para este sábado: techno rápido, minimal sin prisas y disco hasta el cierre."],
                credit=ARCH, tsize=110, seed=7, focus=(0.5, 0.5))
    v4.layout_b(frame("OW26-MDF_Future-666_b2b_Aerea_3_I-AM-JOHANNES.mp4", 9, TMP + "/b1.jpg"), o + "/s2.jpg",
                "01. FUTURE.666\nEN INPUT",
                ["Con base en Berlín y su crew BCCO detrás, pincha con tres o cuatro CDJ a la vez. Le acompaña el maltés Human Safari, que cruza jazz y techno.",
                 "La más seguida de la ciudad tras Mills: 684 apuntados en RA. 35 €, mayores de 20."],
                credit="future.666 · Vídeo: I AM JOHANNES", tsize=84, seed=8, focus=(0.4, 0.5))
    v4.layout_a(frame("IMG_6730.mp4", 52, TMP + "/b2.jpg"), o + "/s3.jpg", "02. SONJA MOONEAR\nEN LES ENFANTS",
                ["La suiza Sonja Moonear comparte cabina con Hitch, DJ de Barcelona con sello propio, Yakazi Music. Noche larga, de minimal y techno.",
                 "12 € si entras antes de la 1:00. Mayores de 21."],
                credit=ARCH, tsize=92, seed=9, focus=(0.5, 0.5))
    v4.layout_b(frame("video_53af5846.mp4", 30, TMP + "/b3.jpg"), o + "/s4.jpg",
                "03. CRAZY P\nEN LA PALOMA",
                ["Desde 1996 en Nottingham haciendo disco, soul y house. Hoy, en DJ set. Abre nicole.AIFF, de Caracas y afincada aquí, y cierra Nahoomie, la de las fiestas Telescopio.",
                 "Desde 18,50 € con copa. Hasta las 5:30."],
                credit=ARCH, tsize=84, seed=10, focus=(0.5, 0.5))


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    nb = TMP + "/noir.jpg"; Image.new("RGB", (1080, 1920), (12, 12, 12)).save(nb, quality=95)
    kit.story(nb, o + "/st1_1030.jpg", "Un festival de techno dentro de una central *nuclear*",
              sub="Open Channels · Kalkar (Alemania) · agosto de 2027", sticker="OJO A ESTO",
              cred="Fuente: Resident Advisor, 10/12")
    kit.story(frame("IMG_6728.mp4", 20, TMP + "/st2.jpg"), o + "/st2_1305.jpg",
              "Philippa Pacho, esta noche en Madrid. Sin *móviles*",
              sub="Post nuevo", sticker="NUEVO POST", cred="Imagen de archivo de su_btxt")
    kit.story(frame("groovik_dances.mp4", 8, TMP + "/st3.jpg"), o + "/st3_1935.jpg",
              "Lo más seguido de Madrid esta semana es *gratis*",
              sub="Reel nuevo", sticker="NUEVO REEL", cred="Imagen de archivo de su_btxt")
    meme_story(frame("IMG_6725.mp4", 40, TMP + "/st4.jpg"), o + "/st4_2200_meme.jpg",
               "«eso no es hard techno de verdad», dijo alguien a 150 bpm mientras hacía cola para el ropero.", None)


if __name__ == "__main__":
    for f in sys.argv[1:] or ["pacho", "barcelona", "stories"]:
        globals()[f]()
