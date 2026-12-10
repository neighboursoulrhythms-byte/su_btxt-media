"""su_btxt · jueves 10/12/2026 · LA AGENDA (T4), Villalobos+Lutz en WOLF (T1 + nota), stories + meme opcional."""
import sys, os, importlib.util
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit, v4
from kit import F, wordmark, WHITE, BLACK, LIME

spec = importlib.util.spec_from_file_location("b1", "/home/claude/media/posts/2026-12-01/build.py")
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
note = b1.note
spec4 = importlib.util.spec_from_file_location("b4", "/home/claude/media/posts/2026-12-04/build.py")
b4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(b4)
meme_story = b4.meme_story

OUT = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/claude-0/d1210"; os.makedirs(TMP, exist_ok=True)
VID = "/home/claude/banco/videos/"
ARCH = "Imagen de archivo de su_btxt"
JOH = "Vídeo: I AM JOHANNES · archivo su_btxt"
W, H = 1080, 1350


def frame(video, t, out):
    os.system(f'ffmpeg -v error -y -ss {t} -i "{VID}{video}" -frames:v 1 -q:v 2 "{out}"')
    return out


def agenda_slide(src, out, city, days, items, credit, focus=(0.5, 0.5), seed=3):
    """T4 lista: fondo negro, foto en color arriba, ciudad + días grandes, caja lima con las fechas."""
    im = Image.new("RGB", (W, H), (12, 12, 12))
    ph = 430
    p = v4.grain(v4.fit(src, (W, ph), focus))
    im.paste(p, (0, 0))
    v4.sparkle(im, seed, 3, (W - 260, 30, W - 40, 110))
    d = ImageDraw.Draw(im)
    wordmark(d, 56, 40, WHITE, 32)
    y = v4.head(d, 56, ph + 26, city, 84, (250, 250, 247))
    d.text((60, y + 4), days, font=F("ui", 28), fill=LIME)
    top = y + 58
    bw = W - 2 * 48
    size = 25
    while v4.box_h(bw, items, size=size, pad=20) > H - top - 80 and size > 19:
        size -= 1
    v4.textbox(im, 48, top, bw, items, size=size, pad=20)
    d = ImageDraw.Draw(im)
    d.text((48, H - 50), credit, font=v4.F("tiny", 19), fill=(160, 160, 155))
    v4.mark(d, None)
    im.save(out, quality=93)


def agenda():
    o = OUT + "/agenda"; os.makedirs(o, exist_ok=True)
    c1 = frame("IMG_1698.mp4", 30, TMP + "/a1.jpg")
    v4.layout_a(c1, o + "/s1.jpg", "LA AGENDA\nSU_BTXT",
                ["Del jueves 10 al domingo 13 de diciembre. Veintiséis fechas en Madrid y Barcelona, "
                 "elegidas por nosotros.",
                 "Desliza: Madrid primero, luego Barcelona. Al final, las dos noches a las que iríamos."],
                credit=ARCH, tsize=110, seed=4, focus=(0.5, 0.45))

    mad1 = ["Jue 10 · The Bassement · NITRO con David Meiser, RODS b2b Same, Sandwicho y JRG. 16 €",
            "Jue 10 · Cadavra · ANFANG FAM DAY con Jakka y Nix",
            "Jue 10 · El Sótano · SANGRE con Don Amor y PROBLEMTK",
            "Jue 10 · Mondo · Gerardo Niva, X & Ivy y doccudder",
            "Jue 10 · Say No More · Marco Llorente y Carlos Jadraque",
            "Vie 11 · The Bassement · AEREA en directo, con Ana Alves, Di3GO y TWO/THREE. Agotado",
            "Vie 11 · Sala Villanos · Acid Pauli e Iván Smoka. 23 €"]
    mad2 = ["Vie 11 · Lasociaciøn · 7 años de NUDE con GNMR, oma totem, Dj Dune, Gala y Varo",
            "Vie 11 · Casabanchel · ONYRO trae a K Wata en directo, con harold. Agotado",
            "Sáb 12 · The Bassement · Laster Club con Philippa Pacho, Stef Mendesidis en directo y SHADOW HRYM. 25 €",
            "Sáb 12 · Sala Groove · TECHAWAY con Stacey Pullen, Joey Daniel, Jaime Soeiro y Omar Svenson",
            "Sáb 12 · lugar por anunciar · Red Moon VI: doce horas de vinilo, techno y hard groove",
            "Dom 13 · Nubel · Sunday Service con Kenia y Raisa. Gratis"]
    bcn1 = ["Jue 10 · Les Enfants Brillants · Ben Klock y Linkan Ray",
            "Jue 10 · 303 Audiophile Bar · SUTRA con Alice Caroline, Dominetrix y shiritaki",
            "Jue 10 · Casa Montjuïc · Gwenifer Raymond",
            "Jue 10 · Studio Stereo, junto a pl. Catalunya · showcase de Sunet Curat con Chino Latino, Faka y enem",
            "Jue 10 · lugar secreto · Hush by echo-echo con Balou y Amanita",
            "Vie 11 · INPUT · ÀNIMS con Konstantin Sibold y Juan Hansen",
            "Vie 11 · LAUT · showcase de Oraculo Records con Linear Movement, Silent EM, Shot Caller y J Keane"]
    bcn2 = ["Sáb 12 · Plaza Monumental · SOUNDIT con Jeff Mills, Surgeon y Nørbak en directo, zizi k e Imox. Agotado",
            "Sáb 12 · INPUT · SWING con future.666 y Human Safari",
            "Sáb 12 · Les Enfants Brillants · Sonja Moonear",
            "Sáb 12 · La Paloma · Crazy P (DJ set), Nahoomie y nicole.AIFF",
            "Sáb 12 · LAUT · Minimal Weekend 2026",
            "Sáb 12 · Roots Audiophile Café · 20 años de Plano B. 5 €"]
    agenda_slide(frame("OW26-MDF_Future-666_b2b_Aerea_5_I-AM-JOHANNES.mp4", 8, TMP + "/a2.jpg"), o + "/s2.jpg",
                 "MADRID", "JUEVES Y VIERNES", mad1, "AEREA b2b future.666 · " + JOH, seed=5)
    agenda_slide(frame("IMG_6725.mp4", 40, TMP + "/a3.jpg"), o + "/s3.jpg",
                 "MADRID", "VIERNES, SÁBADO Y DOMINGO", mad2, ARCH, seed=6)
    agenda_slide(frame("37f7cbf9-518ecd77-59c7-4891-8415-53813905a9a9.mp4", 10, TMP + "/a4.jpg"), o + "/s4.jpg",
                 "BARCELONA", "JUEVES Y VIERNES", bcn1, ARCH, focus=(0.5, 0.4), seed=7)
    agenda_slide(frame("IMG_3950.mp4", 12, TMP + "/a5.jpg"), o + "/s5.jpg",
                 "BARCELONA", "SÁBADO", bcn2, ARCH, focus=(0.5, 0.55), seed=8)
    note(o + "/s6.jpg",
         "Si solo sales una noche, que sea una de estas.",
         "En Madrid, Acid Pauli en Sala Villanos el viernes, para una noche con más rarezas que bombo.\n"
         "En Barcelona, Crazy P en La Paloma el sábado. Disco de verdad, en un salón de baile de los de antes.\n"
         "Y el domingo, si aún te quedan piernas, Sunday Service en Nubel. Gratis.", seed=9)


def wolf():
    o = OUT + "/wolf"; os.makedirs(o, exist_ok=True)
    c = frame("54c0b005-ac0ecb37-46e1-4342-b756-4cf992fbd68f.mp4", 6, TMP + "/w0.jpg")
    kit.t1(c, o + "/s1.jpg", "Villalobos y Lutz, doce horas un domingo en *WOLF*",
           kicker="Loud-Contact x Trip · Xmas Edition · domingo 20 de diciembre", tagtxt="BARCELONA",
           cred=ARCH, size=88, focus=(0.5, 0.5))
    note(o + "/s2.jpg",
         "De las seis de la tarde a las seis de la mañana. En domingo.",
         "Ricardo Villalobos y Nicolas Lutz encabezan la «Xmas Edition» de Loud-Contact y Trip en WOLF "
         "Barcelona. Con ellos, Dyed Soundorom, Tania Vulcano y Lumiere, y dos invitados que la organización "
         "todavía no ha desvelado.\n"
         "En RA ya no quedan entradas de 19, 24, 29 ni 35 €. Se vende la última tanda, a 39 €, y otra a 29 € "
         "para quien entre antes de las 22:00.\n"
         "Por una vez, llegar pronto sale a cuenta.", seed=11)


def stories():
    o = OUT + "/stories"; os.makedirs(o, exist_ok=True)
    s1 = frame("4ccbc5f3-ccdf5887-4e12-45a1-87ce-fd23182b33b4.mp4", 4, TMP + "/st1.jpg")
    kit.story(s1, o + "/st1_1030.jpg", "Viernes 18 en Madrid: Röyksopp o *Horse Meat Disco*",
              sub="Lula Club y Sala Villanos, a cinco minutos andando", sticker="LA SEMANA QUE VIENE", cred=ARCH)
    kit.story(frame("IMG_1698.mp4", 30, TMP + "/st2.jpg"), o + "/st2_1305.jpg", "LA AGENDA del finde ya está *fuera*",
              sub="26 fechas en Madrid y Barcelona", sticker="NUEVO POST", cred=ARCH)
    kit.story(frame("5f0a52df-19b6c6fa-1553-4cb5-9491-817db681aecd.mp4", 5, TMP + "/st3.jpg"), o + "/st3_1935.jpg", "Jeff Mills agota la *Monumental*",
              sub="Y a las diez, a cenar", sticker="NUEVO REEL", cred=ARCH)
    kit.story(frame("54c0b005-ac0ecb37-46e1-4342-b756-4cf992fbd68f.mp4", 6, TMP + "/st4.jpg"), o + "/st4_2200.jpg", "Villalobos y Lutz, doce horas en *domingo*",
              sub="WOLF Barcelona · 20 de diciembre", sticker="NUEVO POST", cred=ARCH)
    meme_story(frame("IMG_6729.mp4", 30, TMP + "/st5.jpg"), o + "/st5_2300_meme.jpg",
               "techno de cuatro a diez de la tarde. por fin un sábado que acaba a la hora de cenar con tu madre.", None)


if __name__ == "__main__":
    for f in sys.argv[1:] or ["agenda", "wolf", "stories"]:
        globals()[f]()
