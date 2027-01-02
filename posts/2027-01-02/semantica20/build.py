import sys; sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import numpy as np
import kit, notes
from kit import W, H, F, shade, grain, warm, fit, wordmark, credit, LIME
I = "img/"
TEN = "3781774201 1463353527 4007438230 0344236173 3162371224 2461492887 0375282152 1826371777 3315495962 0393131494".split()
ROMAN = "I II III IV V VI VII VIII IX X".split()


def para(d, text, y, col=(236, 232, 222), size=38, lh=52, x=58, maxw=W - 120):
    f = F("uim", size)
    for p in text.split("\n"):
        for ln in kit.lines_of(d, p, f, maxw):
            d.text((x, y), " ".join(w for w, _ in ln), font=f, fill=col); y += lh
        y += lh // 3
    return y


def block_height(d, text, size=38, lh=52, maxw=W - 120):
    f = F("uim", size); n = 0
    for p in text.split("\n"):
        n += len(kit.lines_of(d, p, f, maxw))
    return n * lh + (text.count("\n")) * (lh // 3)


def photo_text(src, out, title, body, cred="", focus=(0.5, 0.5), size=66, darken=0.62):
    im = shade(grain(warm(fit(src, (W, H), focus))), bottom=0.62, bk=0.96)
    a = np.asarray(im).astype(np.float32)
    y = np.linspace(0, 1, H)[:, None, None]
    a *= 1 - np.clip((y - 0.42) / 0.25, 0, 1) * darken
    im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
    wordmark(d)
    bh = block_height(d, body)
    ybody = H - 110 - bh
    kit.headline(im, 56, ybody - 34, title, size)
    d = ImageDraw.Draw(im)
    para(d, body, ybody)
    if cred: credit(d, cred)
    im.save(out, quality=93)


# 1 · portada: DJ Nobu (foto de prensa)
kit.t1(I + "nobu.jpg", "s1.jpg",
       "Semantica cumple 20 años y DJ Nobu viene a celebrarlo en Madrid y en *Barcelona.*",
       kicker="Sello de techno · 22 y 23 de enero", tagtxt="SELLO", size=64, focus=(0.5, 0.25))

# 2 · las diez portadas de la serie del décimo aniversario, del blanco al negro
im = Image.new("RGB", (W, H), (14, 14, 14)); d = ImageDraw.Draw(im); wordmark(d)
S, G = 184, 14; x0 = (W - (5 * S + 4 * G)) // 2; y0 = 150
for i, a in enumerate(TEN):
    c = Image.open(f"{I}ten_{a}.jpg").convert("RGB").resize((S, S), Image.LANCZOS)
    x = x0 + (i % 5) * (S + G); y = y0 + (i // 5) * (S + G + 40)
    im.paste(c, (x, y))
    d.rectangle((x, y, x + S - 1, y + S - 1), outline=(70, 70, 70), width=1)
    if i == 8:
        d.rectangle((x - 7, y - 7, x + S + 6, y + S + 6), outline=LIME, width=6)
    f = F("ui", 22); t = "10." + ROMAN[i]
    d.text((x + (S - d.textlength(t, font=f)) / 2, y + S + 8), t, font=f,
           fill=LIME if i == 8 else (170, 166, 158))
body2 = ("A DJ Nobu le tocó el noveno, el penúltimo antes del negro. Su tema se llama «Spell» "
         "y comparte disco con Svreca y Neel y con Polar Inertia.")
bh = block_height(d, body2)
kit.headline(im, 56, H - 110 - bh - 34,
             "Para sus diez años, Semantica sacó una serie de diez EP con portadas que van del blanco al *negro.*", 60)
d = ImageDraw.Draw(im); para(d, body2, H - 110 - bh)
d.text((56, H - 62), "Portadas: Semantica Records", font=F("uim", 19), fill=(150, 146, 138))
im.save("s2.jpg", quality=93)

# 3 · el recopilatorio de los 20 años
im = Image.new("RGB", (W, H), (0, 0, 0))
c = Image.open(I + "bc_0640073708.jpg").convert("RGB").resize((760, 760), Image.LANCZOS)
im.paste(c, ((W - 760) // 2, 40)); im = grain(im, 4)
d = ImageDraw.Draw(im); wordmark(d)
body3 = ("«20 Años. Layered from the Individual» junta a Oscar Mulero, Kaiser, Dimi Angelis y Adriana Lopez "
         "con nombres nuevos, y lo cierra Svreca. El sello lo presenta como el primero de la celebración.")
bh = block_height(d, body3)
kit.headline(im, 56, H - 110 - bh - 34, "Veinte años después, la fiesta empieza en casa con un disco de doce *temas.*", 60)
d = ImageDraw.Draw(im); para(d, body3, H - 110 - bh)
d.text((56, H - 62), "Portada: Semantica Records", font=F("uim", 19), fill=(150, 146, 138))
im.save("s3.jpg", quality=93)

# 4 · nota: Madrid el viernes
notes.note("s4.jpg", "El viernes 22, Nobu pasa antes por Madrid con tres horas para él *solo.*",
           "Es la segunda fecha del año de EKHO, en ART Madrid Club (@artmadridclub), de 23:00 a 6:00.\n"
           "Le acompañan Nuke y Cesar Almena, los residentes de la casa. Y en La Capilla, la otra sala, están los de LCV 970.",
           seed=7, size=74)

# 5 · Razzmatazz el sábado
photo_text(I + "human_razz.jpg", "s5.jpg",
           "El sábado 23, la sala 2 de Razzmatazz es de Semantica, con su fundador y con *Nobu.*",
           "Svreca y DJ Nobu, de 23:59 a 6:00, dentro de la noche HUMAN de @razzmatazzclubs. "
           "En las otras salas tocan King Doudou, Aerae en directo y Mutual Trust.",
           focus=(0.42, 0.5), size=62)

# 6 · cierre fijo
notes.note("s6.jpg", "La letra *pequeña* de la música de club.",
           "Contexto, nombres y lo que no sale en el flyer. Síguenos en @su_btxt.", seed=99, size=110, top=430)

ims = [Image.open(f"s{i}.jpg").resize((360, 450)) for i in range(1, 7)]
p = Image.new("RGB", (360 * 6, 450)); [p.paste(x, (360 * i, 0)) for i, x in enumerate(ims)]; p.save("preview.jpg", quality=88)
