import sys; sys.path.insert(0, "/home/claude/media/engine")
import kit, notes
kit.W, kit.H = 1080, 1350; notes.W, notes.H = 1080, 1350
from PIL import Image, ImageDraw, ImageEnhance
W,H=1080,1350; LIME=kit.LIME

kit.t1("niva.jpg", "s1.jpg", "El DJ que más pincha en Madrid en diciembre es el que programa el *club.*",
       kicker="Índice su_btxt Nº 03 · quién pincha más este mes", tagtxt="ÍNDICE", cred="Gerardo Niva", focus=(0.45, 0.4), size=64)

# 2 ranking
rows=[("Navider",11,"Slow Club","BCN"),("Gerardo Niva",9,"Mondo","MAD"),("Sarah Andersson",8,"Noxe","BCN"),("Victor Hugo",8,"Chica Club y Sidecar","BCN"),
("Maik Miroux",7,"Casa Amante","MAD"),("Reitze",6,"Skin Club","MAD"),("Yahaira",6,"berlinClub y otras","MAD/VLC"),("Nesi",6,"Noxe","BCN"),("Adviro",6,"M7 Club","BCN"),("Maadraassoo",6,"varias salas","BCN/VLC")]
im = kit.grain(Image.new("RGB",(W,H),(14,14,14)),4,2); d=ImageDraw.Draw(im); kit.wordmark(d)
kit.headline(im, 64, 250, "Los que más *repiten.*", 76, maxw=W-130); d=ImageDraw.Draw(im)
d.text((66,272),"Noches en cabina del 1 al 31 de diciembre, en RA", font=kit.F("uim",28), fill=(200,196,188))
y=350; fn=kit.F("ui",32); fs=kit.F("uim",26)
for i,(n,k,v,c) in enumerate(rows):
    d.text((66,y),n,font=fn,fill=(255,255,255))
    d.text((66,y+40),f"{v} · {c}",font=fs,fill=(170,166,158))
    x0=520; span=420; wv=int(span*k/11)
    d.rectangle((x0,y+12,x0+wv,y+56),fill=LIME if i<2 else (236,232,222))
    d.text((x0+wv+14,y+8),str(k),font=kit.F("head",40),fill=(255,255,255))
    y+=88
d.text((66,H-80),"Madrid, Barcelona, Valencia y Bilbao. 1.062 fiestas, consulta del 22/12.",font=kit.F("uim",24),fill=(170,166,158))
im.save("s2.jpg",quality=93)

def photonote(src,out,big,small,focus=(0.5,0.5),dark=0.42):
    im=kit.fit(src,(W,H),focus); im=ImageEnhance.Brightness(im).enhance(dark); im=kit.grain(kit.warm(im))
    d=ImageDraw.Draw(im); kit.wordmark(d)
    f=kit.F("head",74); n=len(kit.lines_of(d,big,f,W-140)); top=250
    kit.headline(im,64,top+n*74,big,74,maxw=W-140); d=ImageDraw.Draw(im)
    notes._para(d,66,top+n*74+70,small,kit.F("uim",36),(245,242,235),W-150,50)
    im.save(out,quality=93)

photonote("mondo.jpg","s3.jpg","Nueve de diez *noches.*",
 "Mondo tiene diez fiestas en RA este diciembre, en la sala Cocó de la calle Alcalá. Gerardo Niva está en nueve. Solo se libra la de Miss Kittin.\n"
 "Su propia ficha lo resume: residente, programador y fundador de Mondo. Por su cabina pasan Eliza Rose, Pablo Bozzi y, el 26, John Talabot. El invitado cambia cada semana. Él no.", focus=(0.5,0.5), dark=0.38)

photonote("slowclub.jpg","s4.jpg","En Barcelona, el que más pincha también lleva la *sala.*",
 "Navider sale en 11 de las 14 noches de Slow Club, en la calle París. En siete pincha solo, de las doce a las cinco o las seis.\n"
 "Su ficha dice que es residente y encargado del club. Le tocan el 24, el 25 y el 31. Las otras tres noches del mes son de Frankie G.", focus=(0.55,0.5), dark=0.36)

notes.note("s5.jpg", "Por arriba, los de *casa.*",
 "En todo el mes pasan 1.524 artistas por esas cabinas, y 1.201 lo hacen una sola noche. Solo 18 llegan a cinco.\n"
 "La lectura de casa: diciembre se vende con los nombres de fuera, pero lo sostienen los de dentro. Cuando un club te gusta, el residente suele ser la razón por la que vuelves.\n"
 "Bilbao casi no aparece: 7 fiestas en RA en todo el mes. Es lo que se ve en RA, no lo que hay en la ciudad.", seed=4)

notes.note("s6.jpg", "Cómo lo hemos *medido.*",
 "El 22/12 descargamos todas las fiestas que RA lista del 1 al 31 de diciembre en sus zonas de Madrid, Barcelona, Valencia y Bilbao: 1.107 registros, 1.066 fiestas tras quitar las de varios días repetidas, y 1.062 sin las 4 canceladas.\n"
 "Contamos noches por artista (fecha y sala distintas), solo con los artistas enlazados en el cartel de RA. 256 fiestas no enlazan a nadie y quedan fuera. Las zonas incluyen el área metropolitana. Del 22 al 31 aún pueden entrar fiestas.", seed=8, size=66, top=170)

notes.note("s7.jpg", "La letra *pequeña* de la música de club.", "Contexto, nombres y lo que no sale en el flyer. Síguenos en @su_btxt.", seed=99, size=110, top=430)
ims=[Image.open(f"s{i}.jpg").resize((360,450)) for i in range(1,8)]
p=Image.new("RGB",(360*7,450)); [p.paste(x,(360*i,0)) for i,x in enumerate(ims)]; p.save("preview.jpg",quality=88)
