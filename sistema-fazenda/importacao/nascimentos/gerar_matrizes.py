"""Planilha Matrizes x Filhos (nascimentos 2026) a partir de transcricao_2026.txt."""
import collections, re, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.page import PageMargins
L=[l.rstrip('\n').split('|') for l in open('transcricao_2026.txt') if l.strip() and not l.startswith('#')]
MES={'07':'Julho/2026','08':'Agosto/2026','09':'Setembro/2026','10':'Outubro/2026','??':'Mês não anotado'}
cont=collections.Counter(r[1] for r in L if r[1])
def dia(o):
  x=re.search(r'data anotada (\d\d/\d\d)',o); return x.group(1)+'/2026' if x else ''
def raca(o):
  for k,v in [('ANGUS','Angus'),('AN','Angus'),('NE','Nelore')]:
    if o.startswith(k): return v
  return ''
def chave(mae):
  return (0,int(mae)) if mae.isdigit() else (1,0)
linhas=[]
for a,mae,s,mm,obs in L:
  o=obs.lstrip('?'); conf=[]
  if obs.startswith('?') or not mae: conf.append('conferir: '+(o or 'mãe sem número'))
  if mae and cont[mae]>1: conf.append('matriz com 2 filhos na lista')
  linhas.append(dict(mae=mae or '(sem número)', filho=int(a), sexo='Macho' if s=='M' else 'Fêmea', mes=MES[mm], dia=dia(o), raca=raca(o), obs=o, conf='; '.join(conf), grave=obs.startswith('?') or not mae))
azul=PatternFill('solid',fgColor='305496'); amar=PatternFill('solid',fgColor='FFF2A8'); verm=PatternFill('solid',fgColor='F8CBAD'); cinza=PatternFill('solid',fgColor='F2F2F2')
fino=Side(style='thin',color='BFBFBF'); borda=Border(top=fino,bottom=fino,left=fino,right=fino)
COLS=[('Matriz (mãe)',13),('Brinco do bezerro',13),('Sexo',9),('Mês',15),('Data anotada',13),('Raça anotada',12),('Observação da folha',38),('Conferir',34)]
def folha(ws,titulo,dados):
  ws.append([titulo]); ws['A1'].font=Font(bold=True,size=14); ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=len(COLS))
  ws.append(['Fazenda Santa Adriana II · transcrito das folhas "Nascimentos 2026" · '+str(len(dados))+' nascimentos']); ws['A2'].font=Font(italic=True,color='595959')
  ws.merge_cells(start_row=2,start_column=1,end_row=2,end_column=len(COLS))
  ws.append([c for c,_ in COLS])
  for i,(c,w) in enumerate(COLS,1):
    cel=ws.cell(3,i); cel.font=Font(bold=True,color='FFFFFF'); cel.fill=azul; cel.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); cel.border=borda
    ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width=w
  for n,d in enumerate(dados):
    mae=int(d['mae']) if d['mae'].isdigit() and not d['mae'].startswith('0') else d['mae']
    ws.append([mae,d['filho'],d['sexo'],d['mes'],d['dia'],d['raca'],d['obs'],d['conf']])
    fill=verm if d['grave'] else amar if d['conf'] else (cinza if n%2 else None)
    for i in range(1,len(COLS)+1):
      cel=ws.cell(ws.max_row,i); cel.border=borda
      if fill: cel.fill=fill
      if i<=6: cel.alignment=Alignment(horizontal='center')
  ws.freeze_panes='A4'; ws.auto_filter.ref=f'A3:{openpyxl.utils.get_column_letter(len(COLS))}{ws.max_row}'
  ws.print_title_rows='3:3'; ws.page_setup.orientation='landscape'; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
  ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_margins=PageMargins(left=0.4,right=0.4,top=0.5,bottom=0.5)
wb=openpyxl.Workbook()
folha(wb.active,'Matrizes e filhos – por número da matriz',sorted(linhas,key=lambda d:(chave(d['mae']),d['filho']))); wb.active.title='Por matriz'
folha(wb.create_sheet('Por bezerro'),'Matrizes e filhos – por brinco do bezerro',sorted(linhas,key=lambda d:d['filho']))
r=wb.create_sheet('Resumo'); r.append(['Mês','Machos','Fêmeas','Total','Brincos'])
for k,v in MES.items():
  g=[x for x in L if x[3]==k]; ns=[int(x[0]) for x in g]
  r.append([v,sum(x[2]=='M' for x in g),sum(x[2]=='F' for x in g),len(g),f'{min(ns)} a {max(ns)}'])
r.append(['TOTAL',sum(x[2]=='M' for x in L),sum(x[2]=='F' for x in L),len(L),f'{min(int(x[0]) for x in L)} a {max(int(x[0]) for x in L)}'])
ns=sorted(int(x[0]) for x in L); falta=[n for n in range(ns[0],ns[-1]+1) if n not in set(ns)]
r.append(['Brincos sem folha (não recebidos)', (f'{falta[0]} a {falta[-1]} ({len(falta)})' if falta else 'nenhum')])
r.append([]); r.append(['Matrizes diferentes',len(cont)]); r.append(['Matrizes que aparecem em 2 bezerros',sum(1 for v in cont.values() if v>1)])
r.append(['Bezerros sem número de mãe',sum(1 for x in L if not x[1])])
r.append([]); r.append(['Amarelo = matriz aparece em 2 bezerros (pode ser gêmeo, número repetido ou erro).'])
r.append(['Vermelho = número riscado/ilegível ou anotação "verificar" na folha.'])
for c in r[1]+r[6]: c.font=Font(bold=True)
for col,w in zip('ABCDE',[34,10,10,8,16]): r.column_dimensions[col].width=w
d=wb.create_sheet('Para conferir'); folha(d,'Linhas para conferir na folha',sorted([x for x in linhas if x['conf']],key=lambda d:(chave(d['mae']),d['filho'])))
wb.save('Matrizes_e_Filhos_2026.xlsx')
print('ok',len(L),'matrizes',len(cont),'conferir',sum(1 for x in linhas if x['conf']))
