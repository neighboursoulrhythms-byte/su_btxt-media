"""su_btxt v3: foto manda. Titular Bricolage 800 en portada, interiores casi limpios con pie corto."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from human import photo, fade, wrap, W, H, CREAM, FD
import numpy as np
def F(k,s): return ImageFont.truetype(FD+{"head":"bric8.ttf","med":"it.ttf","semi":"itb.ttf"}[k],s)
def logo(d,col=(255,255,255)):
    d.text((60,56),"su_btxt",font=F("head",30),fill=col)
def shadow_text(im,xy,text,font,fill=(255,255,255),blur=6,alpha=150):
    sh=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((xy[0]+2,xy[1]+3),text,font=font,fill=(0,0,0,alpha))
    sh=sh.filter(ImageFilter.GaussianBlur(blur)); im.paste(sh,(0,0),sh); ImageDraw.Draw(im).text(xy,text,font=font,fill=fill)
def cover(src,out,title,kicker,credit,focus=(0.5,0.5),size=104):
    im=fade(photo(src,focus),0.45,0.82); d=ImageDraw.Draw(im); logo(d)
    f=F("head",size); lines=wrap(d,title,f,W-130); lh=int(size*0.98)
    y=H-130-len(lines)*lh
    d.text((62,y-52),kicker,font=F("semi",28),fill=(255,236,120))
    for ln in lines: d.text((58,y),ln,font=f,fill=(255,255,255)); y+=lh
    d.text((62,H-72),credit,font=F("med",19),fill=(205,200,190))
    im.save(out,quality=93)
def pic(src,out,line=None,credit="",focus=(0.5,0.5),size=40):
    im=photo(src,focus)
    if line: im=fade(im,0.7,0.7)
    d=ImageDraw.Draw(im); logo(d)
    if line:
        f=F("semi",size); ls=wrap(d,line,f,W-140); y=H-110-len(ls)*int(size*1.2)
        for ln in ls: shadow_text(im,(62,y),ln,f); y+=int(size*1.2)
    if credit: ImageDraw.Draw(im).text((62,H-72),credit,font=F("med",19),fill=(205,200,190))
    im.save(out,quality=93)
