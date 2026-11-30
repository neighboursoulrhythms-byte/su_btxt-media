"""Meme en vídeo 1080x1920: franja blanca con texto arriba + clip debajo"""
import subprocess, sys
from PIL import Image, ImageDraw
import numpy as np
sys.path.insert(0,'/home/claude/reels')
from kit import F, lines_of, wordmark, BLACK, WHITE
SW,SH=1080,1920
def vmeme(src, out, text, start=3, dur=9):
    im=Image.new("RGBA",(SW,SH),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=F("post",54); ls=[]
    for para in text.split("\n"):
        ls+=[" ".join(w for w,_ in l) for l in lines_of(d,para,f,SW-130)]
    band=110+len(ls)*70+50
    d.rectangle((0,0,SW,band),fill=WHITE)
    y=110
    for ln in ls: d.text((62,y),ln,font=f,fill=BLACK); y+=70
    wordmark(d,SW-200,SH-110,WHITE,36)
    im.save('/tmp/ov.png')
    vh=SH-band
    cmd=['ffmpeg','-loglevel','error','-y','-ss',str(start),'-t',str(dur),'-i',src,'-i','/tmp/ov.png',
     '-filter_complex',f"[0:v]scale={SW}:{vh}:force_original_aspect_ratio=increase,crop={SW}:{vh},setsar=1,fps=30[v];color=c=black:s={SW}x{SH}:d={dur}:r=30[bg];[bg][v]overlay=0:{band}[b];[b][1:v]overlay=0:0,format=yuv420p",
     '-an','-c:v','libx264','-preset','veryfast','-crf','21','-movflags','+faststart',out]
    subprocess.run(cmd,check=True)
