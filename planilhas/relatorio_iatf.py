import sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
D="/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("LS",D+"LiberationSans-Regular.ttf")); pdfmetrics.registerFont(TTFont("LSB",D+"LiberationSans-Bold.ttf"))
registerFontFamily("LS",normal="LS",bold="LSB",italic="LS",boldItalic="LSB")
AZ=colors.HexColor("#1F4E78"); AM=colors.HexColor("#FFF2CC"); VE=colors.HexColor("#E2EFDA")
T=ParagraphStyle("t",fontName="LSB",fontSize=16,leading=20,textColor=AZ)
ST=ParagraphStyle("st",fontName="LS",fontSize=9.5,leading=12,textColor=colors.HexColor("#444444"))
H=ParagraphStyle("h",fontName="LSB",fontSize=11,leading=14,textColor=colors.white,backColor=AZ,borderPadding=(3,4,3,4),spaceBefore=10,spaceAfter=6)
N=ParagraphStyle("n",fontName="LS",fontSize=9.5,leading=12.5)
C=ParagraphStyle("c",fontName="LS",fontSize=9,leading=11)
CB=ParagraphStyle("cb",fontName="LSB",fontSize=9,leading=11)
CH=ParagraphStyle("ch",fontName="LSB",fontSize=8.8,leading=10.5,alignment=1)
def P(x,s=C): return Paragraph(str(x),s)
def tab(rows,w,hl=None,total=None,align_from=1):
    data=[[P(c,CH) for c in rows[0]]]+[[P(c,CB if (total is not None and i+1==total) else C) for c in r] for i,r in enumerate(rows[1:])]
    t=Table(data,colWidths=[x*mm for x in w],repeatRows=1)
    s=[("GRID",(0,0),(-1,-1),0.5,colors.HexColor("#BFBFBF")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#DDEBF7")),
       ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]
    for i in range(1,len(data)):
        if i%2==0: s.append(("BACKGROUND",(0,i),(-1,i),colors.HexColor("#F5F8FC")))
    if total is not None: s.append(("BACKGROUND",(0,total),(-1,total),VE))
    for (r,c) in (hl or []): s.append(("BACKGROUND",(c,r),(c,r),AM))
    t.setStyle(TableStyle(s)); return t
def rodape(cv,doc):
    cv.saveState(); cv.setFont("LS",7.5); cv.setFillColor(colors.grey)
    cv.drawString(15*mm,9*mm,"Fazenda Santa Adriana II – Relatório de IATF – estação 2026/2027 – emitido em 22/12/2026")
    cv.drawRightString(195*mm,9*mm,"Página %d"%doc.page); cv.restoreState()
HORM=sys.argv[2]
st=[P("RELATÓRIO DE INSEMINAÇÃO (IATF) – ESTAÇÃO 2026/2027",T),
    P("Fazenda Santa Adriana II • Responsável: João Luca • Veterinário: Rafael • Situação até 22/12/2026",ST),Spacer(1,4)]
st.append(P("1. RESUMO GERAL",H))
st.append(tab([["Lote","Inseminadas","Data IA","Data DG","Prenhas","Vazias","% prenhez"],
 ["1º + 2º lote (Ver Pasto)","177","05/11/2026","09/12/2026","124","53","70,1%"],
 ["3º lote (Manejo)","86","–","08/12/2026","60","26","69,8%"],
 ["4º lote – multíparas","103","06/11/2026","08/12/2026","75","28","72,8%"],
 ["Total com DG feito","366","","","259","107","70,8%"],
 ["2ª IA / ressinc. (vazias)","110","19/12/2026","aguardando","–","–","–"],
 ["Segunda chance","208","20/11/2026","aguardando","–","–","–"]],
 [46,24,24,24,20,18,22],total=4))
st.append(Spacer(1,4))
st.append(P("Das <b>366 vacas</b> com diagnóstico, <b>259 estão prenhas (70,8%)</b>. As <b>107 vazias</b> voltaram ao protocolo (novo D0). "
 "Ainda aguardam DG: <b>110 vacas</b> da 2ª IA de 19/12 e <b>208 animais</b> da segunda chance de 20/11.",N))
st.append(P("2. 2ª IA / RESSINCRONIZAÇÃO – IATF EM 19/12/2026",H))
st.append(tab([["Item","Informação"],
 ["Vacas inseminadas","110"],
 ["Origem das vacas","1º+2º lote: 43 • 3º lote: 24 • 4º lote: 29 • a conferir: 14"],
 ["Data da IATF","19/12/2026"],
 ["Touros / sêmen","Governador: 66 vacas • 7 Estrelas: 44 vacas"],
 ["DG","Aguardando (todas as 110)"]],[50,130]))
st.append(Spacer(1,6))
st.append(KeepTogether([P("<b>Implantes e medicamentos usados no protocolo</b>",N),Spacer(1,3),
 tab([["Produto","Dose por vaca","Nº de vacas","Total usado"],
 ["Implante de progesterona (dispositivo)","1 implante","110","110 implantes"],
 [HORM,"2 mL","110","220 mL"],
 ["MCP (cipionato de estradiol)","0,5 mL","110","55 mL"],
 ["Cyclase (prostaglandina)","2 mL","110","220 mL"]],[70,34,30,46])]))
st.append(P("3. SEGUNDA CHANCE – IA EM 20/11/2026",H))
st.append(tab([["Item","Informação"],["Animais","208 (vacas e novilhas soltas)"],["D0","10/11/2026"],["IATF","20/11/2026"],["DG","Aguardando"]],[50,130]))
st.append(P("4. PRÓXIMOS PASSOS",H))
for x in ["DG da 2ª IA de 19/12 (110 vacas) e da segunda chance de 20/11 (208 animais).",
          "Lançar os resultados na planilha e atualizar o índice de prenhez geral.",
          "Vazias do novo DG voltam ao protocolo ou seguem para repasse com touro."]:
    st.append(Paragraph(x,ParagraphStyle("b",parent=N,leftIndent=10,bulletIndent=1),bulletText="•"))
doc=SimpleDocTemplate(sys.argv[1],pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=14*mm,bottomMargin=16*mm,title="Relatório de IATF – Santa Adriana II")
doc.build(st,onFirstPage=rodape,onLaterPages=rodape)
