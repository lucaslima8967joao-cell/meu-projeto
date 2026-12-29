import sys
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, PageBreak, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
FD="/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("LS",FD+"LiberationSans-Regular.ttf")); pdfmetrics.registerFont(TTFont("LSB",FD+"LiberationSans-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("LS",normal="LS",bold="LSB",italic="LS",boldItalic="LSB")
AZ=colors.HexColor("#1F4E78")
C={"DG":colors.HexColor("#DDEBF7"),"D0":colors.HexColor("#E2EFDA"),"D8":colors.HexColor("#FFF2CC"),"IATF":colors.HexColor("#F8CBAD"),"OUTRO":colors.HexColor("#EDEDED")}
T=ParagraphStyle("T",fontName="LSB",fontSize=20,textColor=AZ,leading=24)
S=ParagraphStyle("S",fontName="LS",fontSize=10.5,textColor=colors.HexColor("#444444"),leading=13)
H=ParagraphStyle("H",fontName="LSB",fontSize=12.5,textColor=colors.white,backColor=AZ,leading=17,borderPadding=(3,5,3,5),spaceBefore=6,spaceAfter=6)
N=ParagraphStyle("N",fontName="LS",fontSize=10,leading=12.5)
CE=ParagraphStyle("CE",fontName="LS",fontSize=10.5,leading=12.5)
CB=ParagraphStyle("CB",fontName="LSB",fontSize=10.5,leading=12.5)
HD=ParagraphStyle("HD",fontName="LSB",fontSize=10.5,leading=12.5)
def p(x,st=CE): return Paragraph(x,st)

# (data, dia, tipo, servico, lote, qtd, obs)
ev=[
("06/01","Qua","DG","DG + D0 das vazias","Segunda chance (IA 20/11) – vacas e novilhas soltas","208","Vazias já entram no implante na hora"),
("06/01","Qua","DG","DG + D0 das vazias","IA 01 – novilhas super precoce (pasto 28, IA 30/11)","127","Vazias já entram no implante na hora"),
("06/01","Qua","DG","DG + D0 das vazias","IA 02 – lote 128, pasto 17 (IA 10/12)","128","27 dias de IA: confirmar com o Rafael se já dá para o DG"),
("","","OUTRO","<b>TOTAL DO DIA 06/01</b>","","<b>463</b>","<b>1 dia de Rafael</b>"),
("14/01","Qui","D8","D8 (tirar implante)","Todas as vazias do dia 06/01","~140*","eCG só nas vacas (estoque zerado – comprar)"),
("16/01","Sáb","IATF","IATF","Todas as vazias do dia 06/01","~140*",""),
("16/01","Sáb","OUTRO","Pesar e separar + D0","Precocinhas novas para entrar na estação","____","Separar as que têm peso e escore e já implantar"),
("16/01","Sáb","DG","DG + D0 das vazias","2ª IA / ressinc. de 19/12 (multíparas 1º ao 4º lote)","110","28 dias de IA"),
("16/01","Sáb","D0","D0 (implante)","Novilhas pasto 6","220","Sem eCG"),
("16/01","Sáb","D0","D0 (implante)","Vacas paridas P28 + paridas de nov/dez sem protocolo","117 + ____","Com eCG no D8"),
("","","OUTRO","<b>TOTAL DO DIA 16/01</b>","IATF ~140 + DG 110 + D0 ~370 + precocinhas","<b>~620</b>","<b>1 dia de Rafael – dia pesado</b>"),
("24/01","Dom","D8","D8 (tirar implante)","Todo o gado que fez D0 em 16/01","~400 + ____","Domingo: combinar a escala da equipe"),
("26/01","Ter","IATF","IATF","Todo o gado que fez D0 em 16/01","~400 + ____","1 dia de Rafael"),
]
fev=[("15/02","Seg","DG","DG + D0 das vazias","IATF de 16/01 (vazias do dia 06/01)"),
("25/02","Qui","DG","DG + D0 das vazias","IATF de 26/01 (novilhas pasto 6, paridas, precocinhas, vazias da 2ª IA)")]

doc=SimpleDocTemplate(sys.argv[1],pagesize=landscape(A4),leftMargin=1.2*cm,rightMargin=1.2*cm,topMargin=0.8*cm,bottomMargin=0.7*cm,
    title="Calendário de manejo – Janeiro 2027",author="Fazenda Santa Adriana II")
st=[]
st.append(p("CALENDÁRIO DE MANEJO DO GADO – JANEIRO 2027",T))
st.append(p("Fazenda Santa Adriana II · Estação de monta · Responsável: João Lucas · <b>Datas previstas: confirmar com o veterinário Rafael antes de cada manejo</b>",S))
st.append(Spacer(1,6))
leg=Table([[p("<b>Cores:</b>"),p("<b>DG</b> = diagnóstico de prenhez"),p("<b>D0</b> = colocar implante"),p("<b>D8</b> = tirar implante + hormônios"),p("<b>IATF</b> = inseminação"),p("<b>Outros</b>")]],
          colWidths=[1.8*cm,5.6*cm,4.6*cm,6*cm,4.2*cm,3*cm])
leg.setStyle(TableStyle([("BACKGROUND",(1,0),(1,0),C["DG"]),("BACKGROUND",(2,0),(2,0),C["D0"]),("BACKGROUND",(3,0),(3,0),C["D8"]),("BACKGROUND",(4,0),(4,0),C["IATF"]),("BACKGROUND",(5,0),(5,0),C["OUTRO"]),
    ("BOX",(1,0),(-1,0),0.5,colors.HexColor("#BFBFBF")),("INNERGRID",(1,0),(-1,0),0.5,colors.HexColor("#BFBFBF")),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
st.append(leg); st.append(Spacer(1,6))
rows=[[p(h,HD) for h in ["Data","Dia","Serviço","Lote / animais","Qtd","Observação"]]]
sty=[("BACKGROUND",(0,0),(-1,0),colors.HexColor("#D9D9D9")),("GRID",(0,0),(-1,-1),0.5,colors.HexColor("#A6A6A6")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
     ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]
for i,(d,dia,t,s,l,q,o) in enumerate(ev,1):
    rows.append([p("<b>%s</b>"%d,CB),p(dia),p("<b>%s</b>"%s),p(l),p(q),p(o,N)])
    sty.append(("BACKGROUND",(0,i),(-1,i),C[t]))
tb=Table(rows,colWidths=[1.7*cm,1.3*cm,4.3*cm,9.3*cm,2.4*cm,8.3*cm],repeatRows=1)
tb.setStyle(TableStyle(sty)); st.append(tb)
st.append(Spacer(1,4))
st.append(p("<b>Regra da fazenda:</b> no dia do DG as vazias já recebem o implante (D0) na hora, para juntar o máximo de lotes e render o serviço da equipe e do Rafael. "
            "* Quantidade estimada: cerca de 30% de vazias, pela prenhez de 70,8% dos últimos DGs. O número certo sai no dia do DG. "
            "Os dias seguem o protocolo usado na fazenda: D0 → D8 (8 dias depois) → IATF (10 dias depois do D0) → DG cerca de 30 dias depois da IATF. "
            "Dias do Rafael em janeiro: 06/01, 16/01 e 26/01.",N))
st.append(PageBreak())
st.append(p("FEVEREIRO – DG DAS INSEMINAÇÕES DE JANEIRO (previsão)",H))
rows=[[p(h,HD) for h in ["Data","Dia","Serviço","Lote"]]]; sty=[("BACKGROUND",(0,0),(-1,0),colors.HexColor("#D9D9D9")),("GRID",(0,0),(-1,-1),0.5,colors.HexColor("#A6A6A6")),("VALIGN",(0,0),(-1,-1),"MIDDLE")]
for i,(d,dia,t,s,l) in enumerate(fev,1):
    rows.append([p("<b>%s</b>"%d,CB),p(dia),p("<b>%s</b>"%s),p(l)]); sty.append(("BACKGROUND",(0,i),(-1,i),C[t]))
tb=Table(rows,colWidths=[1.8*cm,1.4*cm,4.2*cm,15*cm]); tb.setStyle(TableStyle(sty)); st.append(tb)
st.append(p("As vazias desses DGs voltam ao protocolo ou vão para o repasse com touro, conforme o Rafael decidir.",N))
st.append(p("ANTES DE COMEÇAR (até 05/01)",H))
chk=[
"<b>eCG (Novormon): estoque ZERADO.</b> As vacas precisam dele no D8. O primeiro D8 com vacas é em <b>14/01</b>: comprar antes disso.",
"<b>Sêmen:</b> conferir quantas doses tem no botijão e de quais touros.",
"<b>Luvas de inseminação:</b> só 200 na última contagem. Conferir e comprar.",
"<b>Implantes, Gonadiol, Ciclase e E.C.P.:</b> conferir o estoque na planilha da farmácia antes de cada D0 e D8.",
"<b>5º e 6º lotes de multíparas (188):</b> o DG/ressinc. estava previsto para 28–29/12. Confirmar se foi feito. Se não, encaixar em 06/01.",
"<b>Dia 16/01 é pesado</b> (~620 cabeças): IATF, DG e D0 no mesmo dia. Reforçar a equipe e começar cedo. Se não der, passar o D0 das novilhas do pasto 6 para o DG de 15/02.",
"<b>Contar:</b> quantas precocinhas novas entram e quantas paridas de nov/dez estão sem protocolo. Escrever nos espaços ____.",
"<b>Escala da equipe:</b> nos dias de manejo grande (D0, IATF e DG), combinar as folgas com antecedência.",
]
for x in chk: st.append(p("☐ "+x,N)); st.append(Spacer(1,2))
st.append(p("ANOTAÇÕES / MUDANÇAS DE DATA",H))
lines=Table([[""]]*5,colWidths=[26.5*cm],rowHeights=[0.8*cm]*5)
lines.setStyle(TableStyle([("LINEBELOW",(0,0),(-1,-1),0.5,colors.HexColor("#808080"))])); st.append(lines)
doc.build(st)
