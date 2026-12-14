"""su_btxt · nota crema con marcador lima en el titular (*palabra*) y slide final fija.
Uso: notes.note(out, "Título con *marca*", "texto pequeño\nsegundo párrafo", seed=1)
     notes.closer(out, option="A")
"""
import sys
sys.path.insert(0, "/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit
from kit import W, H, F, wordmark, grain, LIME

CREAM = (243, 238, 226)
INK = (20, 19, 17)


def paper(seed=1):
    return grain(Image.new("RGB", (W, H), CREAM), 4, seed)


def _para(d, x, y, text, font, col, maxw, lh):
    for p in text.split("\n"):
        for ln in kit.lines_of(d, p, font, maxw):
            d.text((x, y), " ".join(w for w, _ in ln), font=font, fill=col); y += lh
        y += lh // 2
    return y


def note(out, big, small="", seed=1, size=74, top=230):
    im = paper(seed); d = ImageDraw.Draw(im)
    wordmark(d, 56, 52, INK, 34)
    f = F("head", size)
    n = len(kit.lines_of(d, big, f, W - 140))
    kit.headline(im, 64, top + n * size, big, size, maxw=W - 140, col=INK)
    d = ImageDraw.Draw(im)
    if small:
        _para(d, 66, top + n * size + 70, small, F("uim", 36), (55, 52, 47), W - 150, 50)
    im.save(out, quality=93)


CLOSERS = {
    # título con marca, texto pequeño
    "A": ("Lo que hay debajo del *titular.*", "Música entre líneas.\nSíguenos: @su_btxt"),
    "B": ("Música entre *líneas.*", "La letra pequeña de la música de club.\nSíguenos: @su_btxt"),
    "D": ("Música entre *líneas.*", "Lo que hay debajo del titular.\nSíguenos: @su_btxt"),
    "C": ("La letra *pequeña* de la música de club.", "Música entre líneas.\nSíguenos: @su_btxt"),
}


def closer(out, option="D", seed=99):
    big, small = CLOSERS[option]
    note(out, big, small, seed=seed, size=128, top=470)
