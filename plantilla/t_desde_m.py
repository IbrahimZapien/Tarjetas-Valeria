"""Boca de la 't' construida desde la foto de la 'm' (piel y labios parejos):
se separan los labios, se ponen los dientes de arriba (de la foto original de la 't')
mordiendo una lengua redondeada."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
S='datos/vistas'
k=8
M=Image.open('bocas/m.jpg').convert('RGB'); W0,H0=M.size
m=np.asarray(M.resize((W0*k,H0*k),Image.LANCZOS)).astype(float); H,W=m.shape[:2]
x0,x1=15*k,117*k                       # comisuras
def seam(x):                          # línea entre labios (medida en la foto)
    return np.interp(x,[0,20*k,40*k,66*k,90*k,110*k,W],[39*k,39*k,41*k,43.5*k,42*k,43*k,43*k])
G=22*k                                 # cuánto se abre la boca en el centro
xs=np.arange(W)
prof=np.clip(np.sin(np.pi*(xs-x0)/(x1-x0)),0,1)**.7
prof[(xs<x0)|(xs>x1)]=0
abre=G*prof                            # apertura por columna
out=m.copy()
ys=np.arange(H)
for x in range(W):
    s=seam(x); a=abre[x]
    if a<1: continue
    # la parte de abajo (labio inferior y barbilla) baja 'a' píxeles
    src=ys-a
    sel=ys>=s+a
    out[sel,x]=m[np.clip(src[sel].astype(int),0,H-1),x]
    # hueco de la boca (interior oscuro)
    gap=(ys>=s)&(ys<s+a)
    out[gap,x]=[92,26,30]
img=Image.fromarray(out.clip(0,255).astype(np.uint8)).convert('RGBA')
cx=66*k; ys0=seam(cx)
# sombra del interior más oscura arriba
sh=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
d.rectangle((x0,ys0-2*k,x1,ys0+4*k),fill=(50,10,15,140))
mask_gap=Image.new('L',img.size,0); md=ImageDraw.Draw(mask_gap)
for x in range(0,W,2):
    if abre[x]>=1: md.line((x,seam(x),x,seam(x)+abre[x]),fill=255,width=2)
img.paste(Image.alpha_composite(img,sh.filter(ImageFilter.GaussianBlur(2*k))),(0,0),mask_gap)
# DIENTES de arriba (de la foto original de la t)
T=Image.open('plantilla/t-original.jpg').convert('RGB')
dientes=T.crop((48,17,102,27)).resize((60*k,14*k),Image.LANCZOS)
dm=Image.new('L',dientes.size,0); ImageDraw.Draw(dm).rounded_rectangle((2*k,0,58*k,14*k),radius=5*k,fill=255)
dm=dm.filter(ImageFilter.GaussianBlur(1.5*k))
ty=int(ys0)-1*k
img.paste(dientes,(cx-30*k,ty),dm.filter(ImageFilter.GaussianBlur(.8*k)))
yb=ty+13*k                               # borde de los dientes
# LENGUA redondeada: sale debajo de los dientes y se apoya sobre el labio de abajo
lx0,lx1,ly0,ly1=cx-24*k,cx+24*k,yb-14*k,yb+17*k
yy,xx=np.mgrid[0:H,0:W]
r=((xx-(lx0+lx1)/2)/((lx1-lx0)/2))**2+((yy-(ly0+ly1)/2)/((ly1-ly0)/2))**2
claro=np.array([246,146,128.]); base=np.array([232,108,98.]); oscuro=np.array([190,72,72.])
t=np.clip(r,0,1)[...,None]
col=claro*(1-t)+base*t
abajo=np.clip((yy-(ly0+ly1)/2)/((ly1-ly0)/2),0,1)[...,None]
col=col*(1-abajo*.4)+oscuro*abajo*.4
al=np.clip((1-r)*9,0,1)*np.clip((yy-(yb-2*k))/(1.5*k),0,1)*255
lengua=Image.fromarray(np.dstack([col,al]).astype(np.uint8),'RGBA').filter(ImageFilter.GaussianBlur(.6*k))
img.alpha_composite(lengua)
fx=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(fx)
d.ellipse((cx-12*k,yb+5*k,cx+4*k,yb+8*k),fill=(255,205,195,70))                 # brillo
d.ellipse((cx-25*k,yb-2*k,cx+25*k,yb+4*k),fill=(160,50,55,90))                   # presión bajo los dientes
d.arc((lx0,ly0,lx1,ly1),20,160,fill=(160,60,62,140),width=int(1*k))               # orilla de la lengua
img.alpha_composite(fx.filter(ImageFilter.GaussianBlur(1*k)))
img.paste(dientes.crop((0,8*k,60*k,14*k)),(cx-30*k,ty+8*k),dm.crop((0,8*k,60*k,14*k)).filter(ImageFilter.GaussianBlur(.6*k)))
res=img.convert('RGB').resize((W0,H0),Image.LANCZOS).crop((8,8,124,88)).resize((232,160),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.5,percent=90,threshold=2))  # acercar: que la boca llene el cuadro
res.save(S+'/t-nueva.jpg',quality=95)
res.resize((res.size[0]*3,res.size[1]*3),Image.LANCZOS).save(S+'/t-nueva-grande.png')
