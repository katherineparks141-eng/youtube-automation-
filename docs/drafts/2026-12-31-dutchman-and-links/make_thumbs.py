"""Draft Flying Dutchman thumbnails. Put the painting next to this file as dix.jpg:
https://commons.wikimedia.org/wiki/File:The_Flying_Dutchman_by_Charles_Temple_Dix.jpg (public domain). Needs pillow, numpy."""
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src=Image.open('dix.jpg').convert('RGB')  # 2000x1230
F='/System/Library/Fonts/Supplemental/Arial Black.ttf'
GH=[([(392,95),(446,95),(450,138),(388,138)],200),([(379,146),(458,146),(463,224),(374,224)],215),
([(372,231),(466,231),(470,286),(368,286)],190),([(287,152),(357,150),(360,222),(276,222)],210),([(268,230),(356,230),(356,284),(262,284)],190),
([(476,170),(527,170),(532,222),(472,222)],200),([(474,230),(548,196),(546,284),(474,284)],175),
([(208,238),(283,160),(262,232),(234,276)],150),([(230,276),(266,290),(470,292),(562,276),(560,318),(540,334),(310,334),(262,318)],215)]
def make(out,crop,lines,strength=1.0):
    im=src.crop(crop).resize((1280,720),Image.LANCZOS)
    a=np.asarray(im).astype(float)/255
    L=a.mean(2); W=720
    blur=lambda x,r:np.asarray(Image.fromarray((np.clip(x,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)/255
    s=1280/(crop[2]-crop[0]); ox,oy=crop[0],crop[1]
    X,Y=np.meshgrid(np.arange(1280),np.arange(720))
    sx=X/s+ox; sy=Y/s+oy               # source coords
    # night version: cool, darker, more contrast
    n=np.clip((L-0.2)/0.75,0,1)**1.6
    sea=np.clip((sy-790)/110,0,1)
    k=(0.34+0.50*sea)[...,None]
    base=np.stack([n*0.42,n*0.72,n*0.90],2)*k+np.array([0.005,0.02,0.045])
    # near ship: dark parts stay as painted
    d=((sx-1470)/330)**2+((sy-620)/360)**2
    R=np.clip(1.7-d*1.35,0,1)
    dark=blur(np.clip((0.60-L)/0.16,0,1),0.8)*np.clip((875-sy)/60,0,1)
    sat=np.clip((blur(a[...,0],3)-blur(a[...,2],3))*9-1.1,0,1)*np.clip((870-sy)/40,0,1)
    al=(np.maximum(dark,sat)*R)[...,None]
    base=base*(1-al)+np.clip(a*1.25,0,1)*al
    g=((sx-850)/470)**2+((sy-470)/380)**2
    m=np.clip(1.4-g*1.1,0,1)*np.clip((810-sy)/80,0,1)*np.clip((1270-sx)/60,0,1)
    det=blur(np.clip(np.abs(L-blur(L,22))*13-0.10,0,1),1.0)
    halo=np.exp(-g*1.3)*np.clip((880-sy)/120,0,1)*np.clip((1420-sx)/260,0,1)
    base=base*(1-0.55*halo[...,None])
    P=Image.new('L',(1280,720),0);pd=ImageDraw.Draw(P)
    for poly,v in GH: pd.polygon([((px*2.2222-ox)*s,(py*2.2222-oy)*s) for px,py in poly],fill=v)
    sh=np.asarray(P.filter(ImageFilter.GaussianBlur(7))).astype(float)/255
    sh=sh*np.clip((770-sy)/170,0,1)**0.7
    rng=np.random.default_rng(3); nz=blur(rng.random(L.shape),5); nz=(nz-nz.mean())/nz.std(); nz2=blur(rng.random(L.shape),28); nz2=(nz2-nz2.mean())/nz2.std()
    tex=np.clip(0.50+(L-blur(L,30))*7+0.05*nz+0.11*nz2,0.12,1.0)
    fill=(sh*tex)[...,None]*np.array([1.0,0.30,0.12])
    m=m*(0.45+0.55*np.clip(sh*1.6,0,1))
    glow=np.stack([halo*0.50,halo*0.04,halo*0.03],2)
    lit=(m*det)[...,None]*np.array([1.0,0.66,0.30])*1.1
    o=1-(1-np.clip(base,0,1))*(1-np.clip(glow,0,1))*(1-np.clip(lit,0,1)*0.95)*(1-np.clip(fill,0,1)*0.9)
    im=Image.fromarray((np.clip(o,0,1)*255).astype('uint8'))
    dr=ImageDraw.Draw(im)
    for t,x,y,sz,c in lines:
        dr.text((x,y),t,font=ImageFont.truetype(F,sz),fill=c,stroke_width=9,stroke_fill=(6,10,18))
    im.save(out,quality=92); im.resize((168,94),Image.LANCZOS).save(out[:-4]+'_168.png')
Y=(255,214,92);Wh=(255,255,255)
c=(330,90,1850,945)
make('dutchman-thumb-A.jpg',c,[('13 SAW IT',44,536,148,Y)])
make('dutchman-thumb-B.jpg',c,[('THE LOG',44,440,118,Wh),('SAYS NO',44,565,118,Y)])
