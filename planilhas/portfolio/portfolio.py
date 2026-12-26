import sys
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
pdfmetrics.registerFont(TTFont("LS","/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LSB","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
VD=HexColor("#1E4D2B"); VC=HexColor("#E8F1EA"); CZ=HexColor("#555555")
W,H=A4; M=36
D="img/"
c=canvas.Canvas(sys.argv[1] if len(sys.argv)>1 else "Portfolio.pdf",pagesize=A4)
c.setTitle("Portfólio – João Lucas Lima de Souza")
pg=[0]
def foto(path,x,y,w,h):
    ir=ImageReader(D+path); iw,ih=ir.getSize()
    s=max(w/iw,h/ih); dw,dh=iw*s,ih*s
    c.saveState(); p=c.beginPath(); p.roundRect(x,y,w,h,6); c.clipPath(p,stroke=0)
    c.drawImage(ir,x+(w-dw)/2,y+(h-dh)/2,dw,dh); c.restoreState()
def topo(t,sub=None):
    c.setFillColor(VD); c.rect(0,H-70,W,70,fill=1,stroke=0)
    c.setFillColor(white); c.setFont("LSB",19); c.drawString(M,H-42,t)
    if sub: c.setFont("LS",10); c.drawString(M,H-59,sub)
def rodape():
    pg[0]+=1
    c.setFillColor(CZ); c.setFont("LS",8)
    c.drawString(M,20,"João Lucas Lima de Souza • Pecuária – Fazenda Santa Adriana II • Nova Mutum-MT")
    c.drawRightString(W-M,20,str(pg[0])); c.showPage()
def grade(itens):  # 4 fotos 2x2 com legenda
    gw=(W-2*M-14)/2; gh=300; y0=H-90
    for i,(f,leg) in enumerate(itens):
        col=i%2; lin=i//2
        x=M+col*(gw+14); y=y0-(lin+1)*(gh+40)+40
        foto(f,x,y,gw,gh)
        c.setFillColor(HexColor("#222222")); c.setFont("LS",9.5)
        c.drawString(x+2,y-14,leg)

# 1 CAPA
c.setFillColor(VD); c.rect(0,0,W,H,fill=1,stroke=0)
foto("12.jpg",0,H*0.42,W,H*0.58)
c.setFillColor(HexColor("#000000")); c.setFillAlpha(0.35); c.rect(0,H*0.42,W,H*0.58,fill=1,stroke=0); c.setFillAlpha(1)
c.setFillColor(white); c.setFont("LSB",34); c.drawString(M,H-110,"PORTFÓLIO")
c.setFont("LS",15); c.drawString(M,H-135,"Trabalho e resultados na pecuária")
foto("selfie.jpg",W-M-170,H*0.42-90,170,210)
c.setStrokeColor(white); c.setLineWidth(3); c.roundRect(W-M-170,H*0.42-90,170,210,6,stroke=1,fill=0)
c.setFont("LSB",22); c.drawString(M,H*0.42-50,"João Lucas Lima de Souza")
c.setFont("LS",12.5); c.drawString(M,H*0.42-72,"Gestão de Pecuária – Fazenda Santa Adriana II")
c.drawString(M,H*0.42-90,"Nova Mutum – MT")
c.setFont("LS",11)
txt=["Registro do dia a dia no campo: cuidado com o rebanho,",
     "pastagem, água, nutrição, reprodução (IATF), estrutura",
     "e controles organizados para a gestão da fazenda."]
for i,t in enumerate(txt): c.drawString(M,H*0.42-150-i*16,t)
c.setFont("LSB",11); c.drawString(M,70,"Dezembro / 2026")
pg[0]+=1; c.showPage()

# 2 NÚMEROS
topo("Resultados em números","Reprodução (IATF 2026/2027) e controles implantados")
def card(x,y,w,h,num,leg):
    c.setFillColor(VC); c.roundRect(x,y,w,h,8,fill=1,stroke=0)
    c.setFillColor(VD); c.setFont("LSB",26); c.drawCentredString(x+w/2,y+h-40,num)
    c.setFillColor(CZ); c.setFont("LS",9.5)
    for i,l in enumerate(leg.split("\n")): c.drawCentredString(x+w/2,y+h-58-i*12,l)
cw=(W-2*M-30)/4; y=H-190
for i,(n,l) in enumerate([("~3.000","cabeças no\nrebanho"),("366","vacas com\ndiagnóstico (DG)"),("70,8%","taxa de prenhez\nIATF"),("259","vacas prenhas\nconfirmadas")]):
    card(M+i*(cw+10),y,cw,95,n,l)
c.setFillColor(VD); c.setFont("LSB",13); c.drawString(M,y-35,"IATF por lote")
rows=[("Lote","Inseminadas","Prenhas","Vazias","Prenhez"),("1º + 2º","177","124","53","70,1%"),("3º","86","60","26","69,8%"),
      ("4º","103","75","28","72,8%"),("Total com DG","366","259","107","70,8%"),("2ª IA (19/12)","110","aguardando DG","–","–"),("Segunda chance (20/11)","208","aguardando DG","–","–")]
cx=[M,M+170,M+265,M+380,M+450]; yy=y-60
for r,row in enumerate(rows):
    if r==0: c.setFillColor(VD); c.rect(M,yy-5,W-2*M,18,fill=1,stroke=0); c.setFillColor(white); c.setFont("LSB",10)
    elif r==4: c.setFillColor(VC); c.rect(M,yy-5,W-2*M,18,fill=1,stroke=0); c.setFillColor(VD); c.setFont("LSB",10)
    else: c.setFillColor(HexColor("#222222")); c.setFont("LS",10)
    for j,v in enumerate(row): c.drawString(cx[j]+4,yy,v)
    yy-=20
c.setFillColor(VD); c.setFont("LSB",13); yy-=15; c.drawString(M,yy,"Controles que organizei na fazenda")
itens=["Planilha de controle de IATF (MCP, Cyclase, implantes e diagnóstico por lote)",
       "Relatórios de IATF em PDF para o proprietário",
       "Controle de farmácia veterinária (estoque, validade e pedido)",
       "Controle de almoxarifado e barracão",
       "Pedido de compras organizado por grupos (agropecuária, diversos, papelaria)",
       "Acompanhamento de pastos (VER PASTO) e lotes",
       "Guia de tratamento de diarreia em bezerros para a equipe",
       "Projeto de currais e novas estruturas"]
c.setFont("LS",10.5); c.setFillColor(HexColor("#222222"))
for t in itens:
    yy-=18; c.setFillColor(VD); c.circle(M+5,yy+3.5,2.5,fill=1,stroke=0); c.setFillColor(HexColor("#222222")); c.drawString(M+15,yy,t)
rodape()

# 3 PASTAGEM / ÁGUA / NUTRIÇÃO
topo("Pastagem, água e nutrição","Capim bem formado, água limpa e cocho abastecido")
grade([("12.jpg","Pastagem formada e vedada"),("capim225.jpg","Capim medido com 2,25 m"),
       ("10.jpg","Bebedouro limpo e abastecido"),("11.jpg","Lote no cocho – suplementação")])
rodape()

# 4 MANEJO / ESTRUTURA
topo("Manejo, rebanho e estrutura","Curral, lotes e projetos em andamento")
gw=(W-2*M-14)/2
foto("03.jpg",M,H-90-330,gw,330); c.setFillColor(HexColor("#222222")); c.setFont("LS",9.5); c.drawString(M+2,H-90-344,"Manejo de vacas e bezerros no curral")
foto("15.jpg",M+gw+14,H-90-330,gw,330); c.drawString(M+gw+16,H-90-344,"Nova estrutura em construção – \"os projetos não param\"")
foto("eucalipto.jpg",M,90,W-2*M,280); c.drawString(M+2,76,"Área de pastagem com eucalipto")
rodape()

# 5 e 6 SANIDADE
topo("Sanidade – casos atendidos (1)","Atendimento rápido no tronco e no campo")
grade([("13.jpg","Bicheira em membro – limpeza e tratamento"),("09.jpg","Corte em membro – acompanhamento"),
       ("04.jpg","Ferimento no focinho – atendimento no tronco"),("01.jpg","Ferida extensa em membro – curativo com spray")])
rodape()
topo("Sanidade – casos atendidos (2)","Casco, lesões e acidentes no pasto")
grade([("06.jpg","Lesão de casco – antes do tratamento"),("07.jpg","Casco tratado e protegido (animal 3637)"),
       ("08.jpg","Espinhos de ouriço retirados do bezerro"),("05.jpg","Avaliação de lesão no prepúcio")])
rodape()

# 7 ANTES E DEPOIS
topo("Antes e depois","Animais recuperados")
foto("16.jpg",M,H-90-520,gw,520); c.setFillColor(HexColor("#222222")); c.setFont("LS",9.5)
c.drawString(M+2,H-90-534,"Ferida na cabeça: antes (detalhe) e cicatrizada")
foto("02.jpg",M+gw+14,H-90-520,gw,520); c.drawString(M+gw+16,H-90-534,"Bezerro em recuperação de volta ao pasto")
c.setFillColor(VC); c.roundRect(M,60,W-2*M,110,8,fill=1,stroke=0)
c.setFillColor(VD); c.setFont("LSB",13); c.drawString(M+15,145,"Compromisso")
c.setFillColor(HexColor("#222222")); c.setFont("LS",10.5)
for i,t in enumerate(["Cuidar do rebanho todos os dias, com registro, controle e responsabilidade.",
                      "Tratamentos sempre alinhados com o veterinário da fazenda.",
                      "Organização para o proprietário acompanhar tudo com números."]):
    c.drawString(M+15,125-i*17,t)
rodape()
c.save()
