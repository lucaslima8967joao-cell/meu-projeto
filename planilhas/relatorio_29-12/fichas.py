import sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
FD="/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("LS",FD+"LiberationSans-Regular.ttf")); pdfmetrics.registerFont(TTFont("LSB",FD+"LiberationSans-Bold.ttf"))
registerFontFamily("LS",normal="LS",bold="LSB",italic="LS",boldItalic="LSB")
T=ParagraphStyle("T",fontName="LSB",fontSize=17,leading=21)
N=ParagraphStyle("N",fontName="LS",fontSize=10.5,leading=13.5)
HD=ParagraphStyle("HD",fontName="LSB",fontSize=10,leading=12,alignment=1)
def ficha(titulo,instr,cols,widths):
    s=[Paragraph(titulo,T),Spacer(1,4),Paragraph(instr,N),Spacer(1,6),
       Paragraph("Mês: ______________________ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Folha nº: ______",N),Spacer(1,8)]
    rows=[[Paragraph(c,HD) for c in cols]]+[[""]*len(cols) for _ in range(30)]
    t=Table(rows,colWidths=[w*cm for w in widths],rowHeights=[1.0*cm]+[0.78*cm]*30,repeatRows=1)
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.6,colors.HexColor("#808080")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#D9D9D9")),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    s.append(t); return s
doc=SimpleDocTemplate(sys.argv[1],pagesize=A4,leftMargin=1*cm,rightMargin=1*cm,topMargin=1*cm,bottomMargin=1*cm,title="Fichas de retirada")
st=ficha("FARMÁCIA – FICHA DE RETIRADA DE REMÉDIOS",
 "Pegou remédio? Escreva numa linha: a <b>DATA</b>, o <b>SEU NOME</b>, o <b>NOME DO REMÉDIO</b>, a <b>QUANTIDADE</b> e para qual animal ou lote. Letra legível, por favor.",
 ["Data","Nome","Remédio","Qtd","Unidade","Para qual animal / lote / motivo"],[2.1,3.6,5.0,1.3,2.6,4.4])
st.append(PageBreak())
st+=ficha("ALMOXARIFADO – FICHA DE RETIRADA",
 "Pegou alguma coisa? Escreva numa linha: a <b>DATA</b>, o <b>SEU NOME</b>, o <b>ITEM</b>, a <b>QUANTIDADE</b> e para onde vai. Ferramenta: quando devolver, escreva a data em <b>Devolveu em</b>.",
 ["Data","Nome","Item","Qtd","Unidade","Para onde / qual serviço","Devolveu em"],[2.0,3.3,4.6,1.2,1.8,3.8,2.3])
doc.build(st)
