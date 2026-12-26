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
AZ=colors.HexColor("#1F4E78"); VM=colors.HexColor("#FCE4E4"); AM=colors.HexColor("#FFF2CC"); VE=colors.HexColor("#E2EFDA")
T=ParagraphStyle("t",fontName="LSB",fontSize=16,leading=20,textColor=AZ)
ST=ParagraphStyle("st",fontName="LS",fontSize=9.5,leading=12,textColor=colors.HexColor("#444444"))
H=ParagraphStyle("h",fontName="LSB",fontSize=11,leading=14,textColor=colors.white,backColor=AZ,borderPadding=(3,4,3,4),spaceBefore=9,spaceAfter=6)
N=ParagraphStyle("n",fontName="LS",fontSize=9.5,leading=12.5)
B=ParagraphStyle("b",parent=N,leftIndent=10,bulletIndent=1,spaceAfter=1)
C=ParagraphStyle("c",fontName="LS",fontSize=8.8,leading=11)
CH=ParagraphStyle("ch",fontName="LSB",fontSize=8.8,leading=11,alignment=1)
def P(x,s=C): return Paragraph(x,s)
def tab(rows,w,cores=None):
    data=[[P(c,CH) for c in rows[0]]]+[[P(c) for c in r] for r in rows[1:]]
    t=Table(data,colWidths=[x*mm for x in w],repeatRows=1)
    s=[("GRID",(0,0),(-1,-1),0.5,colors.HexColor("#BFBFBF")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#DDEBF7")),
       ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]
    for i,c in (cores or {}).items(): s.append(("BACKGROUND",(0,i),(-1,i),c))
    t.setStyle(TableStyle(s)); return t
def bl(xs): return [Paragraph(x,B,bulletText="•") for x in xs]
def rodape(cv,doc):
    cv.saveState(); cv.setFont("LS",7.5); cv.setFillColor(colors.grey)
    cv.drawString(15*mm,9*mm,"Fazenda Santa Adriana II – Guia de curso (diarreia) em bezerros – doses: seguir a bula e confirmar com o veterinário (Rafael)")
    cv.drawRightString(195*mm,9*mm,"Página %d"%doc.page); cv.restoreState()
st=[P("CURSO (DIARREIA) EM BEZERROS – CAUSAS, TRATAMENTO E PREVENÇÃO",T),
    P("Fazenda Santa Adriana II • Guia prático para a lida • 26/12/2026",ST),Spacer(1,3)]
st.append(P("1. O QUE CAUSA O CURSO",H))
st.append(tab([["Idade","Causador","Como são as fezes e o bezerro"],
 ["1 a 5 dias","<b>E. coli</b> (bactéria)","Fezes amarelas, bem aguadas. Desidrata muito rápido – pode morrer em 1 dia."],
 ["5 a 21 dias","<b>Rotavírus e coronavírus</b>","Fezes amarelo-esverdeadas, pastosas a aguadas. É o curso mais comum."],
 ["5 a 21 dias","<b>Criptosporídio</b> (protozoário)","Fezes aguadas que não param. Antibiótico não resolve."],
 ["Qualquer idade","<b>Salmonela</b> (bactéria)","Febre alta, fezes com sangue e catarro, cheiro forte. Bezerro bem caído."],
 ["Mais de 3 semanas","<b>Coccidiose</b> (Eimeria)","Fezes com sangue, bezerro força para defecar. Mais no barro e na umidade."]],[28,45,107]))
st.append(Spacer(1,5))
st.append(P("<b>Causa de fundo (o que deixa o bezerro pegar):</b> colostro fraco ou tardio (principal fator) • barro, chuva e lotação nas águas • frio e umidade • umbigo mal curado • muitos bezerros juntos.",N))
st.append(P("2. GRAU DE DESIDRATAÇÃO – QUANDO IR PARA A VEIA",H))
st.append(tab([["Sinais","Desidratação","O que fazer"],
 ["Fezes moles, mama bem, olho normal","até 5%","Só soro oral"],
 ["Olho um pouco fundo, pele volta em 2 a 4 s, mama fraco","6 a 8%","Oral; veia se piorar"],
 ["Olho bem fundo, pele não volta, não levanta, boca fria, sem reflexo de mamar","10 a 12%","<b>VEIA – URGENTE</b>"]],[105,30,45],{1:VE,2:AM,3:VM}))
st.append(P("3. SORO ORAL",H))
st+=bl(["<b>Hidralac</b> (soro oral para bezerro) – está no pedido de compras de 17/12.",
 "<b>Soro caseiro:</b> 1 litro de água morna + 1 colher (sopa) de açúcar + 1 colher (chá) de sal + ½ colher (chá) de bicarbonato.",
 "Dar <b>2 litros, 2 a 3 vezes por dia</b>, no intervalo das mamadas. <b>Não cortar o leite.</b>"])
st.append(P("4. SORO NA VEIA",H))
st.append(tab([["Soro","Serve?"],
 ["<b>Ringer com Lactato</b>","O melhor – o lactato ajuda a corrigir a acidose da diarreia."],
 ["<b>Soro fisiológico 0,9%</b>","Serve, se não tiver Ringer."],
 ["<b>Glicosado 5%</b>","Sozinho não – usar junto com Ringer ou fisiológico, para dar energia."],
 ["<b>Mistura boa no campo</b>","1 L de Ringer + 100 mL de glicose 50% (fica com cerca de 5% de glicose)."]],[50,130]))
st.append(Spacer(1,5))
st+=bl(["<b>Quanto dar:</b> peso do bezerro × % de desidratação = litros que faltam. Ex.: 40 kg × 10% = <b>4 litros</b>.",
 "<b>Primeiras 2 horas:</b> 2 a 3 litros por gravidade, pela jugular (cateter 18G ou butterfly 19G). O restante mais devagar, ou por boca quando voltar a mamar.",
 "<b>Esquentar o soro</b> em água morna até a temperatura do corpo. Manter o bezerro aquecido, em cama seca.",
 "<b>Diminuir a velocidade</b> se a respiração ficar muito rápida, tossir ou inchar.",
 "<b>Deu certo quando:</b> urina, levanta e volta o reflexo de mamar – passar para o soro oral.",
 "<b>Bicarbonato 8,4%:</b> nunca puro nem rápido na veia – precisa diluir. Dose com o Rafael."])
st.append(KeepTogether([P("5. REMÉDIOS – SOMENTE COM ORIENTAÇÃO DO VETERINÁRIO",H),
 P("<b>Antibiótico, anti-inflamatório e dose: quem decide é o veterinário (Rafael).</b> Antes de aplicar, fale com ele e informe o peso do bezerro e o que ele já recebeu. Não misture antibióticos por conta própria.",N),Spacer(1,4),
 tab([["Remédio","Orientação"],
 ["<b>Clamoxyl</b> (amoxicilina)","Indicado pelo Rafael em 26/12: 4 dias seguidos, na dose que ele passar."],
 ["<b>Banamine</b> (flunixin meglumine)","Indicado pelo Rafael junto com o antibiótico. Dar <b>só depois de hidratar</b>."],
 ["<b>Farmacox</b> ou <b>Baycox</b> (toltrazurila)","Para coccidiose (sangue nas fezes, mais de 3 semanas) – confirmar com o Rafael."],
 ["<b>Corta Curso</b>","<b>NÃO USAR – vencido desde 09/2026.</b>"]],[60,120],{4:VM})]))
st.append(P("6. PREVENÇÃO",H))
st+=bl(["Todo bezerro mamar o <b>colostro nas primeiras 6 horas</b> – se a vaca não deixar, ajudar ou dar na mamadeira.",
 "<b>Curar o umbigo</b> no nascimento, por 3 dias (Umbicura).",
 "<b>Rodar o piquete maternidade</b>; evitar barro e lotação nas águas.",
 "<b>Separar o bezerro com curso</b> dos outros.",
 "<b>Vacinar as vacas no pré-parto</b> contra rotavírus, coronavírus e E. coli – conversar com o Rafael para a próxima parição.",
 "<b>Vários bezerros da mesma idade com curso ao mesmo tempo = surto:</b> chamar o Rafael para colher fezes e confirmar o germe."])
doc=SimpleDocTemplate(sys.argv[1],pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=13*mm,bottomMargin=15*mm,title="Guia de curso (diarreia) em bezerros")
doc.build(st,onFirstPage=rodape,onLaterPages=rodape)
