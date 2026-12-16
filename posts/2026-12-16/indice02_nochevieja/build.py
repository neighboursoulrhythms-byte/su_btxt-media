import sys; sys.path.insert(0, "/home/claude/media/engine")
import kit, notes
kit.W, kit.H = 1080, 1350; notes.W, notes.H = 1080, 1350
from PIL import Image, ImageDraw
W,H=1080,1350
CREAM=(243,238,226); LIME=kit.LIME

# 1 portada
kit.t1("moog.jpg", "s1.jpg", "Entrar a un club en Nochevieja: 20 € en Madrid y en *Barcelona.*",
       kicker="Índice su_btxt Nº 02 · precio de partida mediano en RA", tagtxt="ÍNDICE", cred="", focus=(0.66, 0.5), size=64)

# 2 gráfico
im = Image.new("RGB", (W, H), (14,14,14)); im = kit.grain(im, 4, 2); d = ImageDraw.Draw(im)
kit.wordmark(d)
kit.headline(im, 64, 330, "Nochevieja contra un finde *normal.*", 72, maxw=W-130)
d = ImageDraw.Draw(im)
fl = kit.F("ui", 30); fs = kit.F("uim", 26); fb = kit.F("head", 40)
def legend(y):
    d.rectangle((66, y+6, 90, y+30), fill=(236,232,222)); d.text((100, y), "Finde 18-20 dic", font=fs, fill=(236,232,222))
    d.rectangle((360, y+6, 384, y+30), fill=LIME); d.text((394, y), "Nochevieja y Año Nuevo", font=fs, fill=(236,232,222))
def block(y, title, data, maxv, fmt):
    d.text((66, y), title, font=fl, fill=(255,255,255)); y += 62
    for city, a, b, la, lb in data:
        d.text((66, y+22), city, font=fs, fill=(200,196,188))
        x0 = 270; span = 620
        for i,(v,lab,col) in enumerate([(a,la,(236,232,222)),(b,lb,LIME)]):
            yy = y + i*46; wv = max(6, int(span*v/maxv))
            d.rectangle((x0, yy, x0+wv, yy+34), fill=col)
            d.text((x0+wv+14, yy-2), lab, font=kit.F("ui", 28), fill=(255,255,255))
        y += 130
    return y
legend(390)
y = block(470, "Precio de partida mediano", [("Madrid",15,20,"15 €","20 €"),("Barcelona",12,20,"12 €","20 €")], 22, None)
y = block(y+40, "Fiestas que piden 30 € o más", [("Madrid",2,41,"1 de 50","9 de 22"),("Barcelona",0,45,"0 de 51","14 de 31")], 50, None)
d.text((66, H-110), "Precio de partida que anuncia cada fiesta en RA (Madrid y Barcelona).", font=kit.F("uim", 22), fill=(170,166,158))
d.text((66, H-78), "Nochevieja y Año Nuevo: fiestas del 31/12 y el 1/1. Datos del 15 y el 16/12.", font=kit.F("uim", 22), fill=(170,166,158))
im.save("s2.jpg", quality=93)

notes.note("s3.jpg", "Lo gratis se queda en *casa.*",
  "Un finde normal de diciembre, 12 fiestas de Madrid y 10 de Barcelona no piden nada por entrar, o tienen una opción gratis. Para el 31 y el 1 quedan una en Madrid y dos en Barcelona.\n"
  "Arriba pasa lo contrario. Ese finde solo una fiesta, en Fabrik, pedía 30 € o más. En Nochevieja y Año Nuevo son 9 en Madrid y 14 en Barcelona.", seed=3)

notes.note("s4.jpg", "Y aun así, no ha *subido.*",
  "Frente a la Nochevieja pasada, el precio de partida mediano se queda en 20 € en Barcelona y baja de 25 a 20 en Madrid.\n"
  "Con una salvedad: para esas dos noches, RA acabó listando 31 fiestas en Madrid y 73 en Barcelona. A dos semanas, este año van 36 y 47. Faltan fiestas por entrar, y pueden mover la cifra.", seed=5)

notes.note("s5.jpg", "Donde va más gente, se paga *más.*",
  "En las fiestas con 100 apuntados o más, la mediana sube a 25 € en Madrid y a 30 € en Barcelona.\n"
  "La que más arrastra es la de Output en Bosc Tancat el día 1, con Richie Hawtin: 2.870 apuntados en RA, desde 40 €. En Madrid, Laster celebra el Año Nuevo con Oscar Mulero en The Bassement: 419 apuntados, también 40 €.", seed=7)

notes.note("s6.jpg", "Cómo lo hemos *medido.*",
  "Revisamos todas las fiestas que RA lista en Madrid y Barcelona para el 31/12 y el 1/1: 83 este año (consulta del 16/12) y 104 en la Nochevieja pasada. Quitamos las que no publican precio y las duplicadas. Quedan 53 y 69.\n"
  "La comparación es con el finde del 18 al 20 de diciembre: 101 fiestas con precio, consultadas el 15/12.\n"
  "«Precio de partida» es la cifra más baja que pone la promotora en RA. Puede no incluir gastos. Usamos la mediana, que no se deja arrastrar por los extremos. Las fiestas de 2025 llevan el precio que dejó la promotora.", seed=9, size=66, top=190)

notes.closer("s7.jpg")
ims=[Image.open(f"s{i}.jpg").resize((360,450)) for i in range(1,8)]
p=Image.new("RGB",(360*7,450)); [p.paste(x,(360*i,0)) for i,x in enumerate(ims)]; p.save("preview.jpg",quality=88)
