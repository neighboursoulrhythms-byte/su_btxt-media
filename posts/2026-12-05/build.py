"""su_btxt · sábado 5/12/2026 · Burial (tipográfico + nota), Nochevieja según RA (T4 radar), stories."""
import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit, v4
from kit import W, H, LIME, BLACK, WHITE, F, wordmark, headline, grain

spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note, black, vinyl, para, NOIR = b1.note, b1.black, b1.vinyl, b1.para, b1.NOIR

OUT = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1205"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
ARCH = "Imagen de archivo de su_btxt, no es del evento"


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{video}" -frames:v 1 -q:v 2 "{out}"')
    return out


# ---------------- BURIAL ----------------
def burial():
    o = OUT + "/burial"; os.makedirs(o, exist_ok=True)
    im = Image.new("RGB", (W, H), NOIR)
    vinyl(im, W // 2, 420, 320, "BURIAL\nHYPERDUB", 3)
    v4.sparkle(im, 5, 3, (60, 120, W - 60, 260))
    im = grain(im, 5, 4); d = ImageDraw.Draw(im)
    wordmark(d)
    kit.tag(d, "DISCO NUEVO")
    top = headline(im, 56, H - 120, "Burial ha soltado casi media hora de música nueva. Ideal para volver a *casa andando*", 76)
    d = ImageDraw.Draw(im)
    d.text((58, top - 50), "«Shy Occult / Laters» · Hyperdub", font=F("ui", 28), fill=(225, 222, 212))
    im.save(o + "/s1.jpg", quality=93)
    note(o + "/s2.jpg",
         "Dos temas y casi treinta minutos. De los que piden capucha y búho nocturno.",
         "«Shy Occult / Laters» salió el viernes en digital en Hyperdub, el sello de Kode9, y el vinilo ya está en preventa. "
         "Es lo primero que publica este año, después de «Comafields / Imaginary Festival» en 2025.\n"
         "Y viene libro: el periodista David Stubbs prepara «Burial – Leaving the 20th Century».\n"
         "Fuente: Resident Advisor.", seed=6)


# ---------------- NOCHEVIEJA SEGÚN RA (T4) ----------------
def nye():
    o = OUT + "/nye"; os.makedirs(o, exist_ok=True)
    c = frame("IMG_6729.mp4", 30, TMP + "/n0.jpg")
    kit.t1(c, o + "/s1.jpg", "Nochevieja según RA: Barcelona se va al *bosque* y Madrid espera al día 1",
           kicker="Lo más apuntado del 31 al 1 en Resident Advisor", tagtxt="NOCHEVIEJA", cred=ARCH, size=84)
    items = [
        ("586d42b3-672f1bf4-591c-4c48-b215-64049abf04a2.mp4", 6, "a", "01. RICHIE HAWTIN\nEN BOSC TANCAT",
         ["Output NYD en Barcelona, el día 1. Con él, Red Axes, Ivan Smagghe y Shonky.",
          "Es el plan más apuntado del fin de año entre Madrid y Barcelona: 2.313 personas en RA."]),
        ("4ccbc5f3-ccdf5887-4e12-45a1-87ce-fd23182b33b4.mp4", 10, "b", "02. EAST END DUBS\nEN ESFERIC",
         ["Set largo para despedir el año, la noche del 31, en Esferic.", "Segundo en Barcelona, con 1.359 apuntados."]),
        ("54c0b005-ac0ecb37-46e1-4342-b756-4cf992fbd68f.mp4", 10, "a", "03. ONUR ÖZER EN UNA\nVILLA SECRETA",
         ["Loud-Contact, con Francesco Del Garda. La dirección se da más adelante.", "696 apuntados en RA."]),
        ("IMG_4010.mp4", 40, "b", "04. PLAYGIRL NYD\nEN CLUB MAGNO",
         ["En Madrid gana el día 1, no la noche del 31.", "PLAYGIRL encabeza la lista con 561 apuntados."]),
        ("IMG_4008.mp4", 10, "a", "05. OSCAR MULERO\nEN THE BASSEMENT",
         ["Doce horas de Año Nuevo, de 18:00 a 06:00, con Dasha Rush, Adriana Lopez, Luigi Tozzi, Steffi y Roll Dann.",
          "Agotado a casi un mes vista. Y sin móviles en la pista."]),
        ("IMG_4009.mp4", 12, "b", "06. Y PARA LA NOCHE\nDEL 31 EN MADRID",
         ["Svreca y Stanislav Tolkachev con Plus One x Studio76, en un sitio por anunciar.",
          "DMX Krew en Sigh Club, en Cadavra."]),
    ]
    for i, (v, t, lay, title, paras) in enumerate(items):
        src = frame(v, t, TMP + f"/n{i+1}.jpg")
        fn = v4.layout_a if lay == "a" else v4.layout_b
        fn(src, o + f"/s{i+2}.jpg", title, paras, credit="Imagen de archivo de su_btxt", tsize=70, seed=10 + i)
    note(o + "/s8.jpg",
         "Barcelona apuesta por el día largo. Madrid, por llegar al 1 de enero con las uvas digeridas.",
         "Datos: personas apuntadas en Resident Advisor el 5/12 por la mañana. Cambian cada hora y no son entradas vendidas.\n"
         "Las ubicaciones por anunciar no las adelantamos: las darán los promotores.", seed=8)


# ---------------- STORIES ----------------
def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    f1 = frame("IMG_3950.mp4", 5, TMP + "/st1.jpg")
    kit.story(f1, o + "/st1_1030.jpg", title="Música nueva de *Burial*",
              sub="Casi media hora. A las 13:00, lo que trae.", sticker="HOY", cred="Imagen de archivo")
    im = Image.new("RGB", (1080, 1920), NOIR)
    big = Image.new("RGB", (W, H), NOIR); vinyl(big, W // 2, H // 2, 400, "BURIAL\nHYPERDUB", 9)
    im.paste(big, (0, 160)); im.save(TMP + "/vin.jpg", quality=95)
    kit.story(TMP + "/vin.jpg", o + "/st2_1305.jpg", title="Para volver a casa *andando*",
              sub="Burial, «Shy Occult / Laters». Post nuevo.", sticker="NUEVO POST")
    f3 = frame("58917aff-7b28218a-a9c9-4563-a779-2922611a03f3.mp4", 10, TMP + "/st3.jpg")
    kit.story(f3, o + "/st3_1935.jpg", title="Revender una entrada por más de lo que costó va a ser *ilegal* en Reino Unido",
              sub="¿Y en España? Reel nuevo.", sticker="NUEVO REEL", cred="Imagen de archivo")
    f4 = frame("IMG_6731.mp4", 30, TMP + "/st4.jpg")
    kit.story(f4, o + "/st4_2200.jpg", title="Nochevieja: ¿la noche del 31 o el *día* 1?",
              sub="Nochevieja según RA. Post nuevo.", sticker="NUEVO POST", cred="Imagen de archivo")
    # alternativa meme (solo con OK expreso a memes)
    spec2 = importlib.util.spec_from_file_location("b4", "/home/claude/media/posts/2026-12-04/build.py")
    b4 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(b4)
    f5 = frame("IMG_4586.mp4", 15, TMP + "/st5.jpg")
    b4.meme_story(f5, o + "/st4_2200_meme.jpg",
                  "en nochevieja te comes las uvas en 12 segundos y luego esperas 40 minutos en la cola del ropero.", 0)


if __name__ == "__main__":
    which = sys.argv[1:] or ["burial", "nye", "stories"]
    for w in which: globals()[w]()
    print("ok")
