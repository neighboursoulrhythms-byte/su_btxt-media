"""su_btxt · viernes 11/12/2026 · No Fun Fest (portada tipográfica + cartel completo + nota), Dekmantel (T4), stories."""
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
TMP = "/tmp/claude-0/d1211"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
W, H = 1080, 1350


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{video}" -frames:v 1 -q:v 2 "{out}"')
    return out


NOFUN = ["EYE", "The New Blockaders", "Hijokaidan", "Iggor Cavalera",
         "François J. Bonnet & Stephen O'Malley", "Aaron Dilloway",
         "Carlos Giffoni, Leila Bordreuil & Chris Corsano", "Charmaine Lee & Junko", "Lasse Marhaug",
         "Marina Delicado", "Mike Cooper & Futoshi Okano", "Nina Garcia & Jojo Hiroshige", "Randall Dunn",
         "Toshiji Mikawa", "Vomir"]


def cartel(out):
    """cartel tipográfico completo sobre negro: nombres en Bricolage, separados por puntos lima"""
    im = noir(7); d = ImageDraw.Draw(im)
    wordmark(d)
    kit.tag(d, "CARTEL COMPLETO")
    d.text((58, 150), "NO FUN FEST · VALENCIA · 25-27 FEB 2027", font=F("ui", 28), fill=LIME)
    size = 58
    while True:
        f = F("head", size); x, y = 58, 235; lh = int(size * 1.62); ok = True
        pos = []
        for i, n in enumerate(NOFUN):
            wn = d.textlength(n, font=f); sep = d.textlength("  ·  ", font=f)
            if x > 58 and x + wn > W - 58:
                x = 58; y += lh
            pos.append((x, y, n)); x += wn + sep
        if y + lh < H - 190 and max(d.textlength(n, font=f) for n in NOFUN) < W - 116: break
        size -= 2
    for i, (x, y, n) in enumerate(pos):
        d.text((x, y), n, font=f, fill=(250, 250, 247))
        if i < len(pos) - 1:
            wn = d.textlength(n, font=f)
            nx, ny, _ = pos[i + 1]
            if ny == y:
                cx = x + wn + (nx - x - wn) / 2
                d.ellipse((cx - 7, y + size * 0.48, cx + 7, y + size * 0.48 + 14), fill=LIME)
    d.text((58, H - 150), "Jueves: Rock City (Almàssera). Viernes y sábado: 16 Toneladas (Valencia).",
           font=F("uim", 25), fill=(215, 211, 200))
    d.text((58, H - 110), "15 nombres. Reparto por días y horarios: aún sin anunciar. Fuente: nofunvalencia.com, 11/12.",
           font=F("uim", 22), fill=(160, 156, 146))
    im.save(out, quality=93)


def nofun():
    o = OUT + "/nofun"; os.makedirs(o, exist_ok=True)
    black(o + "/s1.jpg",
          "El festival de noise de Nueva York que llevaba 18 años apagado vuelve. Y lo hace en *Valencia*",
          kicker="No Fun Fest · 25, 26 y 27 de febrero de 2027", tagtxt="VALENCIA", size=84,
          foot="Desliza: el cartel completo, con los 15 nombres.")
    cartel(o + "/s2.jpg")
    note(o + "/s3.jpg",
         "Sin patrocinador. Sin marca. Con tapones, por favor.",
         "No Fun Fest nació en Nueva York de la mano de Carlos Giffoni y fue una referencia del noise "
         "y la música experimental. Ahora vuelve con el colectivo Dialektik, que lo define como "
         "una iniciativa independiente, sin ánimo de lucro y sin financiación privada.\n"
         "En el cartel, de los veteranos japoneses Hijokaidan a Iggor Cavalera, que fue batería de Sepultura. "
         "En RA, el abono de tres días figura entre 120 y 140 €.", seed=12)


def dekmantel():
    o = OUT + "/dekmantel"; os.makedirs(o, exist_ok=True)
    cr = "Imagen de archivo de su_btxt · no es de Dekmantel"
    v4.layout_a(frame("IMG_6731.mp4", 40, TMP + "/d1.jpg"), o + "/s1.jpg", "DEKMANTEL ABRE\nSU ARCHIVO",
                ["El festival de Ámsterdam estrena app con más de 50 sets de su edición de 2026 y grabaciones "
                 "que llegan hasta la primera, la de 2013.",
                 "Hay mucho donde perderse. Estos son los que pondríamos primero."],
                credit=cr, tsize=104, seed=4, focus=(0.5, 0.5))
    v4.layout_b(frame("e87969ee-2ec29c00-7c9b-472c-a661-1740f886198c.mp4", 50, TMP + "/d2.jpg"), o + "/s2.jpg",
                "01. CABINA COMPARTIDA",
                ["Carl Craig y Actress. Detroit y Londres, a cuatro manos.",
                 "Luke Slater y Steve Bicknell, juntos como LSD.",
                 "PLO Man y Skee Mask.",
                 "Helena Hauff y L.F.T."],
                credit=cr, tsize=76, seed=5, focus=(0.5, 0.5))
    v4.layout_a(frame("IMG_6732.mp4", 20, TMP + "/d3.jpg"), o + "/s3.jpg", "02. PARA EL\nDOMINGO",
                ["Kode9 con un set especial de Hyperdub. The Black Dog y aya, en directo. Fumiya Tanaka, a su aire.",
                 "Y apunta: la edición de 2027 va del 28 de julio al 1 de agosto, en el Amsterdamse Bos."],
                credit=cr, tsize=104, seed=6, focus=(0.5, 0.5))


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    nb = TMP + "/noir.jpg"; Image.new("RGB", (1080, 1920), (12, 12, 12)).save(nb, quality=95)
    kit.story(nb, o + "/st1_1030.jpg", "Marina Herlop, plata en *Rockdelux*",
              sub="Segundo mejor directo nacional de 2026. Ya ganó en 2023.", sticker="LISTAS DEL AÑO", cred="")
    kit.story(frame("IMG_1699.mp4", 6, TMP + "/st2.jpg"), o + "/st2_1305.jpg", "Hawtin pide ir más *despacio*",
              sub="Mañana, en Spook, hasta las 7:30", sticker="NUEVO REEL", cred="Imagen de archivo de su_btxt")
    kit.story(nb, o + "/st3_1935.jpg", "Vuelve el No Fun Fest. Y vuelve en *Valencia*",
              sub="El cartel completo, en el feed", sticker="NUEVO POST", cred="")
    kit.story(frame("IMG_6731.mp4", 40, TMP + "/st4.jpg"), o + "/st4_2200.jpg", "50 sets de Dekmantel y por dónde *empezar*",
              sub="Nuestra selección, en el feed", sticker="NUEVO POST", cred="Imagen de archivo de su_btxt")
    meme_story(frame("IMG_6730.mp4", 30, TMP + "/st5.jpg"), o + "/st5_2300_meme.jpg",
               "siete escenarios, horarios por minutos y un plano en la app. venía a perderme en la pista y me he perdido en el recinto.", None)


if __name__ == "__main__":
    for f in sys.argv[1:] or ["nofun", "dekmantel", "stories"]:
        globals()[f]()
