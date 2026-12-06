"""su_btxt · domingo 6/12/2026 · rekordbox 7.3 (T1 + notas), Smagghe b2b Ivkovic (T1 + T4 + nota), stories."""
import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit, v4

spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note = b1.note

OUT = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1206"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
ARCH = "Imagen de archivo de su_btxt"


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{video}" -frames:v 1 -q:v 2 "{out}"')
    return out


def rekordbox():
    o = OUT + "/rekordbox"; os.makedirs(o, exist_ok=True)
    c = frame("OW26-MDF_Future-666_b2b_Aerea_3_I-AM-JOHANNES.mp4", 5, TMP + "/r0.jpg")
    Image.open(c).rotate(180).save(c, quality=95)  # plano cenital: CDJ arriba, texto sobre el DJ
    kit.t1(c, o + "/s1.jpg", "Se acabó meter el USB en el CDJ y que tu playlist *no aparezca*",
           kicker="rekordbox 7.3 · actualización gratuita", tagtxt="CABINA", cred="Vídeo: I AM JOHANNES", size=86, focus=(0.38, 0.5))
    note(o + "/s2.jpg",
         "Preparas las listas en casa, llegas al club, metes el USB y la cabina no las encuentra.",
         "Le ha pasado a medio gremio. rekordbox guardaba lo que exportabas al USB en dos formatos de biblioteca, "
         "Device Library y OneLibrary, y cada equipo lee uno de los dos. Así que el mismo USB podía enseñar "
         "listas distintas según el reproductor.", seed=3)
    c3 = frame("IMG_4005.mp4", 41, TMP + "/r3.jpg")
    v4.layout_a(c3, o + "/s3.jpg", "LA 7.3 LOS\nSINCRONIZA",
                ["Desde la versión 7.3.0, que es gratis, rekordbox mantiene los dos formatos iguales en el USB.",
                 "Las mismas pistas y las mismas playlists en todo el equipo compatible, CDJ-3000X y CDJ-3000 incluidos."],
                credit=ARCH, tsize=84, seed=4)
    note(o + "/s4.jpg",
         "Antes del próximo bolo, actualiza y prueba el USB en casa. Mejor el susto en el salón que en la cabina.",
         "Fuentes: aviso oficial de AlphaTheta sobre rekordbox 7.3.0 y Resident Advisor (3/12).", seed=5)


def smagghe():
    o = OUT + "/smagghe"; os.makedirs(o, exist_ok=True)
    c = frame("IMG_1698.mp4", 21.5, TMP + "/m0.jpg")
    kit.t1(c, o + "/s1.jpg",
           "Mañana en Barcelona: siete horas de Smagghe e Ivkovic sobre un sound system *hecho aquí*",
           kicker="The Sound Society · lunes 7/12 · Village Underground", tagtxt="BARCELONA", cred=ARCH, size=80)
    c2 = frame("84963a6c-bf8fc158-945d-44cd-9d8b-9f0358f9a73b.mp4", 14, TMP + "/m2.jpg")
    v4.layout_b(c2, o + "/s2.jpg", "UN EQUIPO DE\nSONIDO DE\nPOBLENOU",
                ["Aniol y Arnau, dos amigos de la universidad, lo construyeron a mano en Poblenou mirando al "
                 "Paradise Garage de Nueva York, el club de Larry Levan.",
                 "Sonó por primera vez en noviembre de 2024. Hoy tiene seis vías y más de 14.000 vatios."],
                credit=ARCH, tsize=74, seed=6)
    note(o + "/s3.jpg",
         "Smagghe viene de Rough Trade París y de Black Strobe. Ivkovic, del Salon des Amateurs de Düsseldorf. "
         "Juntos, siete horas sin red.",
         "Lunes 7/12, de 23:00 a 6:00, en Village Underground Barcelona (L'Hospitalet). 18 € según la ficha de RA, +21.\n"
         "Aquí se busca calidez, no volumen.", seed=7)


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    f1 = frame("IMG_1699.mp4", 14, TMP + "/st1.jpg")
    kit.story(f1, o + "/st1_1030.jpg", title="Domingo y Madrid no se va a *casa*",
              sub="DJ Rolando, 4 horas en Sala Independance.", sticker="ESTA NOCHE", cred="Imagen de archivo")
    im = Image.open(o + "/st1_1030.jpg"); d = ImageDraw.Draw(im)
    d.text((66, 1920 - 250), "Laster Club, 12 horas en The Bassement.", font=kit.F("ui", 34), fill=(240, 236, 226))
    im.save(o + "/st1_1030.jpg", quality=92)
    kit.story(TMP + "/r0.jpg", o + "/st2_1305.jpg", title="Tu playlist, por fin en el *CDJ*",
              sub="rekordbox 7.3. Post nuevo.", sticker="NUEVO POST", cred="Vídeo: I AM JOHANNES", focus=(0.38, 0.5))
    f3 = frame("OW26-MDF_Future-666_b2b_Aerea_4_I-AM-JOHANNES.mp4", 6, TMP + "/st3.jpg")
    kit.story(f3, o + "/st3_1935.jpg", title="AEREA agota The Bassement. Y ni una *story*",
              sub="Reel nuevo.", sticker="NUEVO REEL", cred="AEREA · Vídeo: I AM JOHANNES")
    kit.story(TMP + "/m2.jpg", o + "/st4_2200.jpg", title="Siete horas y un sound system *hecho aquí*",
              sub="Smagghe b2b Ivkovic, mañana. Post nuevo.", sticker="NUEVO POST", cred="Imagen de archivo")


if __name__ == "__main__":
    for w in (sys.argv[1:] or ["rekordbox", "smagghe", "stories"]): globals()[w]()
    print("ok")
