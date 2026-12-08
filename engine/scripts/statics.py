"""su_btxt 8/12: La Monte Young (tipográfico), stories y meme opcional."""
import sys
sys.path.insert(0, "/home/claude/su_btxt-media/engine")
import kit
from kit import F, LIME, WHITE, BLACK, wordmark, grain
from PIL import Image, ImageDraw
import numpy as np

O = "/home/claude/work/out/"
W, H = 1080, 1350
SW, SH = 1080, 1920
CREAM = (243, 239, 228)


def wrap(d, text, f, maxw):
    out, line = [], ""
    for w in text.split(" "):
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: line = t
        else: out.append(line); line = w
    out.append(line); return out


def para(d, x, y, text, f, col, maxw, lh):
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=col); y += lh
    return y


def drone(im, y, x0=0, x1=None, seed=1):
    """una nota sostenida: línea lima de lado a lado con un leve temblor"""
    x1 = x1 or im.width
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed)
    for x in range(x0, x1, 2):
        dy = 1.2 * np.sin(x / 37.0) + rng.normal(0, 0.25)
        d.rectangle((x, y + dy - 3, x + 2, y + dy + 3), fill=LIME)


# ---------- feed: La Monte Young ----------
def lmy(out):
    im = Image.new("RGB", (W, H), (12, 12, 11)); d = ImageDraw.Draw(im)
    wordmark(d, 64, 60, WHITE, 36)
    f = F("head", 84)
    y = para(d, 64, 250, "Si alguna vez has bailado diez minutos sobre la misma nota, esto va por él.", f, WHITE, W - 128, 92)
    drone(im, 860)
    d.text((64, 960), "La Monte Young", font=F("head", 58), fill=WHITE)
    d.text((64, 1035), "1935-2026", font=F("uim", 34), fill=(190, 186, 176))
    para(d, 64, 1130, "Muere a los 91 años el pionero del drone y del minimalismo. Sin sus notas sostenidas no se entiende el techno más hipnótico.", F("uim", 30), (215, 210, 200), W - 128, 42)
    grain(im, 4).save(out, quality=93)


# ---------- story tipográfica ----------
def story_txt(out, kicker, title, sub, sticker="NUEVO POST", line=True):
    im = Image.new("RGB", (SW, SH), (12, 12, 11)); d = ImageDraw.Draw(im)
    wordmark(d, 64, 140, WHITE, 40)
    if sticker:
        f = F("ui", 30); tw = d.textlength(sticker, font=f)
        d.rectangle((64, 560, 64 + tw + 36, 614), fill=LIME); d.text((82, 570), sticker, font=f, fill=BLACK)
    d.text((64, 680), kicker, font=F("ui", 34), fill=LIME)
    y = para(d, 64, 750, title, F("head", 96), WHITE, SW - 128, 104)
    if line: drone(im, y + 70, seed=4)
    para(d, 64, y + 140, sub, F("uim", 38), (225, 220, 210), SW - 128, 52)
    grain(im, 4).save(out, quality=92)


if __name__ == "__main__":
    lmy(O + "lmy_s1.jpg")
    story_txt(O + "story_kwata.jpg", "VIERNES 11 · CASABANCHEL · MADRID",
              "K Wata debuta en Madrid y ya no quedan entradas",
              "El neoyorquino toca en directo de 19:00 a 23:00 con ONYRO, con harold. y Marini. En RA, evento agotado y lista de reventa abierta.",
              sticker="ESTA SEMANA")
    story_txt(O + "story_lmy.jpg", "NUEVO POST",
              "Adiós a La Monte Young, el padre del drone",
              "Murió el 4 de diciembre en Nueva York, a los 91 años. Te contamos por qué suena en tu club.",
              sticker="")
