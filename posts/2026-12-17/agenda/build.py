"""su_btxt · jueves 17/12/2026 · LA AGENDA (Madrid + Barcelona, 17-20 dic). Carrusel 7 slides a 1080x1350."""
import sys, os
sys.path.insert(0, "/home/claude/su_btxt-media/engine")
from PIL import Image, ImageDraw
import kit, v4, notes
from kit import F, wordmark, WHITE, LIME

OUT = os.path.dirname(os.path.abspath(__file__))
FR = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/-home-claude/ed9b10b9-51ea-57ca-bbb2-04f9e6dc6a7e/scratchpad"
W, H = 1080, 1350


def agenda_slide(src, out, city, days, items, focus=(0.5, 0.5), seed=3):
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
    size = 34
    while v4.box_h(bw, items, size=size, pad=20) > H - top - 80 and size > 19:
        size -= 1
    print(out, "box size", size)
    v4.textbox(im, 48, top, bw, items, size=size, pad=20)
    d = ImageDraw.Draw(im)
    v4.mark(d, None)
    im.save(out, quality=93)


os.chdir(OUT)
kit.t1("hmd.jpg", "s1.jpg", "El último finde antes de Nochebuena, en Madrid y *Barcelona.*",
       kicker="LA AGENDA su_btxt · del jueves 17 al domingo 20 de diciembre", tagtxt="LA AGENDA",
       cred="Horse Meat Disco, el viernes en Sala Villanos · Foto: Horse Meat Disco (CC BY-SA 4.0)",
       size=64, focus=(0.5, 0.35))

mad1 = ["Jue 17 · Skin Club · La Casita con Mykki Blanco, SPICY LAB y Ezekiel",
        "Jue 17 · The Bassement · VIBR8 con Denis Sulta, PARAMIDA, Maher Daniel y Yahaira",
        "Jue 17 · Club Malasaña · Soundbaths con DIGUES, Mar Bravo y BIHABI",
        "Vie 18 · Sala Villanos · Horse Meat Disco, Sama Yax y Onelia",
        "Vie 18 · Cadavra · bloom con Bambi, zizi K, Gala, Daldomi y Blue Terrain",
        "Vie 18 · LFO · La Unity Vol. 2 con Emi Koto, Groovemami, Luska y Elena Megi",
        "Vie 18 · Goya Social Club · Baila Ritmo con Tom Nolan y Diego Terán. Gratis hasta la 1:30"]
mad2 = ["Vie 18 · Lugar por anunciar · ÉNFASIS con Anika Kunst, Angela Grief, Dzeko b2b Baldman, KATIA, Marcos F y Xorpel",
        "Sáb 19 · Specka · Halley Club con Roman Flügel y David Ponziano. Entradas solo en puerta",
        "Sáb 19 · Mondo · Pablo Bozzi, Gerardo Niva y Yesca",
        "Sáb 19 · Lasociaciøn · Barro Showcase, especial 20 años de Nöle, con Nöle, Ricardo Morales y Amperia",
        "Sáb 19 · High Club Room · Tortilla con Depaart, desde las 18:30",
        "Dom 20 · Nubel · Sunday Service con Jay Luna y Hugo Carter, desde las 17:00. Gratis"]
bcn1 = ["Jue 17 · Bridge 48 · Rituals con Rabent, Tetric, MENTA y Nandes",
        "Jue 17 · Macarena Club · Funk D'Void & Friends",
        "Jue 17 · El Pumarejo · Marina Herlop",
        "Vie 18 · Casa Montjuïc · Suso Saiz, a las 20:30",
        "Vie 18 · Nitsa · Mind Against (cuatro horas), Vaert y Call Super, PARAMIDA y Arista",
        "Vie 18 · La Paloma · Toy Tonics con COEO, FIMIANI, Gee Lane y ALOT",
        "Vie 18 · LAUT · CEE Excursion con Carrier y Lucient"]
bcn2 = ["Vie 18 · 303 Audiophile Bar · El Bassline con Silat Beksi, PiNG y John Karam",
        "Vie 18 · Les Enfants Brillants · Arapu, toda la noche",
        "Sáb 19 · Plaza Monumental · Cierre de SOUNDIT con Boys Noize, Safety Trance y Sofy Suars b2b Tiyumii, desde las 16:00",
        "Sáb 19 · Seaseaclub · Fiesta de Navidad con Ana Alves, Alex Pott y más, desde las 17:00. Gratis si entras antes de las 19:00",
        "Sáb 19 · Razzmatazz · BMT / Human con Efdemin, Psyk y Anika Kunst b2b Tasha",
        "Sáb 19 · Nitsa · Zilzal con DjRUM, 00970 & Dakn y TNTC b2b Opoku, en la sala Astin",
        "Dom 20 · Luz de Gas · Dennis Ferrer, desde las 19:00. Desde 13 € antes de las 21:00"]

agenda_slide(FR + "/m1.jpg", "s2.jpg", "MADRID", "JUEVES Y VIERNES", mad1, seed=5)
agenda_slide(FR + "/m2.jpg", "s3.jpg", "MADRID", "VIERNES, SÁBADO Y DOMINGO", mad2, seed=6)
agenda_slide(FR + "/b1.jpg", "s4.jpg", "BARCELONA", "JUEVES Y VIERNES", bcn1, focus=(0.5, 0.35), seed=7)
agenda_slide(FR + "/b2.jpg", "s5.jpg", "BARCELONA", "VIERNES, SÁBADO Y DOMINGO", bcn2, seed=8)

notes.note("s6.jpg", "Si solo sales una noche, que sea una de *estas.*",
           "En Barcelona, Suso Saiz el viernes en Casa Montjuïc. A las 20:30, que es hora de concierto y no de club, y así llegas a cenar.\n"
           "En Madrid, Roman Flügel el sábado en Specka. No hay venta anticipada: las entradas, solo en puerta.\n"
           "Y el domingo, Dennis Ferrer en Luz de Gas a las siete de la tarde, por 13 € si entras antes de las nueve. House de Nueva York para despedir el finde.",
           seed=9, size=70)
notes.closer("s7.jpg")

ims = [Image.open(f"s{i}.jpg").resize((360, 450)) for i in range(1, 8)]
p = Image.new("RGB", (360 * 7, 450)); [p.paste(x, (360 * i, 0)) for i, x in enumerate(ims)]
p.save("preview.jpg", quality=88)
