import sys, json
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, PageBreak, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
FD="/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("LS",FD+"LiberationSans-Regular.ttf")); pdfmetrics.registerFont(TTFont("LSB",FD+"LiberationSans-Bold.ttf"))
registerFontFamily("LS",normal="LS",bold="LSB",italic="LS",boldItalic="LSB")
AZ=colors.HexColor("#1F4E78"); VM=colors.HexColor("#F8CBAD"); AM=colors.HexColor("#FFF2CC"); VD=colors.HexColor("#E2EFDA")
T=ParagraphStyle("T",fontName="LSB",fontSize=18,textColor=AZ,leading=22)
S=ParagraphStyle("S",fontName="LS",fontSize=9.5,textColor=colors.HexColor("#555555"),leading=12)
H=ParagraphStyle("H",fontName="LSB",fontSize=12,textColor=colors.white,backColor=AZ,leading=16,borderPadding=(3,5,3,5),spaceBefore=8,spaceAfter=6)
H2=ParagraphStyle("H2",fontName="LSB",fontSize=10.5,textColor=AZ,leading=13,spaceBefore=6,spaceAfter=3)
N=ParagraphStyle("N",fontName="LS",fontSize=9.5,leading=12)
CE=ParagraphStyle("CE",fontName="LS",fontSize=9,leading=11)
HD=ParagraphStyle("HD",fontName="LSB",fontSize=9,leading=11)
def p(x,s=CE): return Paragraph(str(x),s)
def tab(head,rows,w,hl=None):
    data=[[p(h,HD) for h in head]]+[[p(c) for c in r] for r in rows]
    t=Table(data,colWidths=[x*cm for x in w],repeatRows=1)
    sty=[("GRID",(0,0),(-1,-1),0.5,colors.HexColor("#BFBFBF")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#DDEBF7")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
         ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]
    for i,r in enumerate(rows,1):
        if hl:
            c=hl(r)
            if c: sty.append(("BACKGROUND",(0,i),(-1,i),c))
    t.setStyle(TableStyle(sty)); return t
def sit_color(r):
    s=" ".join(str(x) for x in r).upper()
    if "NEGATIVO" in s or "VENCIDO" in s: return VM
    if "ZERADO" in s: return AM
    return None
D=json.load(open(sys.argv[2]))
doc=SimpleDocTemplate(sys.argv[1],pagesize=A4,leftMargin=1.3*cm,rightMargin=1.3*cm,topMargin=1.1*cm,bottomMargin=1.1*cm,title="Relatório 29-12-2026")
st=[p("RELATÓRIO DO DIA – 29/12/2026",T),p("Fazenda Santa Adriana II · Pecuária · Farmácia, almoxarifado, barracão e programação de janeiro · Responsável: João Lucas",S),Spacer(1,4)]
st.append(p("RESUMO",H))
for x in D["resumo"]: st.append(p("• "+x,N))
# FARMACIA
st.append(p("1. FARMÁCIA – RETIRADAS LANÇADAS (19/12 a 29/12)",H))
st.append(tab(["Data","Funcionário","Remédio","Qtd"],D["farm_ret"],[2.2,4,8.5,1.6]))
st.append(p("Estoque dos remédios que saíram",H2))
st.append(tab(["Remédio","Contagem 17/12","Saiu","Estoque agora","Situação"],D["farm_est"],[6.5,2.6,1.6,2.6,4.5],sit_color))
st.append(p("Vermelho = negativo ou vencido · Amarelo = zerado (comprar).",S))
for x in D["farm_obs"]: st.append(p("• "+x,N))
# ALMOX
st.append(PageBreak())
st.append(p("2. ALMOXARIFADO",H))
if D.get("alm_ret"):
    st.append(p("Retiradas lançadas",H2))
    st.append(tab(D["alm_ret_head"],D["alm_ret"],D["alm_ret_w"]))
if D.get("alm_est"):
    st.append(p("Estoque dos itens que saíram",H2))
    st.append(tab(["Item","Estoque inicial","Entradas","Saiu","Estoque agora","Situação"],D["alm_est"],[6.3,2.2,1.8,1.6,2.3,3.6],sit_color))
for x in D.get("alm_obs",[]): st.append(p("• "+x,N))
# BARRACAO
st.append(p("3. BARRACÃO – INSUMOS",H))
st.append(p("Saídas lançadas em 28/12",H2))
st.append(tab(["Insumo","Quantidade","kg","Destino"],D["bar_sai"],[6.5,3,2.5,5]))
st.append(p("Estoque atual",H2))
st.append(tab(["Insumo","Embalagem","Estoque agora","kg","Dá para"],D["bar_est"],[6.5,2.8,2.8,2.2,2.6],sit_color))
for x in D["bar_obs"]: st.append(p("• "+x,N))
# PROG
st.append(p("4. PROGRAMAÇÃO DE JANEIRO",H))
st.append(p("O calendário completo de manejo (DG, D0, D8 e IATF de 06/01 a 28/01 e os DGs de fevereiro) está no PDF <b>Calendario_Manejo_Janeiro_2027</b>. As datas são previsão e precisam ser confirmadas com o veterinário Rafael.",N))
st.append(p("5. PENDÊNCIAS",H))
for x in D["pend"]: st.append(p("☐ "+x,N))
doc.build(st)
