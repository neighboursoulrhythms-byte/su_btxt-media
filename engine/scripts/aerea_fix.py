"""Rehace el bloque de texto del mockup AEREA (8/12) con datos verificados."""
import sys
sys.path.insert(0, "/home/claude/su_btxt-media/engine")
from kit import F, LIME, WHITE, headline, grain
from PIL import Image, ImageDraw
import numpy as np

SRC = "/home/claude/su_btxt-media/posts/2026-12-08/aerea/s1.jpg"
OUT = sys.argv[1]
SUB = sys.argv[2] if len(sys.argv) > 2 else ""

im = Image.open(SRC).convert("RGB")
a = np.asarray(im).copy()
a[700:, :, :] = 6
im = grain(Image.fromarray(a), 5)
d = ImageDraw.Draw(im)
d.text((58, 712), "VIERNES 11 · THE BASSEMENT · MADRID", font=F("ui", 28), fill=LIME)
headline(im, 56, 1105, "AEREA agota su vuelta a Madrid y pide una cosa: *móviles* *guardados*", 82, maxw=1080 - 112)
y = 1135
f = F("uim", 33)
words, line = SUB.split(" "), ""
for w in words:
    t = (line + " " + w).strip()
    if d.textlength(t, font=f) <= 1080 - 116: line = t
    else: d.text((58, y), line, font=f, fill=(236, 232, 222)); y += 46; line = w
d.text((58, y), line, font=f, fill=(236, 232, 222))
im.save(OUT, quality=93)
