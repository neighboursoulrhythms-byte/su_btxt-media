import sys; sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit, notes
from kit import W, H, F, shade, grain, warm, fit, wordmark, credit
I = "img/"
INK = (20, 19, 17)


def dark(src, out, line, cred, focus=(0.5, 0.5)):
    """foto oscura: texto blanco abajo sobre degradado"""
    im = shade(grain(warm(fit(src, (W, H), focus))), bottom=0.55, bk=0.97)
    import numpy as np
    a = np.asarray(im).astype(np.float32); h = a.shape[0]
    y = np.linspace(0, 1, h)[:, None, None]
    a *= 1 - np.clip((y - 0.58) / 0.22, 0, 1) * 0.62
    im = Image.fromarray(a.astype(np.uint8))
    d = ImageDraw.Draw(im); wordmark(d)
    _txt(d, line, (255, 255, 255))
    credit(d, cred)
    im.save(out, quality=93)


def light(src, out, line, cred, focus=(0.5, 0.5)):
    """foto de producto sobre fondo claro: texto en tinta, sin degradado"""
    im = grain(fit(src, (W, H), focus), 4)
    d = ImageDraw.Draw(im); wordmark(d, col=INK)
    _txt(d, line, INK)
    credit(d, cred, col=(90, 86, 80))
    im.save(out, quality=93)


def _txt(d, line, col):
    f = F("ui", 42); ls = []
    for p in line.split("\n"): ls += kit.lines_of(d, p, f, W - 130)
    y = H - 130 - len(ls) * 56
    for ln in ls:
        d.text((58, y), " ".join(w for w, _ in ln), font=f, fill=col); y += 56


kit.t1(I + "groove_main.jpg", "s1.jpg",
       "Cerraron el club, lo desmontaron y lo metieron en una *caja.*",
       kicker="Múnich · BLITZ", tagtxt="CLUB", cred="Foto: Simon Vorhammer", size=68, focus=(0.5, 0.5))
dark(I + "ra_banner.jpg", "s2.jpg",
     "Casi diez años en la Museumsinsel, dentro del\nDeutsches Museum. En agosto se apagó.",
     "Foto: BLITZ", focus=(0.5, 0.5))
light(I + "bd_05.jpg", "s3.jpg",
      "Seis vinilos de 12\" en una caja de madera,\nnumerada a mano. Y sin reedición.",
      "Foto: BLITZ discs")
light(I + "bd_04.jpg", "s4.jpg",
      "Por el logo troquelado asoma el vinilo verde,\ncomo los altavoces verdes de la sala.",
      "Foto: BLITZ discs")
light(I + "bd_06.jpg", "s5.jpg",
      "25 temas hechos para despedirse. Abren\nZenker Brothers, cierra Gerd Janson.",
      "Foto: BLITZ discs")
notes.note("s6.jpg", "La caja se agotó. La fiesta vuelve el *1 de enero.*",
           "CRUISE XXX-TRA LARGE: 48 horas en tres pistas, desde las 14:00 de Año Nuevo hasta la mañana del domingo 3.\n"
           "Es la primera fiesta de BLITZ desde que cerró. Esta vez, en la Prinzregentenstraße 1.",
           seed=5, size=76)
notes.note("s7.jpg", "La letra *pequeña* de la música de club.",
           "Contexto, nombres y lo que no sale en el flyer. Síguenos en @su_btxt.", seed=99, size=110, top=430)
ims = [Image.open(f"s{i}.jpg").resize((360, 450)) for i in range(1, 8)]
p = Image.new("RGB", (360 * 7, 450)); [p.paste(x, (360 * i, 0)) for i, x in enumerate(ims)]; p.save("preview.jpg", quality=88)
