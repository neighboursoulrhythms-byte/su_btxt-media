import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
import kit, v4
spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note = b1.note
OUT = os.path.dirname(os.path.abspath(__file__)) + "/domingo"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/d1212"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
ARCH = "Imagen de archivo de su_btxt · no es de esta fiesta"
def frame(v, t, o):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{v}" -frames:v 1 -q:v 2 "{o}"'); return o
kit.t1(frame("586d42b3-672f1bf4-591c-4c48-b215-64049abf04a2.mp4", 7, TMP + "/d0.jpg"), OUT + "/s1.jpg",
       "El domingo en Madrid empieza en el patio de un *museo*",
       kicker="Sunday Service · Reina Sofía · domingo 13/12, de 17:00 a 22:00", tagtxt="MADRID", cred=ARCH, size=86)
note(OUT + "/s2.jpg", "Gratis, con gildas y house.",
     "Gilda Club, que empezó como fiesta itinerante, estrena Sunday Service en Nubel, el comedor con barra y terraza del patio del Museo Reina Sofía, en la Ronda de Atocha.\n"
     "De cinco a diez, cócteles, gildas y house y disco. En la primera pinchan Kenia y Raisa. Entrada libre hasta completar aforo, mayores de 18.\n"
     "Ojo: ya hay más de 600 apuntados en RA, y apuntarse no es tener sitio.", seed=21)
v4.layout_b(frame("IMG_6729.mp4", 30, TMP + "/d2.jpg"), OUT + "/s3.jpg", "Y SI QUIERES\nJAZZ, A VILLANOS",
            ["A las seis toca en Sala Villanos, en Bernardino Obregón, el Moses Yoofee Trio: trío de Berlín que se mueve entre el jazz y el hip hop.",
             "Es el concierto que estaba previsto para otro día y se movió a este domingo. Las entradas compradas siguen valiendo."],
            credit=ARCH, tsize=84, seed=22)
print("ok")
