"""su_btxt · lunes 14/12/2026 · Leipzig (nota), Premio Ruido (reutiliza render del 13/12), stories, hoja de contacto."""
import sys, os, shutil, glob, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit
from kit import F, BLACK

spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note = b1.note
spec4 = importlib.util.spec_from_file_location("b4", "/home/claude/media/posts/2026-12-04/build.py")
b4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(b4)
meme_story = b4.meme_story

OUT = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1214"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{video}" -frames:v 1 -q:v 2 "{out}"')
    return out


def leipzig():
    o = OUT + "/leipzig"; os.makedirs(o, exist_ok=True)
    note(o + "/s1.jpg",
         "En Leipzig van a gastar 733.000 € de dinero público en limpiar un suelo. Para que se pueda bailar encima.",
         "Tanklager West fue un depósito de combustible de 1923 a 1990. Hoy ya tiene un club dentro, ost:end, "
         "y quiere ser un espacio de 10.000 m² para clubs, arte y empresas creativas.\n"
         "La Unión Europea y el estado de Sajonia pagan el 77 % de lo que cuesta sanear la tierra.\n"
         "Fuente: Resident Advisor (10/12).", seed=41)


def ruido():
    o = OUT + "/ruido"; os.makedirs(o, exist_ok=True)
    for f in glob.glob("/home/claude/media/posts/2026-12-13/ruido/s*.jpg"):
        shutil.copy(f, o)


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    meme_story(frame("IMG_1699.mp4", 25, TMP + "/st1.jpg"), o + "/st1_1245_meme.jpg",
               "jueves: electro de detroit hasta que cierren.\nviernes: reunión a las 9:00 con la cámara apagada y la dignidad también.",
               None)
    kit.story(frame("IMG_1698.mp4", 40, TMP + "/st2.jpg"), o + "/st2_1305.jpg",
              "Este jueves, *Detroit* suena en Madrid",
              sub="DJ Stingray 313 · ANFANG en Cadavra · jueves 17", sticker="NUEVO REEL",
              cred="Imagen de archivo de su_btxt")
    kit.story(frame("IMG_4008.mp4", 20, TMP + "/st3.jpg"), o + "/st3_1935.jpg",
              "Dinero público para que haya *clubs*",
              sub="Leipzig limpia un viejo depósito de combustible", sticker="NUEVO POST",
              cred="Imagen de archivo de su_btxt")
    kit.story(frame("IMG_6729.mp4", 20, TMP + "/st4.jpg"), o + "/st4_2200.jpg",
              "Doce discos, un premio y nuestra *apuesta*",
              sub="Premio Ruido · los finalistas", sticker="NUEVO POST",
              cred="Imagen de archivo de su_btxt")


def contact():
    rows = [("13:00 · Reel Stingray 313 (fotogramas)", ["/tmp/claude-0/d1214/f%d.jpg" % i for i in range(5)]),
            ("19:30 · Leipzig", sorted(glob.glob(OUT + "/leipzig/s*.jpg"))),
            ("21:30 · Premio Ruido", sorted(glob.glob(OUT + "/ruido/s*.jpg"))),
            ("Stories 12:45 · 13:05 · 19:35 · 22:00", sorted(glob.glob(OUT + "/stories/*.jpg")))]
    tw, th = 300, 533
    sheet = Image.new("RGB", (40 + 5 * (tw + 16), 30 + 4 * (th + 70)), (245, 242, 235)); d = ImageDraw.Draw(sheet)
    y = 24
    for name, fs in rows:
        d.text((24, y), name, font=F("ui", 28), fill=BLACK); y += 42
        x = 24
        for f in fs:
            im = Image.open(f); im.thumbnail((tw, th)); sheet.paste(im, (x, y)); x += tw + 16
        y += th + 24
    sheet.save(OUT + "/hoja_contacto_2026-12-14.jpg", quality=86)


if __name__ == "__main__":
    for i, t in enumerate([1.5, 4.6, 7.6, 10.6, 14.5]):
        os.system(f'ffmpeg -v error -y -ss {t} -i "{OUT}/reel/su_btxt_stingray_anfang.mp4" -frames:v 1 {TMP}/f{i}.jpg')
    for f in sys.argv[1:] or ["leipzig", "ruido", "stories", "contact"]:
        globals()[f]()
