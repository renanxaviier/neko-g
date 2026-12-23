# Prévia em GIF: parada (1,6 s) e depois correndo sobre o fundo. uso: preview_run.py folha.png fundo.(jpg|png) saida.gif [ordem da corrida]
import sys
from PIL import Image, ImageDraw
s=Image.open(sys.argv[1]).convert('RGBA'); bg=Image.open(sys.argv[2]).convert('RGB'); O=[int(c) for c in (sys.argv[4] if len(sys.argv)>4 else '0123')]
W,H=480,270; FW,FH=s.width//4,s.height//2
bg=bg.resize((round(bg.width*H/bg.height),H),Image.BOX); fr=[]
for t in range(100):
    im=Image.new('RGB',(W,H)); run=max(0,t-32); o=int(run*1.2)%bg.width
    for x in (-o,bg.width-o): im.paste(bg,(x,0))
    d=ImageDraw.Draw(im); d.rectangle((0,236,W,H),fill=(20,15,38)); d.line((0,236,W,236),fill=(54,231,255),width=2)
    for x in range(-(run*7)%60-60,W,60): d.line((x,242,x+24,242),fill=(42,31,85),width=2)
    f=s.crop(((t//8%4)*FW,0,(t//8%4+1)*FW,FH)) if t<32 else s.crop((O[run//2%len(O)]*FW,FH,(O[run//2%len(O)]+1)*FW,2*FH))
    im.paste(f,(190,236-FH+1),f); fr.append(im.resize((W*2,H*2),0))
fr[0].save(sys.argv[3],save_all=True,append_images=fr[1:],duration=50,loop=0)
fr[50].save('/tmp/pv.png')
