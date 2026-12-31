"""su_btxt · jueves 31/12/2026 · LA AGENDA (Madrid + Barcelona, 31 dic - 3 ene). Carrusel 7 slides a 1080x1350.
Datos: RA GraphQL consultado el 31/12 a las 07:59-08:10 (Madrid). Ver datos/."""
import sys, os
sys.path.insert(0, "/home/claude/su_btxt-media/engine")
from PIL import Image, ImageDraw
import kit, v4, notes
from kit import F, wordmark, WHITE, LIME

OUT = os.path.dirname(os.path.abspath(__file__))
FR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotos")
W, H = 1080, 1350


def agenda_slide(src, out, city, days, items, focus=(0.5, 0.5), seed=3):
    im = Image.new("RGB", (W, H), (12, 12, 12))
    ph = 330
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
kit.t1(FR + "/oscarmulero.jpg", "s1.jpg", "El Año Nuevo de Oscar Mulero ya está agotado. Así está la taquilla del finde en Madrid y *Barcelona.*",
       kicker="LA AGENDA su_btxt · del jueves 31 de diciembre al domingo 3 de enero", tagtxt="LA AGENDA",
       cred="Oscar Mulero comisaría el Año Nuevo de Laster en The Bassement (Madrid)",
       size=62, focus=(0.47, 0.4))

mad1 = ["Nubel, en el Reina Sofía · El último servicio del año con Yahaira y Toni Aparisi, de 13:00 a 19:00. Gratis con QR hasta llenar, y cava para brindar",
        "Cadavra · Sigh Club: DMX Krew en directo, Laurine & Cecilio y diez más, hasta las 8:00. 70 € con copa",
        "Lugar secreto · Plus One x Studio76: Stanislav Tolkachev, Svreca, SAINT SINNER y Jesús Riaño, hasta las 14:00 del día 1. 43,40 €",
        "Carabanchel, lugar secreto · 40Hz x Modulate: Duburban, Modesto, PAN en vinilo y Cedrik, hasta las 10:00. 34,10 €",
        "Mondo · Lammer y Gerardo Niva b2b Kim Swim. Puertas a la 1:00, desde 54,55 €",
        "Specka · Halley Club con SOSANDLOW y Alvaro Cabana. Puertas a la 1:00, desde 28,25 €"]
mad2 = ["Vie 1 · The Bassement · Laster: Oscar Mulero, Dasha Rush contra Adriana Lopez, Luigi Tozzi en directo, Steffi y Roll Dann, de 18:00 a 6:00. Agotado",
        "Vie 1 · LFO · Symbole: Architectural, Cristal Roto, exuvia y seis más, de 17:00 hasta el final",
        "Vie 1 · Sala ART · CHRØMA, noche de vinilo con Tarkno y Horacio Cruz desde las 22:00. 19,90 € con copa",
        "Vie 1 · Teatro Magno · Playgirl con Katy De Jesus, llegada de Berlín. 45 €",
        "Sáb 2 · The Bassement · Richie Hawtin. Agotado",
        "Sáb 2 · Specka · 38 años: Rosy Specka y 404 Error con los clásicos. Solo en puerta, hasta llenar",
        "Dom 3 · El Sótano · Bossa Tardeo desde las 18:00. Gratis hasta las 19:00"]
bcn1 = ["33|45, en el Raval · Cap d'Any desde las 20:00 con Omen, MENTA, DJ Frankie y Ed Warner, de 33 a 78 rpm. Gratis con la entrada «45|33»",
        "Oblicuo Hi-Fi, en Gràcia · Ritual de Planet Venus con Marta Mer & ONA, CAMILLA, Ale Hope & Virgi Nou, de 21:00 a 4:00. 36,35 €",
        "Esferic · East End Dubs, cinco horas, y Max Haas. Última tanda, 99 € entrando antes de las 2:00",
        "Studio Stereo · Cabanne (Perlon, Yoyaku), Hugo Martinez y Pau Rosés. Puertas a las 0:30. Última tanda, 74,75 €",
        "La Paloma · Hunky Funky, disco y funk con Helena Guedes desde las 0:30. Entrada general agotada",
        "Agotados a las 8 de la mañana: Nathalie Seres y Cosmo en LAUT, y Vitalic en Moog"]
bcn2 = ["Vie 1 · Bosc Tancat · Output: Hawtin de 17:00 a 19:00 en el bosque; Red Axes y Shonky b2b Ivan Smagghe en el club. 50 € antes de las 14:00",
        "Vie 1 · Les Enfants Brillants · After de Output con Laia, Flug y Montero. 10 € antes de la 1:00",
        "Vie 1 · Razzmatazz · Torax: Altinbas, Baylas en directo, GiGi FM, Haruka y Marco Shuttle, desde las 17:00",
        "Vie 1 · Nitsa (Astin) · Ángel Molina toda la noche. 21,50 €",
        "Sáb 2 · Mad Radio · Magicroom de día con Valdivia y Marcelo Cura, de 11:00 a 19:30, gratis",
        "Sáb 2 · La Paloma · Flash Dance con Siria DJ y Mr Majestyk, de 18:00 a 0:00. 18,50 €",
        "Sáb 2 · Les Enfants · Alex Pott b2b Ion Pananides. Desde 11,30 €"]

agenda_slide(FR + "/svreca.jpg", "s2.jpg", "MADRID", "NOCHEVIEJA, JUEVES 31", mad1, focus=(0.5, 0.35), seed=5)
agenda_slide(FR + "/steffi.jpg", "s3.jpg", "MADRID", "AÑO NUEVO, SÁBADO 2 Y DOMINGO 3", mad2, focus=(0.4, 0.3), seed=6)
agenda_slide(FR + "/eastenddubs.jpg", "s4.jpg", "BARCELONA", "NOCHEVIEJA, JUEVES 31", bcn1, focus=(0.7, 0.4), seed=7)
agenda_slide(FR + "/ivansmagghe.jpg", "s5.jpg", "BARCELONA", "AÑO NUEVO Y SÁBADO 2", bcn2, focus=(0.5, 0.35), seed=8)

notes.note("s6.jpg", "La fiesta más apuntada de enero en Madrid no lleva cabeza de cartel: son seis residentes de *Laster.*",
           "El sábado 16, Laster junta en The Bassement a seis de los suyos en tres b2b: Liszt con D-Leria, Roll Dann con Nastia Reigel y Shadow Hrym con Hadone. Primera tanda, 20 €.\n"
           "A las 8 de esta mañana llevaba 1.206 apuntados. La siguiente de Madrid entre el 7 y el 24 de enero no llegaba a 120, y la más seguida de Barcelona se quedaba en 801.\n"
           "Para empezar el año, Madrid se ha apuntado antes a los de casa que a cualquier nombre de fuera.",
           seed=9, size=62)
notes.note("s7.jpg", "La letra *pequeña* de la música de club.", "Contexto, nombres y lo que no sale en el flyer. Síguenos en @su_btxt.", seed=99, size=110, top=430)

ims = [Image.open(f"s{i}.jpg").resize((360, 450)) for i in range(1, 8)]
p = Image.new("RGB", (360 * 7, 450)); [p.paste(x, (360 * i, 0)) for i, x in enumerate(ims)]
p.save("preview.jpg", quality=88)
