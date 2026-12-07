"""su_btxt · lunes 7/12/2026 · Selected Records 18 años (T1 + T4 + nota), LAPS (T1 + T4 + nota), stories."""
import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit, v4

spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note = b1.note

OUT = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1207"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
ARCH = "Imagen de archivo de su_btxt"
TENT = "40cb5823-4d6f75bc-d7b1-4ea7-b282-b286d02ebd91.mp4"
TENT2 = "4950956c-4598e980-8128-418c-8148-29f028974a1a.mp4"


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{video}" -frames:v 1 -q:v 2 "{out}"')
    return out


def selected():
    o = OUT + "/selected"; os.makedirs(o, exist_ok=True)
    c = frame(TENT, 8, TMP + "/s0.jpg")
    kit.t1(c, o + "/s1.jpg", "Selected Records cumple 18 años y lo celebra con 15 horas de *vinilo*",
           kicker="Sello de Madrid · sábado 12/12 · Lasociaciøn", tagtxt="MADRID", cred=ARCH, size=84, focus=(0.45, 0.6))
    c2 = frame("IMG_3952.mp4", 5, TMP + "/s2.jpg")
    v4.layout_b(c2, o + "/s2.jpg", "AQUÍ SOLO\nSUENAN\nDISCOS",
                ["Selected Records es un sello independiente de Madrid, activo desde 2008. Dieciocho años sacando "
                 "música y montando noches propias.",
                 "Para la mayoría de edad ha elegido una regla sencilla: nada de USB. Toda la noche, y buena parte "
                 "del domingo, con discos."],
                credit=ARCH, tsize=74, seed=8)
    note(o + "/s3.jpg",
         "Se abre a las 23:59 del sábado y se cierra el domingo a las 15:00. Xpansul tiene el turno del desayuno, "
         "de 8:00 a 11:00.",
         "Pinchan Trasto, SED, G4G0, Pyramidal Decode, Xpansul y SERNA, y cierran Gabriel D'or & Bordoy. "
         "Entrada única de 22 € con consumición, según la ficha de RA.\n"
         "Dieciocho años y todavía pinchando con las dos manos.", seed=9)


def laps():
    o = OUT + "/laps"; os.makedirs(o, exist_ok=True)
    c = frame("IMG_4005.mp4", 10, TMP + "/l0.jpg")
    kit.t1(c, o + "/s1.jpg", "En Francia ya podrás sacar un *sinte* de la biblioteca, como un libro",
           kicker="LAPS · Saint-Denis · abre el 4 de enero", tagtxt="FRANCIA", cred=ARCH, size=84, focus=(0.5, 0.75))
    note(o + "/s2.jpg",
         "Lo caro de empezar a producir nunca fue el talento. Era la máquina.",
         "LAPS será la primera biblioteca de instrumentos electrónicos de Francia. Abre el 4 de enero de 2027 en "
         "Saint-Denis, a las afueras de París, y la monta el equipo del festival Phonetics. "
         "La idea es la de una biblioteca de toda la vida: pides el equipo prestado y, cuando acabas, lo devuelves.",
         seed=10)
    c3 = frame("5f0a52df-19b6c6fa-1553-4cb5-9491-817db681aecd.mp4", 20, TMP + "/l3.jpg")
    v4.layout_a(c3, o + "/s3.jpg", "500 M² PARA\nAPRENDER",
                ["Además del préstamo, habrá talleres de técnica de sonido y producción, estudios de grabación y de radio, residencias y sala de conciertos. "
                 "Y un café audiófilo con tienda de instrumentos y discos.",
                 "La primera residencia, de audio espacial con Ambrio, arranca a mediados de marzo.",
                 "Fuente: DJ Mag (2/12)."],
                credit=ARCH, tsize=84, seed=11)


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    f1 = frame("IMG_1700.mp4", 6, TMP + "/st1.jpg")
    kit.story(f1, o + "/st1_1030.jpg", title="La última del puente, y *gratis*",
              sub="Mad Rave en Sala El Sol, esta noche.", sticker="ESTA NOCHE", cred="Imagen de archivo")
    im = Image.open(o + "/st1_1030.jpg"); d = ImageDraw.Draw(im)
    d.text((66, 1920 - 250), "Nigabba, all night long. Invitación hasta la 1:30.", font=kit.F("ui", 34), fill=(240, 236, 226))
    im.save(o + "/st1_1030.jpg", quality=92)
    kit.story(TMP + "/s0.jpg", o + "/st2_1305.jpg", title="18 años de Selected, 15 horas de *vinilo*",
              sub="Post nuevo.", sticker="NUEVO POST", cred="Imagen de archivo", focus=(0.45, 0.6))
    f3 = frame("IMG_4586.mp4", 4, TMP + "/st3.jpg")
    kit.story(f3, o + "/st3_1935.jpg", title="Esta semana, la pista viene con *normas*",
              sub="Reel nuevo.", sticker="NUEVO REEL", cred="Imagen de archivo")
    kit.story(TMP + "/l0.jpg", o + "/st4_2200.jpg", title="Sintes prestados, como *libros*",
              sub="LAPS, en Saint-Denis. Post nuevo.", sticker="NUEVO POST", cred="Imagen de archivo", focus=(0.5, 0.75))


if __name__ == "__main__":
    for w in (sys.argv[1:] or ["selected", "laps", "stories"]): globals()[w]()
    print("ok")
