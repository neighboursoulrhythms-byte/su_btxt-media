import sys; sys.path.insert(0,"/home/claude/media/engine")
from PIL import Image, ImageDraw
import kit, notes
from kit import W,H,F,shade,grain,warm,fit,wordmark,credit
I="img/"; CR="📸 @judithnaess"
def photo(src,out,line="",focus=(0.5,0.5)):
    im=shade(grain(warm(fit(src,(W,H),focus))),bottom=0.38,bk=0.85)
    d=ImageDraw.Draw(im); wordmark(d)
    if line:
        f=F("ui",42); y=H-130
        ls=[]
        for p in line.split("\n"): ls+=kit.lines_of(d,p,f,W-130)
        y-= len(ls)*56
        for ln in ls:
            d.text((58,y)," ".join(w for w,_ in ln),font=f,fill=(255,255,255)); y+=56
    credit(d,"Foto: @judithnaess")
    im.save(out,quality=93)
kit.t1(I+"16.jpg","s1.jpg","Vinilos a media tarde y house hasta el *amanecer.*",kicker="Málaga · Classic Malagueta",tagtxt="CLUB NUEVO",cred="Foto: @judithnaess",size=72,focus=(0.5,0.4))
photo(I+"00.jpg","s2.jpg","Estrenaron la coctelería con city pop japonés\ny jazz fusión. En vinilo, claro.")
photo(I+"06.jpg","s3.jpg","De noche manda el house, lo underground\ny la gente de aquí.",focus=(0.5,0.3))
photo(I+"14.jpg","s4.jpg","Y el domingo por la tarde, jazz en directo.")
notes.note("s5.jpg","Detrás hay alguien que sabe llenar una *pista.*",
 "Luis Félix Azuaga lleva la dirección artística. Es el fundador de Ágata y Wakana Reunion, y cocreador de La Cucaracha en Madrid.\n"
 "Esta noche Ágata estrena casa allí, después de seis ediciones agotadas en El Balneario de los Baños del Carmen. Con Andrea Vandall, Camps, Foreverness y La Vida de Jaime. Solo mayores de 21.",seed=4,size=72)
notes.note("s6.jpg","La letra *pequeña* de la música de club.","Contexto, nombres y lo que no sale en el flyer.\nSíguenos en @su_btxt.",seed=99,size=104,top=440)
ims=[Image.open(f"s{i}.jpg").resize((360,450)) for i in range(1,7)]
p=Image.new("RGB",(360*6,450)); [p.paste(x,(360*i,0)) for i,x in enumerate(ims)]; p.save("preview.jpg",quality=88)
