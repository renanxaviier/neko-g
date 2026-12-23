# Recorta uma folha de sprites de fundo verde (Gemini): tira o verde, separa os quadros, alinha pelos pés e reduz para pixel de jogo.
# uso: cut_green.py folha.jpg saida.png colunas linhas altura_px
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
src,out,C,R,H=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6])
a=np.asarray(Image.open(src).convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
fg=~((g>110)&(g-np.maximum(r,b)>45))
lab,n=nd.label(nd.binary_dilation(fg,iterations=6)); h,w=fg.shape
fr=[[np.zeros_like(fg) for _ in range(C)] for _ in range(R)]
sz=nd.sum(fg,lab,range(1,n+1)); 
for i,(cy,cx) in enumerate(nd.center_of_mass(fg,lab,range(1,n+1))):
    if sz[i]>150: fr[min(R-1,int(cy*R/h))][min(C-1,int(cx*C/w))]|=(lab==i+1)&fg
bx=[]
for row in fr:
    for m in row:
        y,x=np.where(m); bx.append((x.min(),y.min(),x.max()+1,y.max()+1))
print('caixas',bx)
base=max(b[3]-b[1] for b in bx[:C]); k=H/base
W=int(max(b[2]-b[0] for b in bx)*k)+6; HH=int(max(b[3]-b[1] for b in bx)*k)+4
sheet=Image.new('RGBA',(W*C,HH*R))
for i,bb in enumerate(bx):
    m=fr[i//C][i%C]; rgb=a.copy(); rgb[...,1]=np.minimum(g,np.maximum(r,b)+8)
    im=Image.fromarray(np.dstack([rgb,np.where(m,255,0)]).astype('uint8'),'RGBA').crop(bb)
    im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.BOX)
    q=np.asarray(im).copy(); q[...,3]=np.where(q[...,3]>127,255,0); im=Image.fromarray(q)
    # alinha pelo tronco (centro de massa) e pela linha dos pés
    cx=np.where(q[...,3])[1].mean(); x0=int(round(W/2-cx)); x0=max(0,min(W-im.width,x0))
    sheet.paste(im,(i%C*W+x0,(i//C+1)*HH-im.height-1))
sheet.save(out); print('folha',sheet.size,'quadro',W,HH)
