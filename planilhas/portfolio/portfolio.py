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
    inteira=path in ("n1.jpg","n9.jpg","pneu.jpg","parto.jpg")
    s=(min if inteira else max)(w/iw,h/ih); dw,dh=iw*s,ih*s
    c.saveState(); p=c.beginPath(); p.roundRect(x,y,w,h,6); c.clipPath(p,stroke=0)
    if inteira: c.setFillColor(HexColor("#2B2B2B")); c.rect(x,y,w,h,fill=1,stroke=0)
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
       "Controle de qualidade da dieta e do suplemento",
       "Projeto de currais e novas estruturas"]
c.setFont("LS",10.5); c.setFillColor(HexColor("#222222"))
for t in itens:
    yy-=18; c.setFillColor(VD); c.circle(M+5,yy+3.5,2.5,fill=1,stroke=0); c.setFillColor(HexColor("#222222")); c.drawString(M+15,yy,t)
rodape()


# IATF
topo("Reprodução – IATF","Do protocolo ao diagnóstico, com controle por lote")
gw=(W-2*M-14)/2
foto("n8.jpg",M,H-90-560,gw,560); c.setFillColor(HexColor("#222222")); c.setFont("LS",9.5); c.drawString(M+2,H-90-574,"Iniciando mais uma IATF – implantes e materiais")
foto("n6.jpg",M+gw+14,H-90-560,gw,560); c.drawString(M+gw+16,H-90-574,"Trabalho no tronco durante o manejo reprodutivo")
c.setFillColor(VC); c.roundRect(M,50,W-2*M,95,8,fill=1,stroke=0)
c.setFillColor(VD); c.setFont("LSB",12); c.drawString(M+15,122,"Resultado da estação 2026/2027")
c.setFillColor(HexColor("#222222")); c.setFont("LS",10.5)
c.drawString(M+15,102,"366 vacas com diagnóstico • 259 prenhas • 70,8% de prenhez")
c.drawString(M+15,84,"Mais 318 vacas aguardando diagnóstico (2ª IA 19/12 e segunda chance 20/11)")
c.drawString(M+15,66,"Todos os lotes controlados em planilha: implante, MCP, Cyclase, Gonadiol e DG")
rodape()

# 3 PASTAGEM / ÁGUA / NUTRIÇÃO
topo("Pastagem, água e nutrição","Capim bem formado, água limpa e cocho abastecido")
grade([("12.jpg","Pastagem formada e vedada"),("capim225.jpg","Capim medido com 2,25 m"),
       ("10.jpg","Bebedouro limpo e abastecido"),("11.jpg","Lote no cocho – suplementação")])
rodape()


# NUTRIÇÃO / CONFINAMENTO
topo("Nutrição e confinamento","Qualidade da dieta, mistura e trato")
grade([("n9.jpg","Dieta: pouca mistura x bem homogeneizada"),("n1.jpg","Suplemento: correto x empedrado"),
       ("n7.jpg","Lote no curral de confinamento"),("vf2.jpg","Trato no cocho com vagão forrageiro (vídeo)")])
rodape()


# SILAGEM
topo("Silagem","Reserva de alimento para o rebanho")
foto("s1.jpg",M,H-90-300,W-2*M,295); c.setFillColor(HexColor("#222222")); c.setFont("LS",9.5); c.drawString(M+2,H-90-314,"Compactação do silo com tratores e rolo")
foto("s2.jpg",M,H-90-640,W-2*M,295); c.drawString(M+2,H-90-654,"Silos de superfície cobertos com lona")
rodape()

# 4 MANEJO / ESTRUTURA
topo("Manejo, rebanho e estrutura","Curral, lotes e projetos em andamento")
gw=(W-2*M-14)/2
foto("03.jpg",M,H-90-330,gw,330); c.setFillColor(HexColor("#222222")); c.setFont("LS",9.5); c.drawString(M+2,H-90-344,"Manejo de vacas e bezerros no curral")
foto("15.jpg",M+gw+14,H-90-330,gw,330); c.drawString(M+gw+16,H-90-344,"Nova estrutura em construção – \"os projetos não param\"")
foto("eucalipto.jpg",M,90,W-2*M,280); c.drawString(M+2,76,"Área de pastagem com eucalipto")
rodape()


# MÁQUINAS / ESCRITÓRIO
topo("Máquinas, operação e escritório","Do campo ao computador")
grade([("n2.jpg","Operação de pá carregadeira"),("n4.jpg","Trator com concha – transporte de postes"),
       ("n5.jpg","Trator de grande porte em operação"),("n3.jpg","Escritório – planilhas de controle no Excel")])
rodape()

# VÍDEOS
VID={'vf1': '1iPuqyQddc4bmhmHQfKe8SDNxuqHPlCv1', 'vf2': '1tqvyotUVbvDCd554oZMpwErtnbutUoaW', 'vf3': '1CmkD9QGhlgxKhEPUlO9LTpxMFN407hnt', 'vf4': '1529SA4GDHW1LIMqNYwjyB7A5mCL76Jw6', 'vf5': '1F8gy-SBC3atw2Yqg-HAtSrJ6G9HtDZYW', 'vf6': '1uyxoNjvAmr_UP9RA-IFt2BLwlTS8I2BZ', 'vf7': '1BshIn_HV_qnngGJf9wEKNu73oVlHIFYo', 'wf10': '1co99__W_CjBdwg2hqxprbRQkolkNbODx', 'wf1': '1DSGBcp4y-nuI8fPdPusVYWopOTrX_6bh', 'wf2': '1xsI9L2LBLgLlNzQOhhYdcM-xkCCIkp5x', 'wf3': '1oIA0Xl4uaM7ofnAwE_4yOVmlXrFCKYND', 'wf4': '1f822zTIcgfk2oBnCAiKpPlR9_Gy2OfV5', 'wf5': '1_1hFDy9FPtGJvUJN_t61DoCcZbx_XXrX', 'wf6': '16CW0tGxxhQg38-FuRg-B96goMjn4VBaB', 'wf7': '1gDB6np4IC7WeSCnV4iKOqhQJ17o2ayXb', 'wf8': '1RdvzBMohOrcT4WIVprJfwc9eBKcRUuAF', 'wf9': '1yaUfpJArLKJkgERuh62rbFW2elV_u6JZ', 'wf11': '13zO_8HOEiPpc7z93z3xcsyWUyXaiPhah'}
PASTA='https://drive.google.com/drive/folders/10zNDWrhylgD9miM68enzNktsyEHZjAa3'
def pagina_videos(titulo,sub,vids,prop=1.7):
    topo(titulo,sub)
    vw=(W-2*M-3*10)/4; vh=vw*prop
    for i,(f,leg,dur) in enumerate(vids):
        col=i%4; lin=i//4
        x=M+col*(vw+10); y=H-95-(lin+1)*(vh+40)+40
        foto(f,x,y,vw,vh)
        c.setFillColor(white); c.setFillAlpha(0.85); c.circle(x+vw/2,y+vh/2,16,fill=1,stroke=0); c.setFillAlpha(1)
        c.setFillColor(VD); p=c.beginPath(); p.moveTo(x+vw/2-5,y+vh/2-8); p.lineTo(x+vw/2-5,y+vh/2+8); p.lineTo(x+vw/2+9,y+vh/2); p.close(); c.drawPath(p,fill=1,stroke=0)
        c.setFillColor(HexColor("#222222")); c.setFont("LS",8.5); c.drawString(x+1,y-12,leg)
        c.setFillColor(CZ); c.setFont("LS",8); c.drawString(x+1,y-23,"Vídeo • "+dur+" • toque para abrir")
        url="https://drive.google.com/file/d/%s/view"%VID[f[:-4]]
        c.linkURL(url,(x,y-26,x+vw,y+vh),relative=0)
    c.setFillColor(VC); c.roundRect(M,45,W-2*M,34,6,fill=1,stroke=0)
    c.setFillColor(VD); c.setFont("LSB",10); c.drawString(M+12,58,"Toque em qualquer vídeo para assistir. Todos os vídeos:")
    c.setFillColor(HexColor("#1155CC")); c.setFont("LS",10); c.drawString(M+305,58,"abrir a pasta no Drive")
    c.linkURL(PASTA,(M+300,50,W-M,74),relative=0)
    rodape()
pagina_videos("Vídeos do dia a dia","Toque no vídeo para assistir",[
    ("vf1.jpg","Confinamento ao entardecer","28 s"),("vf2.jpg","Trato com vagão no cocho","20 s"),
    ("vf3.jpg","Conferência da ração","12 s"),("vf4.jpg","Rotina na fazenda","34 s"),
    ("vf5.jpg","Manejo de boi no curral","23 s"),("vf6.jpg","Operação de pá carregadeira","18 s"),
    ("vf7.jpg","Equipe de máquinas no campo","40 s"),("wf10.jpg","Exame da tropa (cavalos)","59 s")])
pagina_videos("Vídeos – máquinas e lavoura","Experiência com trator, plantio, colheita e pá carregadeira",[
    ("wf1.jpg","Operação de trator","34 s"),("wf2.jpg","Plantio com piloto automático","34 s"),
    ("wf3.jpg","Trabalho noturno na lavoura","24 s"),("wf4.jpg","Plantio noturno","36 s"),
    ("wf5.jpg","Pá carregadeira no campo","42 s"),("wf6.jpg","Pá carregadeira – aterro","46 s"),
    ("wf7.jpg","Operação de máquina","20 s"),("wf8.jpg","Colheita – descarga de grãos","20 s"),
    ("wf9.jpg","Na cabine durante a safra","22 s"),("wf11.jpg","Rotina na fazenda","26 s")],prop=1.45)

# 5 e 6 SANIDADE
topo("Sanidade – casos atendidos (1)","Atendimento rápido no tronco e no campo")
grade([("13.jpg","Bicheira em membro – limpeza e tratamento"),("09.jpg","Corte em membro – acompanhamento"),
       ("04.jpg","Ferimento no focinho – atendimento no tronco"),("01.jpg","Ferida extensa em membro – curativo com spray")])
rodape()
topo("Sanidade – casos atendidos (2)","Casco, lesões e acidentes no pasto")
grade([("06.jpg","Lesão de casco – antes do tratamento"),("07.jpg","Casco tratado e protegido (animal 3637)"),
       ("08.jpg","Espinhos de ouriço retirados do bezerro"),("05.jpg","Avaliação de lesão no prepúcio")])
rodape()


# CASOS DE CAMPO
topo("Casos de campo","Acompanhamento até o fim")
gw=(W-2*M-14)/2
foto("pneu.jpg",M,H-90-560,gw,560); c.setFillColor(HexColor("#222222")); c.setFont("LS",9.5)
c.drawString(M+2,H-90-574,"Animal recuperado de doença respiratória")
foto("parto.jpg",M+gw+14,H-90-560,gw,560); c.drawString(M+gw+16,H-90-574,"Parto difícil atendido no tronco – vaca salva")
c.setFillColor(VC); c.roundRect(M,60,W-2*M,85,8,fill=1,stroke=0)
c.setFillColor(HexColor("#222222")); c.setFont("LS",10.5)
for i,t in enumerate(["Cada caso é acompanhado de perto: tratamento indicado pelo veterinário,",
                      "cuidado diário e registro até a recuperação do animal."]):
    c.drawString(M+15,118-i*18,t)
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
