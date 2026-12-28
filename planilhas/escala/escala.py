import sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.lib.units import cm
pdfmetrics.registerFont(TTFont("LS","/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LSB","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("LS",normal="LS",bold="LSB",italic="LS",boldItalic="LSB")
AZ=HexColor("#1F4E78"); CL=HexColor("#DDEBF7"); VD=HexColor("#E2EFDA"); AM=HexColor("#FFF2CC"); CZ=HexColor("#F2F2F2")
H=ParagraphStyle("H",fontName="LSB",fontSize=11.5,textColor=white,backColor=AZ,borderPadding=(3,6,3,6),spaceBefore=8,spaceAfter=6,leading=14)
T=ParagraphStyle("T",fontName="LSB",fontSize=17,textColor=AZ,leading=21)
N=ParagraphStyle("N",fontName="LS",fontSize=10,leading=13.5)
S=ParagraphStyle("S",fontName="LS",fontSize=8,leading=10.5,textColor=HexColor("#555555"))
B=ParagraphStyle("B",parent=N,leftIndent=12,bulletIndent=2)
C=ParagraphStyle("C",parent=N,alignment=1,fontSize=9.5,leading=12)
def p(t,st=N): return Paragraph(t,st)
def bl(items): return [Paragraph(i,B,bulletText="•") for i in items]
CELL=ParagraphStyle("CELL",fontName="LS",fontSize=9.2,leading=11.5)
def tab(data,cw,head=True,extra=()):
    data=[[Paragraph(x,CELL) if isinstance(x,str) and ("<" in x or len(x)>24) else x for x in row] for row in data]
    t=Table(data,colWidths=cw,repeatRows=1 if head else 0)
    st=[("FONT",(0,0),(-1,-1),"LS",9.5),("GRID",(0,0),(-1,-1),0.5,HexColor("#BFBFBF")),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]
    if head: st+=[("BACKGROUND",(0,0),(-1,0),CL),("FONT",(0,0),(-1,0),"LSB",9.5)]
    t.setStyle(TableStyle(st+list(extra))); return t
def rodape(c,d):
    c.saveState(); c.setFont("LS",7.5); c.setFillColor(HexColor("#666666"))
    c.drawString(1.5*cm,1*cm,"Fazenda Santa Adriana II – Pecuária • Escala dos vaqueiros – nova jornada (EC 141/2026) • 28/12/2026")
    c.drawRightString(A4[0]-1.5*cm,1*cm,"Página %d"%d.page); c.restoreState()

el=[p("Escala dos Vaqueiros – Nova Jornada de Trabalho",T),
    p("Fazenda Santa Adriana II • Equipe de 4 vaqueiros • almoço de 2 horas • Emenda Constitucional 141/2026 (fim da escala 6x1)",S),Spacer(1,6)]

el.append(p("1. O QUE MUDOU NA LEI",H))
el.append(tab([["Ponto","Como era","Como ficou"],
 ["Jornada semanal","44 horas","<b>42 horas</b> desde 16/12/2026<br/><b>40 horas</b> a partir de 16/12/2027"],
 ["Folgas por semana","1 folga (6x1)","<b>2 folgas remuneradas</b> (5x2), uma de preferência no domingo"],
 ["Domingo na pecuária","Revezamento","Revezamento continua: <b>pelo menos 1 domingo de folga a cada 4 semanas</b> e <b>no máximo 6 dias seguidos</b> de trabalho"],
 ["Salário","–","<b>Não pode ser reduzido</b> por causa da mudança"],
 ["Hora extra","Adicional de 50%","Continua 50%. O que passar de 42h (e de 40h em 2027) é hora extra"],
 ["Valor da hora (divisor)","220","<b>210</b> agora • <b>200</b> a partir de 12/2027 (a hora fica mais cara)"],
 ["Noturno (pecuária)","20h às 4h, +25%","Não mudou"],
 ["Folga trabalhada","–","Domingo/folga trabalhado sem outra folga no lugar: <b>pagar em dobro</b>"]],
 [3.6*cm,3.2*cm,10.4*cm]))
el.append(Spacer(1,4))
el.append(p("<b>Importante:</b> a lei vale para o trabalhador rural igual ao da cidade – a pecuária <b>não</b> tem exceção. Escalas de revezamento aos domingos e compensação de horas, segundo as federações rurais, devem ser acertadas em <b>acordo ou convenção coletiva com o Sindicato Rural</b>, não só no combinado individual.",N))

el.append(p("2. COMO ESTÁ HOJE x O QUE A LEI PERMITE",H))
el.append(tab([["","Hoje","Proposta nova"],
 ["Horário","6h às 18h (10h trabalho + 2h almoço)","Dois turnos, 8h de trabalho + 2h de almoço"],
 ["Horas por dia","10h (8h + 2h extras)","8h (sem extra)"],
 ["Dias por semana","–","5 dias + 2 folgas"],
 ["Horas por semana","50h ou mais","<b>40h</b> (já dentro do limite de 2027)"],
 ["Hora extra","Todo dia","Só em dia de serviço pesado (IATF, vacinação, embarque) – máx. 2h/dia"],
 ["Saída","18h todo dia","15h (Turno 1) ou 18h (Turno 2), revezando"]],
 [3.6*cm,6.0*cm,7.6*cm],extra=[("BACKGROUND",(2,1),(2,-1),VD)]))

el.append(p("3. HORÁRIO DOS DOIS TURNOS (almoço de 2 horas)",H))
el.append(tab([["Turno","Entrada","Trabalho","Almoço","Trabalho","Saída","Total"],
 ["TURNO 1 (cedo)","5h00","5h – 10h","10h – 12h","12h – 15h","15h00","8h"],
 ["TURNO 2 (tarde)","8h00","8h – 12h","12h – 14h","14h – 18h","18h00","8h"]],
 [3.4*cm,1.9*cm,2.4*cm,2.4*cm,2.4*cm,1.9*cm,2.8*cm],
 extra=[("ALIGN",(1,0),(-1,-1),"CENTER"),("BACKGROUND",(0,1),(-1,1),AM),("BACKGROUND",(0,2),(-1,2),CL),("FONT",(0,1),(0,-1),"LSB",9.5)]))
el.append(Spacer(1,4))
el+=bl(["<b>Das 5h às 18h sempre tem vaqueiro na fazenda</b> – quando um turno almoça, o outro está trabalhando.",
        "<b>Todos juntos: 8h às 10h e 14h às 15h</b> – hora boa para curral, vacinação, IATF e apartação.",
        "Turno 1: trato e ronda da manhã, água, conferência do gado. Turno 2: trato da tarde, ronda final e fecha o dia."])

el.append(p("5. O QUE FAZER ANTES DE COMEÇAR",H))
el+=bl(["<b>Levar esta proposta para o RH / contador da empresa</b> e conferir o contrato e o ponto.",
        "<b>Procurar o Sindicato Rural</b>: escala de domingo e compensação de horas devem estar em acordo ou convenção coletiva.",
        "<b>Conversar com os 4 vaqueiros</b>, explicar o rodízio e colher a assinatura deles no novo horário.",
        "<b>Registrar no ponto</b> entrada, almoço e saída de cada um, e as horas extras quando tiver.",
        "<b>Salário base não muda.</b> Só as horas extras deixam de entrar quando não tiver extra – explique isso para a equipe. Em 16/12/2027 (40h) esta escala <b>já está dentro</b>."])
from reportlab.platypus import PageBreak
el.append(PageBreak())
el.append(p("4. ESCALA DE FOLGAS – CICLO DE 4 SEMANAS",H))
el.append(p("<b>T1</b> = Turno 1 (5h–15h) • <b>T2</b> = Turno 2 (8h–18h) • <b>FOLGA</b> = folga remunerada. Depois da 4ª semana, volta para a 1ª. Escreva o nome de cada vaqueiro (A, B, C, D) na primeira coluna. A planilha Controle_Jornada_Equipe.xlsx usa a mesma escala.",N))
el.append(Spacer(1,5))
DIAS=["Seg","Ter","Qua","Qui","Sex","Sáb","Dom"]
order=[(0,1),(0,6),(5,6),(2,3)]
blocos=[]
for w in range(4):
    fol=[order[(i+w)%4] for i in range(4)]
    A=(0,2) if w%2==0 else (1,3)
    data=[["Semana %d"%(w+1)]+DIAS+["Horas"]]
    extra=[("ALIGN",(1,0),(-1,-1),"CENTER"),("FONT",(0,1),(0,-1),"LSB",9.5)]
    for i in range(4):
        row=["Vaqueiro %s: ________"%"ABCD"[i]]
        for d in range(7):
            if d in fol[i]:
                row.append("FOLGA"); extra.append(("BACKGROUND",(d+1,i+1),(d+1,i+1),VD)); extra.append(("FONT",(d+1,i+1),(d+1,i+1),"LSB",8.5))
            else:
                s="T1" if i in A else "T2"; row.append(s)
                extra.append(("BACKGROUND",(d+1,i+1),(d+1,i+1),AM if s=="T1" else CL))
        row.append("40h"); data.append(row)
    cov=[sum(1 for i in range(4) if d not in fol[i]) for d in range(7)]
    data.append(["Vaqueiros no dia"]+[str(x) for x in cov]+[""])
    extra+=[("BACKGROUND",(0,5),(-1,5),CZ),("FONT",(0,5),(-1,5),"LSB",9)]
    blocos.append(KeepTogether([tab(data,[4.6*cm]+[1.55*cm]*7+[1.75*cm],extra=extra),Spacer(1,7)]))
el+=blocos
el+=bl(["Cada vaqueiro trabalha <b>5 dias</b> e tem <b>2 folgas seguidas</b> por semana = <b>40 horas</b>.",
        "Cada um folga <b>2 domingos a cada 4 semanas</b> (a lei pede pelo menos 1) e nunca passa de <b>5 dias seguidos</b> trabalhando (a lei permite até 6).",
        "Todo dia tem <b>pelo menos 1 vaqueiro em cada turno</b>. Nos dias com só 2 vaqueiros (segunda e domingo), deixe só o serviço de rotina: trato, água e ronda.",
        "O turno troca toda semana: quem foi Turno 1 numa semana vai para o Turno 2 na outra. Do Turno 2 (sai 18h) para o Turno 1 (entra 5h) ficam 11h de descanso – o mínimo da lei."])

el.append(Spacer(1,8))
el.append(p("<b>Atenção:</b> este material é um resumo para organizar a equipe, feito com base em notícias e guias de federações e escritórios (não no texto oficial). Há divergências sobre detalhes de transição e uma decisão do STF em andamento. Confirme com o RH/contador e o Sindicato Rural antes de aplicar.",S))
el.append(Spacer(1,4))
el.append(p("Fontes: Agência Brasil (agenciabrasil.ebc.com.br) • LegisWeb – EC 141/2026 • LBCA – STF mantém cronograma • Mix Vale (22/12/2026) • Registro Rural – EC 141/2026 no campo • FAEP – Cartilha Escala 5x2 • FAEMG – O que muda para o produtor rural • FAMATO – Orientação técnica aos sindicatos rurais.",S))

doc=SimpleDocTemplate(sys.argv[1],pagesize=A4,leftMargin=1.5*cm,rightMargin=1.5*cm,topMargin=1.1*cm,bottomMargin=1.5*cm,
    title="Escala dos Vaqueiros – Nova Jornada",author="Fazenda Santa Adriana II")
doc.build(el,onFirstPage=rodape,onLaterPages=rodape)
