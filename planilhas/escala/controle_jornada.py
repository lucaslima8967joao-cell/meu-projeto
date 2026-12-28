import sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, CellIsRule
from openpyxl.utils import get_column_letter as L
from openpyxl.comments import Comment

OUT=sys.argv[1]
F="Arial"
AZ="1F4E78"; CL="DDEBF7"; AM="FFF2CC"; VD="E2EFDA"; VM="F8CBAD"; CZ="F2F2F2"; YEL="FFFF00"
thin=Side(style="thin",color="BFBFBF"); BD=Border(left=thin,right=thin,top=thin,bottom=thin)
def fill(c): return PatternFill("solid",fgColor=c)
HF=Font(name=F,bold=True,color="FFFFFF",size=10); NF=Font(name=F,size=10); BF=Font(name=F,bold=True,size=10)
INF=Font(name=F,size=10,color="0000FF")
TF=Font(name=F,bold=True,size=14,color=AZ)
CEN=Alignment(horizontal="center",vertical="center",wrap_text=True); LEFT=Alignment(vertical="center",wrap_text=True)
def title(ws,t,sub=None):
    ws["A1"]=t; ws["A1"].font=TF
    if sub: ws["A2"]=sub; ws["A2"].font=Font(name=F,size=9,italic=True,color="555555")
def head(ws,row,cols,start=1):
    for i,h in enumerate(cols):
        c=ws.cell(row,start+i,h); c.font=HF; c.fill=fill(AZ); c.alignment=CEN; c.border=BD
def cell(ws,r,c,v,font=NF,fmt=None,bg=None,al=None):
    x=ws.cell(r,c,v); x.font=font; x.border=BD
    if fmt: x.number_format=fmt
    if bg: x.fill=fill(bg)
    x.alignment=al or CEN
    return x
DIAS=["Seg","Ter","Qua","Qui","Sex","Sáb","Dom"]
DIA_F='CHOOSE(WEEKDAY({c},2),"Seg","Ter","Qua","Qui","Sex","Sáb","Dom")'
EQUIPE=[("Vaqueiro A","Vaqueiro"),("Vaqueiro B","Vaqueiro"),("Vaqueiro C","Vaqueiro"),("Vaqueiro D","Vaqueiro"),
        ("Cerqueiro 1","Cerqueiro"),("Cerqueiro 2","Cerqueiro")]
NP=len(EQUIPE)
TURNOS=[("Turno 1",5,10,12,15,"Entra cedo – trato/ronda da manhã"),("Turno 2",8,12,14,18,"Entra mais tarde – continua o serviço e fecha o dia"),
        ("Cerca",6,11,13,16,"Cerqueiros – AJUSTAR se o horário for outro")]
START=dt.date(2027,1,4)   # segunda-feira
NDAYS=364
wb=Workbook()

# ---------------- COMO USAR ----------------
ws=wb.active; ws.title="COMO USAR"
title(ws,"CONTROLE DE JORNADA DA EQUIPE – Fazenda Santa Adriana II","Nova jornada (EC 141/2026): até 42h por semana, 2 folgas por semana, almoço de 2 horas")
txt=[("COMO USAR TODO DIA",None),
("1. Abra a aba PONTO e use o filtro da coluna Data para mostrar só o dia de hoje (aparecem as 6 pessoas).",None),
("2. Na coluna SITUAÇÃO escolha: Trabalhou, Folga, Folga trabalhada, Falta, Atestado ou Férias.",None),
("3. Os horários já vêm preenchidos conforme o turno previsto. Se alguém entrou ou saiu em outro horário, digite por cima (ex.: 18:30).",None),
("   Se a pessoa trabalhou num dia de FOLGA: marque \"Folga trabalhada\" e digite os horários (tem que dar outra folga ou pagar em dobro).",None),
("4. Escreva o serviço feito e o local (ex.: Vacinação lote 3 – Retiro 2). As horas, a hora extra e os alertas calculam sozinhos.",None),
("",None),("ABAS",None),
("CONFIG – escreva o NOME de cada vaqueiro/cerqueiro, confira os horários dos turnos e a data de início.",None),
("CICLO – folgas e turnos de 4 semanas (A, B, C, D). Já está montado dentro da lei; só mexa se precisar.",None),
("ESCALA 2027 – mostra para cada dia do ano quem trabalha em qual turno e quem folga.",None),
("PONTO – onde você lança o dia de cada um (células amarelas).",None),
("RESUMO SEMANAL – horas e folgas por semana, com alerta se passar de 42h ou tiver menos de 2 folgas.",None),
("RESUMO MENSAL – totais do mês para passar para o RH/folha: dias, folgas, horas normais, horas extras, domingos.",None),
("",None),("CORES",None)]
r=4
for t,_ in txt:
    c=ws.cell(r,1,t); c.font=BF if t.isupper() and t else NF; r+=1
cell(ws,r,1,"Amarelo = você preenche",bg=YEL,font=INF,al=LEFT); r+=1
cell(ws,r,1,"Verde = folga",bg=VD,al=LEFT); r+=1
cell(ws,r,1,"Laranja = Turno 1 (cedo)  •  Azul = Turno 2 (tarde)",bg=AM,al=LEFT); r+=1
cell(ws,r,1,"Vermelho = alerta (passou do limite da lei)",bg=VM,al=LEFT); r+=2
ws.cell(r,1,"EXEMPLO DE UMA LINHA PREENCHIDA (só para ver o formato – não entra nas contas)").font=BF; r+=1
ex_h=["Data","Dia","Funcionário","Previsto","Situação","Entrada","Saída almoço","Volta almoço","Saída","Horas","Normais","Extra","Serviço / local"]
head(ws,r,ex_h); r+=1
ex=[dt.date(2027,1,6),"Qua","Vaqueiro A","Turno 1","Trabalhou",dt.time(5,0),dt.time(10,0),dt.time(12,0),dt.time(16,30),dt.time(9,30),dt.time(8,0),dt.time(1,30),"IATF lote 4 – curral sede"]
fm=["dd/mm/yyyy",None,None,None,None,"hh:mm","hh:mm","hh:mm","hh:mm","[h]:mm","[h]:mm","[h]:mm",None]
for i,(v,f_) in enumerate(zip(ex,fm)): cell(ws,r,i+1,v,fmt=f_,bg=CZ)
r+=2
ws.cell(r,1,"Base: Emenda Constitucional 141/2026 (42h/semana desde 16/12/2026; 40h a partir de 16/12/2027; 2 folgas remuneradas; na pecuária, revezamento com pelo menos 1 domingo de folga a cada 4 semanas e no máximo 6 dias seguidos). Resumo feito a partir de notícias e guias de federações rurais (FAEP, FAEMG, FAMATO) – confirmar com o RH/contador e o Sindicato Rural.").font=Font(name=F,size=9,italic=True)
ws.column_dimensions["A"].width=22
for col in "BCDEFGHIJKLM": ws.column_dimensions[col].width=13
ws.column_dimensions["M"].width=28
for rr in range(4,21): ws.merge_cells(start_row=rr,start_column=1,end_row=rr,end_column=13)
for rr in (r,): ws.merge_cells(start_row=rr,start_column=1,end_row=rr,end_column=13); ws.row_dimensions[rr].height=40; ws.cell(rr,1).alignment=LEFT

# ---------------- CONFIG ----------------
cf=wb.create_sheet("CONFIG")
title(cf,"CONFIGURAÇÃO","Células amarelas: você pode alterar")
cf["A3"]="EQUIPE"; cf["A3"].font=BF
head(cf,4,["Código","Nome (preencher)","Função"])
for i,(cod,fun) in enumerate(EQUIPE):
    cell(cf,5+i,1,cod,font=BF); cell(cf,5+i,2,None,bg=YEL,font=INF); cell(cf,5+i,3,fun)
cf["A13"]="TURNOS (almoço de 2 horas)"; cf["A13"].font=BF
head(cf,14,["Turno","Entrada","Saída almoço","Volta almoço","Saída","Horas de trabalho","Observação"])
for i,(t,a,b,c_,d,obs) in enumerate(TURNOS):
    rr=15+i; cell(cf,rr,1,t,font=BF)
    for j,h in enumerate((a,b,c_,d)): cell(cf,rr,2+j,dt.time(h,0),fmt="hh:mm",bg=YEL,font=INF)
    cell(cf,rr,6,f"=(C{rr}-B{rr})+(E{rr}-D{rr})",fmt="[h]:mm"); cell(cf,rr,7,obs,al=LEFT)
cf["A20"]="REGRAS"; cf["A20"].font=BF
head(cf,21,["Regra","Valor","De onde vem"])
regras=[("Horas normais por dia",dt.time(8,0),"[h]:mm","Jornada diária de 8h (acima disso é hora extra, máx. 2h/dia)"),
("Limite semanal (horas) até 15/12/2027",42,"0","EC 141/2026 – 1ª etapa"),
("Limite semanal (horas) a partir da data abaixo",40,"0","EC 141/2026 – 2ª etapa"),
("Data em que o limite passa a 40h",dt.date(2027,12,16),"dd/mm/yyyy","EC 141/2026"),
("Máximo de dias seguidos trabalhando",6,"0","Revezamento na pecuária – guias FAEP/FAEMG/FAMATO"),
("Início do ciclo (sempre uma SEGUNDA-FEIRA)",START,"dd/mm/yyyy","Escolhido por nós – pode mudar para outra segunda-feira")]
for i,(a,v,f_,src) in enumerate(regras):
    rr=22+i; cell(cf,rr,1,a,al=LEFT); cell(cf,rr,2,v,fmt=f_,bg=YEL,font=INF); cell(cf,rr,3,src,al=LEFT)
cf["B27"].comment=Comment("Se mudar esta data, use sempre uma segunda-feira. Toda a escala e o ponto se ajustam sozinhos.","Claude")
for col,w in zip("ABCDEFG",(42,20,46,14,12,16,46)): cf.column_dimensions[col].width=w
# names
H_DIA="CONFIG!$B$22"; LIM1="CONFIG!$B$23"; LIM2="CONFIG!$B$24"; DMUD="CONFIG!$B$25"; MAXD="CONFIG!$B$26"; INI="CONFIG!$B$27"

# ---------------- CICLO ----------------
cy=wb.create_sheet("CICLO")
title(cy,"CICLO DE 4 SEMANAS – folgas e turnos","Depois da 4ª semana, repete. Já confere: 5 dias de trabalho + 2 folgas seguidas, 2 domingos de folga a cada 4 semanas, nunca mais de 5 dias seguidos.")
head(cy,3,["Semana","Dia"]+[None]*NP+["Vaqueiros trabalhando","Turno 1","Turno 2"])
for j in range(NP):
    c=cy.cell(3,3+j,f"=CONFIG!A{5+j}")
order=[(0,1),(0,6),(5,6),(2,3)]
dv_c=DataValidation(type="list",formula1='"Turno 1,Turno 2,Cerca,FOLGA"',allow_blank=False); cy.add_data_validation(dv_c)
for w in range(4):
    A=(0,2) if w%2==0 else (1,3)
    for d in range(7):
        rr=4+w*7+d
        cell(cy,rr,1,w+1,font=BF); cell(cy,rr,2,DIAS[d],font=BF)
        for i in range(4):
            v="FOLGA" if d in order[(i+w)%4] else ("Turno 1" if i in A else "Turno 2")
            cell(cy,rr,3+i,v,bg=YEL,font=INF); dv_c.add(cy.cell(rr,3+i))
        for i in (4,5):
            v="FOLGA" if d in (5,6) else "Cerca"
            cell(cy,rr,3+i,v,bg=YEL,font=INF); dv_c.add(cy.cell(rr,3+i))
        cell(cy,rr,3+NP,f'=COUNTIF(C{rr}:F{rr},"<>FOLGA")')
        cell(cy,rr,4+NP,f'=COUNTIF(C{rr}:F{rr},"Turno 1")'); cell(cy,rr,5+NP,f'=COUNTIF(C{rr}:F{rr},"Turno 2")')
last=4+27
cy.conditional_formatting.add(f"C4:H{last}",CellIsRule(operator="equal",formula=['"FOLGA"'],fill=fill(VD)))
cy.conditional_formatting.add(f"C4:H{last}",CellIsRule(operator="equal",formula=['"Turno 1"'],fill=fill(AM)))
cy.conditional_formatting.add(f"C4:H{last}",CellIsRule(operator="equal",formula=['"Turno 2"'],fill=fill(CL)))
cy.conditional_formatting.add(f"I4:K{last}",CellIsRule(operator="lessThan",formula=['1'],fill=fill(VM)))
r=last+2
cy.cell(r,1,"CONFERÊNCIA POR VAQUEIRO (4 semanas)").font=BF; r+=1
head(cy,r,["","Conferência"]+[None]*4); 
for j in range(4): cy.cell(r,3+j,f"=CONFIG!A{5+j}")
checks=[("Folgas no ciclo (tem que ser 8)",lambda col:f'=COUNTIF({col}4:{col}{last},"FOLGA")'),
        ("Domingos de folga (mín. 1)",lambda col:f'=COUNTIFS($B$4:$B${last},"Dom",{col}4:{col}{last},"FOLGA")')]
for k,(lab,fn) in enumerate(checks):
    rr=r+1+k; cell(cy,rr,2,lab,al=LEFT)
    for j in range(4): col=L(3+j); cell(cy,rr,3+j,fn(col))
cy.column_dimensions["A"].width=9; cy.column_dimensions["B"].width=28
for j in range(NP+3): cy.column_dimensions[L(3+j)].width=13
cy.freeze_panes="C4"

# ---------------- ESCALA ----------------
es=wb.create_sheet("ESCALA 2027")
title(es,"ESCALA DO ANO – quem trabalha e quem folga em cada dia","Calcula sozinha a partir do CICLO e da data de início (CONFIG). Não precisa digitar nada aqui.")
head(es,4,["Data","Dia","Semana do ciclo"]+[None]*NP+["Vaqueiros no dia"])
for j in range(NP): es.cell(4,4+j,f"=CONFIG!A{5+j}")
E0=5; E1=E0+NDAYS-1
for k in range(NDAYS):
    rr=E0+k
    cell(es,rr,1,f"={INI}+{k}",fmt="dd/mm/yyyy"); cell(es,rr,2,"="+DIA_F.format(c=f"A{rr}"))
    cell(es,rr,3,f"=INT(MOD(A{rr}-{INI},28)/7)+1")
    for j in range(NP):
        cl=L(3+j); cell(es,rr,4+j,f"=INDEX(CICLO!{cl}$4:{cl}$31,MOD($A{rr}-{INI},28)+1)")
    cell(es,rr,4+NP,f'=COUNTIF(D{rr}:G{rr},"<>FOLGA")')
rng=f"D{E0}:{L(3+NP)}{E1}"
es.conditional_formatting.add(rng,CellIsRule(operator="equal",formula=['"FOLGA"'],fill=fill(VD)))
es.conditional_formatting.add(rng,CellIsRule(operator="equal",formula=['"Turno 1"'],fill=fill(AM)))
es.conditional_formatting.add(rng,CellIsRule(operator="equal",formula=['"Turno 2"'],fill=fill(CL)))
es.conditional_formatting.add(f"A{E0}:B{E1}",FormulaRule(formula=[f'$B{E0}="Dom"'],font=Font(name=F,bold=True,color="C00000")))
es.column_dimensions["A"].width=12; es.column_dimensions["B"].width=7; es.column_dimensions["C"].width=10
for j in range(NP+1): es.column_dimensions[L(4+j)].width=13
es.freeze_panes="D5"; es.auto_filter.ref=f"A4:{L(4+NP)}{E1}"

# ---------------- PONTO ----------------
pt=wb.create_sheet("PONTO")
title(pt,"PONTO DIÁRIO – lance todo dia","Filtre a Data de hoje. Preencha a SITUAÇÃO (amarelo). Horários já vêm do turno – digite por cima se for diferente.")
cols=["Data","Dia","Funcionário","Nome","Previsto","SITUAÇÃO","Entrada","Saída almoço","Volta almoço","Saída","Horas trabalhadas","Horas normais","Hora extra","Dias seguidos","ALERTA","Serviço / local","Observação"]
head(pt,4,cols)
P0=5; P1=P0+NDAYS*NP-1
R=lambda c:f"${c}${P0}:${c}${P1}"
dv=DataValidation(type="list",formula1='"Trabalhou,Folga,Folga trabalhada,Falta,Atestado,Férias"',allow_blank=True)
dv.error="Escolha da lista"; dv.prompt="Escolha a situação do dia"; pt.add_data_validation(dv)
dv.add(f"F{P0}:F{P1}")
for k in range(NDAYS*NP):
    rr=P0+k; d=k//NP; p=k%NP
    cell(pt,rr,1,f"={INI}+{d}",fmt="dd/mm/yyyy")
    cell(pt,rr,2,"="+DIA_F.format(c=f"A{rr}"))
    cell(pt,rr,3,f"=CONFIG!$A${5+p}")
    cell(pt,rr,4,f'=IF(CONFIG!$B${5+p}="",C{rr},CONFIG!$B${5+p})',al=LEFT)
    cell(pt,rr,5,f"=INDEX('ESCALA 2027'!$D${E0}:${L(3+NP)}${E1},MATCH(A{rr},'ESCALA 2027'!$A${E0}:$A${E1},0),MATCH(C{rr},'ESCALA 2027'!$D$4:${L(3+NP)}$4,0))")
    cell(pt,rr,6,None,bg=YEL,font=INF)
    for j,src in enumerate("BCDE"):
        cell(pt,rr,7+j,f'=IFERROR(INDEX(CONFIG!${src}$15:${src}$17,MATCH($E{rr},CONFIG!$A$15:$A$17,0)),"")',fmt="hh:mm",bg=YEL,font=INF)
    W=f'OR(F{rr}="Trabalhou",F{rr}="Folga trabalhada")'
    cell(pt,rr,11,f"=IF({W},IFERROR((H{rr}-G{rr})+(J{rr}-I{rr}),0),0)",fmt="[h]:mm")
    cell(pt,rr,12,f"=MIN(K{rr},{H_DIA})",fmt="[h]:mm")
    cell(pt,rr,13,f"=MAX(0,K{rr}-{H_DIA})",fmt="[h]:mm")
    lastoff=f'_xlfn.MAXIFS({R("A")},{R("C")},C{rr},{R("A")},"<"&A{rr},{R("F")},"<>Trabalhou",{R("F")},"<>Folga trabalhada")'
    cnt=f'COUNTIFS({R("C")},C{rr},{R("A")},"<="&A{rr},{R("F")},"Trabalhou")+COUNTIFS({R("C")},C{rr},{R("A")},"<="&A{rr},{R("F")},"Folga trabalhada")'
    cell(pt,rr,14,f'=IF({W},IF({lastoff}=0,{cnt},A{rr}-{lastoff}),"")',fmt="0")
    alerta=(f'=TRIM(IF(N{rr}="","",IF(N{rr}>{MAXD},"⚠ "&N{rr}&" dias seguidos – dar folga",""))'
            f'&IF(F{rr}="Folga trabalhada"," ⚠ Folga trabalhada: dar outra folga ou pagar em dobro","")'
            f'&IF(AND(E{rr}="FOLGA",F{rr}="Trabalhou")," ⚠ Era folga: marcar Folga trabalhada","")'
            f'&IF(M{rr}>TIME(2,0,0)," ⚠ Mais de 2h extras no dia",""))')
    cell(pt,rr,15,alerta,al=LEFT,font=Font(name=F,size=9,bold=True,color="C00000"))
    cell(pt,rr,16,None,bg=YEL,font=INF,al=LEFT); cell(pt,rr,17,None,bg=YEL,font=INF,al=LEFT)
pt.conditional_formatting.add(f"E{P0}:E{P1}",CellIsRule(operator="equal",formula=['"FOLGA"'],fill=fill(VD)))
pt.conditional_formatting.add(f"E{P0}:E{P1}",CellIsRule(operator="equal",formula=['"Turno 1"'],fill=fill(AM)))
pt.conditional_formatting.add(f"E{P0}:E{P1}",CellIsRule(operator="equal",formula=['"Turno 2"'],fill=fill(CL)))
pt.conditional_formatting.add(f"O{P0}:O{P1}",FormulaRule(formula=[f'LEN($O{P0})>0'],fill=fill(VM)))
pt.conditional_formatting.add(f"A{P0}:Q{P1}",FormulaRule(formula=[f'$C{P0}="Vaqueiro A"'],border=Border(top=Side(style="medium",color=AZ))))
for col,w in zip("ABCDEFGHIJKLMNOPQ",(11,6,12,16,10,15,9,9,9,9,10,9,9,8,34,30,22)): pt.column_dimensions[col].width=w
pt.row_dimensions[4].height=30
pt.freeze_panes="F5"; pt.auto_filter.ref=f"A4:Q{P1}"

# ---------------- RESUMO SEMANAL ----------------
rs=wb.create_sheet("RESUMO SEMANAL")
title(rs,"RESUMO SEMANAL – horas e folgas","Alerta vermelho: passou do limite de horas normais da semana ou semana completa com menos de 2 folgas.")
for c_,h in zip(range(1,5),["Semana","Início","Fim","Limite (h)"]):
    cell(rs,4,c_,h,font=HF,bg=AZ); rs.merge_cells(start_row=4,start_column=c_,end_row=5,end_column=c_)
sub=["Horas normais","Horas extras","Folgas","Alerta"]
for p in range(NP):
    c0=5+p*4
    rs.cell(4,c0,f"=CONFIG!A{5+p}"); 
    for j in range(4):
        x=rs.cell(4,c0+j); x.font=HF; x.fill=fill(AZ); x.alignment=CEN; x.border=BD
    rs.merge_cells(start_row=4,start_column=c0,end_row=4,end_column=c0+3)
    head(rs,5,sub,start=c0)
NW=NDAYS//7
for w in range(NW):
    rr=6+w
    cell(rs,rr,1,w+1,font=BF); cell(rs,rr,2,f"={INI}+{7*w}",fmt="dd/mm/yyyy"); cell(rs,rr,3,f"=B{rr}+6",fmt="dd/mm/yyyy")
    cell(rs,rr,4,f"=IF(B{rr}>={DMUD},{LIM2},{LIM1})")
    for p in range(NP):
        c0=5+p*4; code=f"CONFIG!$A${5+p}"
        crit=f'PONTO!{R("C")},{code},PONTO!{R("A")},">="&$B{rr},PONTO!{R("A")},"<="&$C{rr}'
        cell(rs,rr,c0,f"=SUMIFS(PONTO!{R('L')},{crit})",fmt="[h]:mm")
        cell(rs,rr,c0+1,f"=SUMIFS(PONTO!{R('M')},{crit})",fmt="[h]:mm")
        cell(rs,rr,c0+2,f'=COUNTIFS({crit},PONTO!{R("F")},"Folga")')
        filled=f'COUNTIFS({crit},PONTO!{R("F")},"<>")'
        a,b,c_=L(c0),L(c0+1),L(c0+2)
        cell(rs,rr,c0+3,f'=IF({a}{rr}*24>$D{rr}+0.001,"⚠ passou de "&$D{rr}&"h",IF(AND({filled}>=7,{c_}{rr}<2),"⚠ menos de 2 folgas",""))',
             font=Font(name=F,size=9,bold=True,color="C00000"),al=LEFT)
        rs.conditional_formatting.add(f"{L(c0+3)}6:{L(c0+3)}{5+NW}",FormulaRule(formula=[f'LEN({L(c0+3)}6)>0'],fill=fill(VM)))
rs.column_dimensions["A"].width=8; rs.column_dimensions["B"].width=11; rs.column_dimensions["C"].width=11; rs.column_dimensions["D"].width=8
for p in range(NP):
    for j,w in enumerate((10,9,7,18)): rs.column_dimensions[L(5+p*4+j)].width=w
rs.freeze_panes="E6"

# ---------------- RESUMO MENSAL ----------------
rm=wb.create_sheet("RESUMO MENSAL")
title(rm,"RESUMO MENSAL – para passar para o RH / folha","Totais do mês por pessoa, a partir do que foi lançado no PONTO.")
head(rm,4,["Funcionário","Item"]+[None]*12)
for m in range(12):
    c=rm.cell(4,3+m,f"=DATE(YEAR({INI}),{m+1},1)"); c.number_format="mmm/yy"
items=[("Dias trabalhados",lambda crit:f'=COUNTIFS({crit},PONTO!{R("F")},"Trabalhou")+COUNTIFS({crit},PONTO!{R("F")},"Folga trabalhada")',"0"),
("Folgas",lambda crit:f'=COUNTIFS({crit},PONTO!{R("F")},"Folga")',"0"),
("Folgas trabalhadas (pagar dobro ou compensar)",lambda crit:f'=COUNTIFS({crit},PONTO!{R("F")},"Folga trabalhada")',"0"),
("Domingos trabalhados",lambda crit:f'=COUNTIFS({crit},PONTO!{R("B")},"Dom",PONTO!{R("F")},"Trabalhou")+COUNTIFS({crit},PONTO!{R("B")},"Dom",PONTO!{R("F")},"Folga trabalhada")',"0"),
("Domingos de folga",lambda crit:f'=COUNTIFS({crit},PONTO!{R("B")},"Dom",PONTO!{R("F")},"Folga")',"0"),
("Faltas",lambda crit:f'=COUNTIFS({crit},PONTO!{R("F")},"Falta")',"0"),
("Atestados",lambda crit:f'=COUNTIFS({crit},PONTO!{R("F")},"Atestado")',"0"),
("Horas normais",lambda crit:f'=SUMIFS(PONTO!{R("L")},{crit})',"[h]:mm"),
("Horas extras (50%)",lambda crit:f'=SUMIFS(PONTO!{R("M")},{crit})',"[h]:mm")]
r=5
for p in range(NP):
    for k,(lab,fn,f_) in enumerate(items):
        rr=r+k
        cell(rm,rr,1,f"=CONFIG!A{5+p}" if k==0 else None,font=BF,bg=CZ if p%2 else None)
        cell(rm,rr,2,lab,al=LEFT,bg=CZ if p%2 else None)
        for m in range(12):
            mc=f"{L(3+m)}$4"
            crit=f'PONTO!{R("C")},CONFIG!$A${5+p},PONTO!{R("A")},">="&{mc},PONTO!{R("A")},"<"&DATE(YEAR({mc}),MONTH({mc})+1,1)'
            cell(rm,rr,3+m,fn(crit),fmt=f_,bg=CZ if p%2 else None)
    rm.merge_cells(start_row=r,start_column=1,end_row=r+len(items)-1,end_column=1)
    r+=len(items)
rm.column_dimensions["A"].width=14; rm.column_dimensions["B"].width=40
for m in range(12): rm.column_dimensions[L(3+m)].width=9
rm.freeze_panes="C5"

for s in wb.worksheets:
    s.sheet_view.showGridLines=False
wb.save(OUT); print("ok",P1)
