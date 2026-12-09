"""su_btxt · miércoles 9/12/2026 · Kobosil en IFEMA (T1 + nota), KGB de Gràcia (T4 + nota), stories + meme opcional."""
import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit, v4
from kit import F, wordmark, grain, WHITE, BLACK

spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note = b1.note
spec4 = importlib.util.spec_from_file_location("b4", "/home/claude/media/posts/2026-12-04/build.py")
b4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(b4)
meme_story = b4.meme_story

OUT = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1209"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
ARCH = "Imagen de archivo de su_btxt"


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{video}" -frames:v 1 -q:v 2 "{out}"')
    return out


def kobosil():
    o = OUT + "/kobosil"; os.makedirs(o, exist_ok=True)
    c = frame("IMG_6731.mp4", 20, TMP + "/k0.jpg")
    kit.t1(c, o + "/s1.jpg", "Kobosil va a pinchar solo toda la noche en un pabellón de *IFEMA*",
           kicker="44 · all night long · sábado 29 de mayo de 2027", tagtxt="MADRID", cred=ARCH, size=88,
           focus=(0.5, 0.55))
    note(o + "/s2.jpg",
         "44 era el código postal de su barrio.",
         "Max Kobosil nació en 1991 en Neukölln, Berlín. Entró por primera vez en Berghain con 18 años y acabó "
         "siendo residente del club entre 2014 y 2019.\n"
         "En 2021 bautizó su marca con el número 44, el antiguo código postal de Neukölln. Hoy 44 es también su "
         "noche propia: sin teloneros ni b2b, él solo de principio a fin.", seed=4)
    c3 = frame("IMG_6732.mp4", 25, TMP + "/k3.jpg")
    v4.layout_a(c3, o + "/s3.jpg", "DE NEUKÖLLN\nAL PABELLÓN 7",
                ["44 ya ha pasado por Nueva York, Múnich, Hamburgo, Gante, Róterdam, Ciudad de México, Santiago "
                 "de Chile, Bogotá y São Paulo.",
                 "Madrid es su estreno aquí y, por ahora, la única fecha en España de este formato. Será en el "
                 "Pabellón 7 de IFEMA, la noche del sábado 29 de mayo de 2027."],
                credit=ARCH, tsize=92, seed=15)
    note(o + "/s5.jpg",
         "Faltan cinco meses y medio y ya no quedan entradas de 20, 40 ni de 50 euros.",
         "En Xceed, la ticketera oficial, los tres primeros tramos están agotados y se vende el último, a 60 €. "
         "Según la organización, solo el primero superó las 6.000 entradas. Es para mayores de 18 y lo presenta "
         "FRONT OF HOUSE.\n"
         "Un all night long suele ser cosa de club, con la luz baja y paciencia. Este va a necesitar un pabellón "
         "entero.", seed=5)
    os.replace(o + "/s5.jpg", o + "/s4.jpg")


def kgb():
    o = OUT + "/kgb"; os.makedirs(o, exist_ok=True)
    c = frame("9a0cdd66-6050fcf1-467c-4655-b4ae-2635152ee2d7.mp4", 8, TMP + "/g0.jpg")
    v4.layout_a(c, o + "/s1.jpg", "UNA SALA,\nCINCO\nNOMBRES",
                ["En Gràcia, el mismo local ha sido KGB, Canela, Draco y Selma. "
                 "Hoy se llama Mambo Jambo.",
                 "El 1 de enero se vuelve a quedar sin nadie al frente."],
                credit=ARCH, tsize=96, seed=12, focus=(0.5, 0.45))
    c2 = frame("e87969ee-2ec29c00-7c9b-472c-a661-1740f886198c.mp4", 30, TMP + "/g1.jpg")
    v4.layout_a(c2, o + "/s2.jpg", "QUERÍA UNA\nSALA DE JAZZ",
                ["Adrià Bonell, presidente de Fecalon, la patronal catalana del ocio nocturno, se va tras tres meses.",
                 "Según El Periódico, la propietaria del local, Núñez i Navarro, no se lo vende y los vecinos rechazan "
                 "su proyecto: jazz y tardeos. Dice haber invertido 80.000 €."],
                credit=ARCH, tsize=90, seed=13)
    note(o + "/s3.jpg",
         "Una sala de jazz por la tarde, en Gràcia. Sonaba bien.",
         "Mientras tanto, el sector mueve ficha. El 5 de diciembre, Fecalon presentó 14 alegaciones al nuevo "
         "catálogo catalán de actividades recreativas: pide ampliar horarios, permitir sesiones de día y crear "
         "licencias para coctelerías y espacios multifuncionales.\n"
         "Justo el formato que quería Bonell para el antiguo KGB.\n"
         "Fuentes: El Periódico (3/12) y Crónica Global (5/12).", seed=14)


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    f1 = frame("154613d9-bf4f65c0-28e6-494e-ab4b-27d2d953e8db.mp4", 15, TMP + "/st1.jpg")
    kit.story(f1, o + "/st1_1030.jpg", title="El 29 de mayo, o *Detroit* o IFEMA",
              sub="Movement y Kobosil, el mismo finde. A las 13:00, más.", sticker="2027", cred="Imagen de archivo")
    kit.story(TMP + "/k0.jpg", o + "/st2_1305.jpg", title="Kobosil, toda la noche, en un pabellón de *feria*",
              sub="Post nuevo.", sticker="NUEVO POST", cred="Imagen de archivo")
    f3 = frame("84963a6c-bf8fc158-945d-44cd-9d8b-9f0358f9a73b.mp4", 20, TMP + "/st3.jpg")
    kit.story(f3, o + "/st3_1935.jpg", title="Detroit contra la *máquina*",
              sub="Carl Craig y la demanda a Suno. Reel nuevo.", sticker="NUEVO REEL", cred="Imagen de archivo")
    kit.story(TMP + "/g0.jpg", o + "/st4_2200.jpg", title="Una sala de Gràcia, cinco *nombres*",
              sub="El antiguo KGB, otra vez sin futuro. Post nuevo.", sticker="NUEVO POST", cred="Imagen de archivo",
              focus=(0.5, 0.45))
    f5 = frame("b4169ccc-c1a014c2-27a4-4a31-93d2-26fee5e4d687.mp4", 30, TMP + "/st5.jpg")
    from PIL import ImageFilter
    Image.open(f5).filter(ImageFilter.GaussianBlur(6)).save(TMP + "/st5b.jpg", quality=95)
    meme_story(TMP + "/st5b.jpg", o + "/st5_2300_meme.jpg",
               "ya existe un programa que iguala el volumen de todos tus temas.\n\n"
               "ahora falta uno que iguale el volumen del que te cuenta su semana en mitad de la pista.", 0)


if __name__ == "__main__":
    for w in (sys.argv[1:] or ["kobosil", "kgb", "stories"]): globals()[w]()
    print("ok")
