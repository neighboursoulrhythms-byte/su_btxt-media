"""su_btxt · jueves 24/12/2026 · LA AGENDA (Madrid + Barcelona, 24-27 dic). Carrusel 7 slides a 1080x1350."""
import sys, os
sys.path.insert(0, "/home/claude/su_btxt-media/engine")
from PIL import Image, ImageDraw
import kit, v4, notes
from kit import F, wordmark, WHITE, LIME

OUT = os.path.dirname(os.path.abspath(__file__))
FR = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/-home-claude/484381bf-0c69-53a2-a494-e01765ce3ab0/scratchpad/img"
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
kit.t1("dvs1.jpg", "s1.jpg", "La Navidad de club va de DVS1 en Toledo a Freddy K en *Barcelona.*",
       kicker="LA AGENDA su_btxt · del jueves 24 al domingo 27 de diciembre", tagtxt="LA AGENDA",
       cred="DVS1, en Nochebuena en FClub (Sonseca, Toledo)",
       size=64, focus=(0.62, 0.3))

mad1 = ["Jue 24 · Lasociaciøn · Soundhall cumple dos años con Beatrice (DE), E2NMN, exuvia y sus residentes. 10 €",
        "Jue 24 · FClub, en Sonseca (Toledo) · DVS1, Roll Dann, Ramiro Lopez y Luis MF. 16 €",
        "Noche del 24 · Mondo · Daria Kolosova, ØTTA y Gerardo Niva, desde la 1:00",
        "Vie 25 · LAB theCLUB · Space of Sound de Navidad con De La Swing y Technasia, desde las 20:00. 20 €",
        "Vie 25 · Cadavra · CDVR Booth con Andrea Zarco, EKEL y Rony Finkel. 5 € antes de la 1:00",
        "Vie 25 · Specka · Casa Pangea, noche de residentes con XDP, pHer Enough, Luci B y Cilla. 15-18 €"]
mad2 = ["Sáb 26 · Mondo · John Talabot, Gerardo Niva y DJ Swisherman",
        "Sáb 26 · Cadavra · Anfang x Ater Cosmo con Psyk, Jesus Riaño y Reqwest. De 0 a 15 €",
        "Sáb 26 · The Bassement · Laster Club: Ignez toda la noche",
        "Sáb 26 · Siroco · Gusano Club con Gabriel Belabbas, Posada y Lucien",
        "Sáb 26 · El Internacional · Timeless (Jazzin Club), de 17:00 a 22:00",
        "Dom 27 · Skin Club · Misa con Modesto, Reitze y RUHE"]
bcn1 = ["Jue 24 · Les Enfants Brillants · Noizer con Ivan Szew, Carol Nyx y RŌ b2b SIVINSKI",
        "Jue 24 · Moog · Bambi (BE)",
        "Vie 25 · Recreo Bar · Ank Abend con Miguel Silva, desde las 21:00",
        "Vie 25 · INPUT · PRISM con Yanamaste y Ronze. 40 €",
        "Vie 25 · LAUT · Tilect con 21b, Alex Lauks y Røpe. 11 €",
        "Vie 25 · Les Enfants Brillants · Carrencà: Ferdinand Monk b2b Pau Rosés, toda la noche",
        "Sáb 26 · Studio Stereo · Capricho con Anna Wall, Bastard Love y más, desde las 20:00. 25 €"]
bcn2 = ["Sáb 26 · Razzmatazz · Human con Freddy K, Cecilia Tosh y Laia. Puertas a la 1:00. 18 €",
        "Sáb 26 · Nitsa · Jackies con Marco Faraone, toda la noche en set de house",
        "Sáb 26 · Luz de Gas · Petit Comité of House: Bastian Bux b2b Piem, toda la noche",
        "Sáb 26 · Elevé Social Club · Barcelona Modular Society: seis directos modulares desde las 18:00. Gratis con el flyer",
        "Dom 27 · Macarena Club · Move Your Body con Mila Morr y Civic Grief. 10 €",
        "Dom 27 · Garage 442 · Selektah Sessions: broken beat y house con Leon James, Greg T y jbdeq. Gratis"]

agenda_slide(FR + "/daria.jpg", "s2.jpg", "MADRID", "NOCHEBUENA Y NAVIDAD", mad1, focus=(0.6, 0.3), seed=5)
agenda_slide(FR + "/psyk.jpg", "s3.jpg", "MADRID", "SÁBADO 26 Y DOMINGO 27", mad2, focus=(0.47, 0.6), seed=6)
agenda_slide(FR + "/annawall.jpg", "s4.jpg", "BARCELONA", "NOCHEBUENA, NAVIDAD Y SÁBADO TARDE", bcn1, focus=(0.5, 0.5), seed=7)
agenda_slide(FR + "/faraone.jpg", "s5.jpg", "BARCELONA", "SÁBADO 26 Y DOMINGO 27", bcn2, focus=(0.5, 0.35), seed=8)

notes.note("s6.jpg", "Tres planes para cuando se acabe la *sobremesa.*",
           "Nochebuena: DVS1 en FClub, en el kilómetro 96 de la carretera de Ciudad Real. Residente histórico de Berghain, en Sonseca, por 16 €.\n"
           "Sábado en Barcelona: Freddy K en Human, la sala de electrónica de Razzmatazz, que este mes ha cumplido 26 años. Pincha techno desde 1991.\n"
           "Sábado en Madrid: Psyk, el fundador de Non Series, en Cadavra. Techno hipnótico y entrada de 0 a 15 €.",
           seed=9, size=70)
notes.note("s7.jpg", "La letra *pequeña* de la música de club.", "Contexto, nombres y lo que no sale en el flyer. Síguenos en @su_btxt.", seed=99, size=110, top=430)

ims = [Image.open(f"s{i}.jpg").resize((360, 450)) for i in range(1, 8)]
p = Image.new("RGB", (360 * 7, 450)); [p.paste(x, (360 * i, 0)) for i, x in enumerate(ims)]
p.save("preview.jpg", quality=88)
