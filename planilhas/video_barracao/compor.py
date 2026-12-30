# Junta os quadros 3D com títulos, etiquetas e trilha -> MP4 vertical 720x1280
import json, os, sys, glob, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Q=sys.argv[1]; OUT=sys.argv[2]; MUS=sys.argv[3]
W,H=720,1280; FPS=24
A=json.load(open(os.path.join(Q,"ancoras.json"))); N=len(A)
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"; FR="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
def f(sz,b=True): return ImageFont.truetype(FB if b else FR,sz)
VERDE=(22,74,45); VERDE2=(34,110,62); BRANCO=(255,255,255); ESCURO=(30,30,30)
def fade(fr,a,b,ramp=10):
    if fr<a or fr>b: return 0.0
    return max(0,min(1,(fr-a)/ramp,(b-fr)/ramp))
def ctext(d,y,txt,font,fill,shadow=True,x=None):
    w=d.textlength(txt,font=font); xx=(W-w)/2 if x is None else x
    if shadow: d.text((xx+2,y+2),txt,font=font,fill=(0,0,0,int(fill[3]*0.55)))
    d.text((xx,y),txt,font=font,fill=fill)
def logo(d,cx,cy,r,al):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(*VERDE,int(235*al)),outline=(255,255,255,int(255*al)),width=3)
    ctext(d,cy-r*0.42,"SA",f(int(r*0.8)),(255,255,255,int(255*al)),False,x=cx-d.textlength("SA",font=f(int(r*0.8)))/2)
def marca(d,al=1.0):
    logo(d,W/2-118,74,30,al)
    d.text((W/2-78,50),"FAZENDA",font=f(20),fill=(255,255,255,int(255*al)))
    d.text((W/2-78,70),"SANTA ADRIANA II",font=f(26),fill=(255,255,255,int(255*al)))
def painel(d,al):
    if al<=0: return
    x0,y0,x1,y1=40,1040,W-40,1150
    d.rounded_rectangle((x0,y0,x1,y1),18,fill=(*VERDE,int(205*al)))
    ctext(d,y0+14,"BARRACÃO DE INSUMOS – RAÇÃO E SAL MINERAL",f(24),(255,255,255,int(255*al)),False)
    ctext(d,y0+48,"4 boxes de insumos + oficina  ·  35 m x 15 m",f(22,False),(235,235,235,int(255*al)),False)
    ctext(d,y0+78,"NOVA MUTUM – MT",f(22),(255,214,90,int(255*al)),False)
def etiqueta(d,px,py,linhas,al,dx=0,dy=-90,cor=BRANCO):
    if al<=0: return
    fonts=[f(22)]+[f(19,False)]*(len(linhas)-1)
    w=max(d.textlength(t,font=fo) for t,fo in zip(linhas,fonts))+28; h=14+sum(fo.size+6 for fo in fonts)+4
    bx=min(max(px+dx-w/2,12),W-w-12); by=py+dy-h
    d.line((px,py,bx+w/2,by+h),fill=(255,255,255,int(255*al)),width=3)
    d.ellipse((px-6,py-6,px+6,py+6),fill=(255,214,90,int(255*al)),outline=(0,0,0,int(120*al)))
    d.rounded_rectangle((bx,by,bx+w,by+h),10,fill=(*cor,int(240*al)),outline=(*VERDE,int(255*al)),width=2)
    yy=by+9
    for t,fo in zip(linhas,fonts):
        d.text((bx+14,yy),t,font=fo,fill=((*VERDE,int(255*al)) if fo is fonts[0] else (40,40,40,int(255*al)))); yy+=fo.size+6
def cota(d,a,b,txt,al):
    if al<=0: return
    (x1,y1),(x2,y2)=a,b
    d.line((x1,y1,x2,y2),fill=(255,214,90,int(255*al)),width=4)
    for (x,y) in (a,b): d.ellipse((x-6,y-6,x+6,y+6),fill=(255,214,90,int(255*al)))
    mx,my=(x1+x2)/2,(y1+y2)/2; fo=f(26); w=d.textlength(txt,font=fo)
    d.rounded_rectangle((mx-w/2-10,my-20,mx+w/2+10,my+18),8,fill=(0,0,0,int(170*al)))
    d.text((mx-w/2,my-15),txt,font=fo,fill=(255,214,90,int(255*al)))
INFO={"box1":["BOX 01 · MILHO","65 big bags de 700 kg","≈ 45,5 toneladas"],
      "box2":["BOX 02 · FARELO DE SOJA","20 big bags de 400 kg","≈ 8,2 toneladas"],
      "box3":["BOX 03 · NÚCLEO, SAL E UREIA","107 núcleo · 118 sal · 35 ureia","≈ 7,4 toneladas"],
      "box4":["BOX 04 · SAL MINERAL","325 sacos de 30 kg","≈ 9,8 toneladas"],
      "oficina":["OFICINA E FERRAMENTAS","box fechado"]}
def P(fr,k): x,y,z=A[fr][k]; return x*W,y*H,z
os.makedirs(os.path.join(Q,"comp"),exist_ok=True)
TEST=[int(x) for x in sys.argv[4].split(",")] if len(sys.argv)>4 else None
for fr in (TEST or range(N)):
    src=os.path.join(Q,"q_%04d.png"%fr)
    if TEST and not os.path.exists(src): src=os.path.join(Q,"q_0000.png")
    im=Image.open(src).convert("RGB").resize((W,H),Image.LANCZOS)
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    # escurece topo para a marca
    grad=Image.new("L",(1,H)); [grad.putpixel((0,y),int(max(0,150*(1-y/260)))) for y in range(H)]
    ov.paste((0,0,0),(0,0),grad.resize((W,H)))
    d=ImageDraw.Draw(ov)
    fim=fade(fr,800,N+20,30)
    marca(d,1-fim)
    # abertura
    a=fade(fr,-20,150,18)
    if a>0:
        d.rounded_rectangle((40,285,W-40,515),24,fill=(*VERDE,int(190*a)))
        d.rounded_rectangle((170,915,W-170,980),18,fill=(*VERDE,int(190*a)))
        ctext(d,300,"PROJETO",f(34,False),(255,255,255,int(255*a)))
        ctext(d,345,"BARRACÃO DE INSUMOS",f(54),(255,255,255,int(255*a)))
        ctext(d,410,"RAÇÃO E SAL MINERAL",f(44),(255,214,90,int(255*a)))
        ctext(d,470,"PARA GADO A PASTO",f(28,False),(255,255,255,int(255*a)))
        ctext(d,930,"NOVA MUTUM – MT",f(36),(255,255,255,int(255*a)))
    painel(d,fade(fr,140,795,15))
    # vista de cima: nomes dos boxes e medidas
    t=fade(fr,415,535,12)
    if t>0:
        for k,(dx,dy) in {"oficina":(170,30),"box1":(170,30),"box2":(170,30),"box3":(170,30),"box4":(170,30)}.items():
            x,y,z=P(fr,k); etiqueta(d,x,y,[INFO[k][0]],t,dx=dx+60,dy=dy)
        cota(d,P(fr,"m7a")[:2],P(fr,"m7b")[:2],"7 m",t); cota(d,P(fr,"m15a")[:2],P(fr,"m15b")[:2],"15 m",t)
    # passeio pela frente: ficha de cada box
    if 575<=fr<=770:
        k=min(("box1","box2","box3","box4"),key=lambda k:abs(A[fr][k][0]-0.5))
        x,y,z=P(fr,k)
        al=max(0,1-abs(x/W-0.5)/0.3)*fade(fr,575,770,10)
        if z>0 and al>0: etiqueta(d,x,y-40,INFO[k],min(1,al*1.8),dy=-60)
    # final
    if fim>0:
        ov2=Image.new("RGBA",(W,H),(*VERDE,int(235*fim))); ov=Image.alpha_composite(ov,ov2); d=ImageDraw.Draw(ov)
        logo(d,W/2,430,70,fim)
        ctext(d,530,"FAZENDA SANTA ADRIANA II",f(40),(255,255,255,int(255*fim)))
        ctext(d,600,"PROJETO",f(30,False),(255,255,255,int(255*fim)))
        ctext(d,640,"BARRACÃO DE INSUMOS",f(46),(255,255,255,int(255*fim)))
        ctext(d,700,"RAÇÃO E SAL MINERAL",f(38),(255,214,90,int(255*fim)))
        ctext(d,800,"NOVA MUTUM – MT",f(32),(255,255,255,int(255*fim)))
    im=Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB")
    im.save(os.path.join(Q,"comp","c_%04d.jpg"%fr),quality=92)
if TEST: sys.exit()
subprocess.run(["ffmpeg","-v","error","-y","-framerate",str(FPS),"-i",os.path.join(Q,"comp","c_%04d.jpg"),"-i",MUS,
    "-c:v","libx264","-preset","slow","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT],check=True)
print("ok",OUT)
