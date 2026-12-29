import sys; sys.path.insert(0, "/home/claude/media/engine")
import kit, notes
kit.W, kit.H = 1080, 1350; notes.W, notes.H = 1080, 1350
from PIL import Image, ImageDraw, ImageEnhance
W,H=1080,1350; LIME=kit.LIME

kit.t1("specka.jpg", "s1.jpg", "En Madrid, una de cada ocho noches de club llega a las ocho de la *mañana.*",
       kicker="Índice su_btxt Nº 04 · a qué hora acaba la noche", tagtxt="ÍNDICE", cred="Specka", focus=(0.5, 0.5), size=66)

# 2 · gráfico
B=[("Antes de las 3:00",51,248),("De 3:00 a 4:59",81,229),("De 5:00 a 5:59",223,365),("A las 6:00 en punto",561,447),("De 6:01 a 7:59",13,7),("A las 8:00 o más tarde",137,8)]
NM,NB=1066,1304
im=kit.grain(Image.new("RGB",(W,H),(14,14,14)),4,2); d=ImageDraw.Draw(im); kit.wordmark(d)
kit.headline(im,64,330,"Madrid apura hasta las seis. Barcelona se reparte la *noche.*",68,maxw=W-130); d=ImageDraw.Draw(im)
d.text((66,350),"Hora de cierre anunciada, del 1 de octubre al 28 de diciembre de 2026",font=kit.F("uim",26),fill=(200,196,188))
CM=(236,232,222); CB=(120,150,170)
d.rectangle((66,404,90,428),fill=CM); d.text((100,400),f"Madrid · {NM:,} noches".replace(",","."),font=kit.F("ui",26),fill=(240,236,226))
d.rectangle((470,404,494,428),fill=CB); d.text((504,400),f"Barcelona · {NB:,} noches".replace(",","."),font=kit.F("ui",26),fill=(240,236,226))
y=470; span=560; x0=420; mx=60.0
for lab,m,b in B:
    pm=100*m/NM; pb=100*b/NB
    d.text((66,y+18),lab,font=kit.F("ui",30),fill=(255,255,255))
    for k,(p,c) in enumerate([(pm,CM),(pb,CB)]):
        yy=y+k*44; wv=max(3,int(span*p/mx))
        d.rectangle((x0,yy,x0+wv,yy+36),fill=c)
        d.text((x0+wv+12,yy),f"{p:.1f} %".replace(".",","),font=kit.F("ui",28),fill=(240,236,226))
    y+=118
d.text((66,H-96),"Madrid: 137 noches a las 8:00 o más tarde. Barcelona: 8.",font=kit.F("ui",30),fill=(255,255,255))
d.text((66,H-56),"Datos propios, consulta del 29/12. Método en la slide 7.",font=kit.F("uim",22),fill=(170,166,158))
im.save("s2.jpg",quality=93)

def photonote(src,out,big,small,focus=(0.5,0.5),dark=0.42,cred="",mono=False):
    im=kit.fit(src,(W,H),focus)
    im=kit.bw(im) if mono else kit.warm(im)
    im=ImageEnhance.Brightness(im).enhance(dark); im=kit.grain(im)
    d=ImageDraw.Draw(im); kit.wordmark(d)
    f=kit.F("head",72); n=len(kit.lines_of(d,big,f,W-140)); top=220
    kit.headline(im,64,top+n*72,big,72,maxw=W-140); d=ImageDraw.Draw(im)
    notes._para(d,66,top+n*72+64,small,kit.F("uim",36),(245,242,235),W-150,50)
    if cred: kit.credit(d,cred)
    im.save(out,quality=93)

photonote("berlin.jpg","s3.jpg","Más de la mitad de las noches de Madrid termina a las seis en *punto.*",
 "De las 1.066 noches de club que hemos contado en Madrid, 561 anuncian el cierre exactamente a las 6:00. Es la hora de Lula Club, Hangar48, Specka, Club Malasaña o berlinClub.\n"
 "Hace un año, en las mismas fechas, eran 663 de 1.019. La pared de las seis sigue ahí, aunque ahora más fiestas se despiden a las cinco y media.", dark=0.40, cred="berlinClub", mono=True)

photonote("bassement.jpg","s4.jpg","Cuando cierran las salas, en Madrid empieza otra *ciudad.*",
 "137 noches siguen hasta las 8:00 o más tarde, y 59 llegan a las 10:00. Laboratorio Octogon suma 24; Lasociaciøn, en Vallecas, 20, con cierres a las 12:00, a las 15:00 y una sesión hasta las seis de la tarde. También alargan X Private Club, con 15, The Bassement, con 5, y Mondo, Inklub y Entity Club, con 4 cada uno.\n"
 "Y 46 de esas 137 no dicen dónde son hasta el último momento: ubicación por anunciar.", dark=0.36, cred="The Bassement")

photonote("moog.jpg","s5.jpg","En Barcelona, una de cada tres noches ha terminado a las *tres.*",
 "406 de 1.304 anuncian el cierre a las 3:00 o antes. Las que más noches suman a esa hora son Noxe, Switch Bar, 303 Audiophile Bar y Garage 442. Los clubs se reparten entre las cinco, como City Hall y Moog, y las seis, como INPUT, Nitsa o Razzmatazz.\n"
 "A las 8:00 o más tarde, solo 8 noches en tres meses. Cinco, en sitios secretos o fuera de la ciudad.", dark=0.36, cred="Moog")

notes.note("s6.jpg", "Valencia cierra en dos turnos y Madrid no se va a *casa.*",
 "En Valencia, de 182 noches, 66 terminan a las 3:30, sobre todo en Resume y 33/45, y 46 a las 7:30, en Oven Club, Spook Club o Mogambo. Bilbao, con 20 noches en tres meses, se queda corto para sacar conclusiones.\n"
 "La lectura de casa: en Madrid la hora la pone la sala, y lo de después lo organiza otra gente, en otros sitios y a menudo sin dirección. Hace un año eran 110 noches hasta las 8:00. Ahora, 137.", seed=6, size=68, top=170)

notes.note("s7.jpg", "Cómo lo hemos *medido.*",
 "El 29/12 descargamos todas las fiestas que RA lista del 1/10 al 28/12 de 2026 en Madrid, Barcelona, Valencia y Bilbao (3.514 registros), y lo mismo de 2025 para comparar. Quitamos duplicados y canceladas.\n"
 "Noche de club es la que empieza entre las 20:00 y las 3:59 y dura menos de 24 horas: 2.572 noches. Tardeos, fiestas de día y festivales quedan fuera. Es la hora de cierre que anuncia el cartel, no la real.", seed=8, size=66, top=170)

notes.note("s8.jpg", "La letra *pequeña* de la música de club.", "Contexto, nombres y lo que no sale en el flyer. Síguenos en @su_btxt.", seed=99, size=110, top=430)
ims=[Image.open(f"s{i}.jpg").resize((270,338)) for i in range(1,9)]
p=Image.new("RGB",(270*4,338*2)); [p.paste(x,(270*(i%4),338*(i//4))) for i,x in enumerate(ims)]; p.save("preview.jpg",quality=88)
