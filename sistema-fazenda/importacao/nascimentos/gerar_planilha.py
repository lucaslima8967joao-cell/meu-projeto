"""Gera a planilha de conferência a partir de transcricao_2026.txt."""
import collections, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
L=[l.rstrip('\n').split('|') for l in open('transcricao_2026.txt') if l.strip() and not l.startswith('#')]
mes={'07':'Julho','08':'Agosto','09':'Setembro','10':'Outubro','??':'Não anotado'}
nums=[int(r[0]) for r in L]
assert len(nums)==len(set(nums)), 'animal repetido'
print('linhas',len(L),'de',min(nums),'a',max(nums),'faltando',sorted(set(range(min(nums),max(nums)+1))-set(nums)))
m=collections.defaultdict(list)
for r in L:
  if r[1]: m[r[1]].append(r[0])
amar=PatternFill('solid',fgColor='FFF2A8'); verm=PatternFill('solid',fgColor='F8CBAD'); cab=PatternFill('solid',fgColor='305496')
wb=openpyxl.Workbook(); ws=wb.active; ws.title='Nascimentos 2026'
ws.append(['Animal','Mãe','Sexo','Mês','Raça (anotada)','Observação da folha','CONFERIR'])
duv=[]
for a,mae,s,mm,obs in sorted(L,key=lambda r:int(r[0])):
  o=obs.lstrip('?'); raca=''
  for k,v in [('ANGUS','Angus'),('AN','Angus'),('NE','Nelore')]:
    if o.startswith(k): raca=v; break
  conf=[]
  if obs.startswith('?') or not mae: conf.append(o or 'mãe sem número')
  if mae and len(m[mae])>1: conf.append('mãe '+mae+' aparece também no '+', '.join(x for x in m[mae] if x!=a))
  if 'CHIP' in o: conf.append('mãe pelo chip')
  ws.append([int(a), int(mae) if mae.isdigit() and not mae.startswith('0') else mae, 'Macho' if s=='M' else 'Fêmea', mes[mm], raca, o, '; '.join(conf)])
  if conf:
    duv.append([int(a), mae, 'Macho' if s=='M' else 'Fêmea', mes[mm], '; '.join(conf)])
    for c in ws[ws.max_row]: c.fill=verm if (obs.startswith('?') or not mae) else amar
for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=cab; c.alignment=Alignment(wrap_text=True)
for col,w in zip('ABCDEFG',[9,10,8,11,13,40,50]): ws.column_dimensions[col].width=w
ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
r=wb.create_sheet('Resumo'); r.append(['Mês','Machos','Fêmeas','Total'])
c=collections.Counter((x[3],x[2]) for x in L)
for k in ['07','08','09','10','??']: r.append([mes[k],c[(k,'M')],c[(k,'F')],c[(k,'M')]+c[(k,'F')]]); print(mes[k],c[(k,'M')],c[(k,'F')])
r.append(['TOTAL',sum(x[2]=='M' for x in L),sum(x[2]=='F' for x in L),len(L)])
for cc in r[1]+r[r.max_row]: cc.font=Font(bold=True)
d=wb.create_sheet('Para conferir'); d.append(['Animal','Mãe','Sexo','Mês','O que conferir'])
for x in duv: d.append(x)
for cc in d[1]: cc.font=Font(bold=True)
d.column_dimensions['E'].width=60
wb.save('Nascimentos_2026_conferencia.xlsx')
print('total',len(L),'M',sum(x[2]=='M' for x in L),'F',sum(x[2]=='F' for x in L),'| para conferir',len(duv),'graves',sum(1 for x in L if x[4].startswith('?') or not x[1]),'| mães distintas',len(m),'repetidas',sum(1 for v in m.values() if len(v)>1))
print({k:v for k,v in m.items() if len(v)>1 and any(int(x)<7986 for x in v)})
