"""Boca de la 'k' (c de ca/co/cu) con MENOS apertura que la vocal 'a' (pedido del usuario):
se quita una franja del interior de la boca y la mitad de abajo (dientes de abajo, labio, barbilla)
sube, con un perfil suave hacia las comisuras para que se vea natural."""
import sys
import numpy as np
from PIL import Image, ImageFilter
k=8
src=Image.open('plantilla/k-original.jpg').convert('RGB'); W0,H0=src.size
a=np.asarray(src.resize((W0*k,H0*k),Image.LANCZOS)).astype(float); H,W=a.shape[:2]
D=float(sys.argv[1]) if len(sys.argv)>1 else 13   # cuánto se cierra en el centro (px de la foto original)
y_corte=31*k                                         # dentro de la boca, debajo de los dientes de arriba
x0,x1=28*k,122*k                                     # comisuras
xs=np.arange(W)
prof=np.clip(np.sin(np.pi*(xs-x0)/(x1-x0)),0,1)**.6; prof[(xs<x0)|(xs>x1)]=0
out=a.copy(); ys=np.arange(H)
for x in range(W):
    d=D*k*prof[x]
    if d<1: continue
    sel=ys>=y_corte
    src_y=np.clip(ys[sel]+d,0,H-1)
    out[sel,x]=a[src_y.astype(int),x]
# suavizar la unión: mezcla vertical alrededor de la línea de corte (solo dentro de la boca)
r=Image.fromarray(out.clip(0,255).astype(np.uint8))
suave=np.asarray(r.filter(ImageFilter.GaussianBlur(3*k))).astype(float)
yy=np.arange(H)[:,None,None]
w=np.exp(-((yy-y_corte)/(3.5*k))**2)*prof[None,:,None]
out=out*(1-w)+suave*w
r=Image.fromarray(out.clip(0,255).astype(np.uint8)).filter(ImageFilter.SMOOTH)
r=r.resize((W0,H0),Image.LANCZOS)
# recorte para que la boca quede centrada y llene el cuadro (quita la barbilla repetida)
r=r.crop((0,0,W0,H0-int(D*.7)))
r.save('bocas/k.jpg',quality=95)
print('listo',r.size)
