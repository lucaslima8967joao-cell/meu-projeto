"""Planilha do inventário da farmácia (02/12/2026) a partir da contagem lançada."""
import re,calendar,collections,openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.page import PageMargins
src=open('farmacia_contagem_2026-12-02.py').read()
P=eval(src[src.index('P=[')+2:src.index('\n]\n')+2],{'M':'Medicamento','E':'Equipamento/Material'})
GR=['Antibióticos']*12+['Tristeza parasitária']*3+['Anti-inflamatórios e analgésicos']*3+['Vitaminas e minerais']*8+['Parto']*2+['Cálcio e soros']*3+['Vermes e parasitas']*6+['IATF']*6+['Digestivo / ruminante']*2+['Outros']*2+['Uso externo / mata bicheira']*8+['Materiais e equipamentos']*14
assert len(GR)==len(P),(len(GR),len(P))
L=[dict(g=g,n=p[0],q=p[3],u=p[2],v=p[4],d=p[5]) for g,p in zip(GR,P)]
L.append(dict(g='Materiais e equipamentos',n='Bainha de inseminação',q=2000,u='un',v=None,d='40 pacotes x 50'))
L+= [dict(g='Brincos',n='Brinco de identificação amarelo (Fockink / Allflex Linha Ultra)',q=31,u='caixa',v=None,d='Marca de cada caixa e brincos por caixa a confirmar'),
     dict(g='Brincos',n='Brinco BHL/JUR branco (Allflex)',q=525,u='conjunto',v=None,d='21 caixas x 25 conjuntos'),
     dict(g='Brincos',n='Top Tag 180 (brinco inseticida)',q=990,u='brinco',v=None,d='45 sachês x 10 + 27 caixas x 20 · fabricação MAR/23 · validade a confirmar')]
hoje='2026-12-02'
def fim(m,a): return f'{a}-{m:02d}-{calendar.monthrange(a,m)[1]:02d}'
for x in L:
  if not x['v']: x['val']='não informada'; x['st']='Sem validade'
  else:
    f=fim(*x['v']); x['val']=f"{x['v'][0]:02d}/{x['v'][1]}"
    x['st']='VENCIDO' if f<hoje else 'Vence em até 90 dias' if f<='2027-03-02' else 'OK'
cores={'VENCIDO':'F8CBAD','Vence em até 90 dias':'FFF2A8','OK':'E2F0D9','Sem validade':'EDEDED'}
fino=Side(style='thin',color='BFBFBF'); B=Border(top=fino,bottom=fino,left=fino,right=fino)
def cab(sh,n,sub):
  L_=openpyxl.utils.get_column_letter(n)
  sh.append(['FAZENDA AGROPECUÁRIA SANTA ADRIANA II']); sh.merge_cells(f'A1:{L_}1'); c=sh['A1']; c.font=Font(bold=True,size=20,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F5F3A'); c.alignment=Alignment(horizontal='center',vertical='center'); sh.row_dimensions[1].height=40
  sh.append(['Inventário da Farmácia · '+sub+' · 02/12/2026']); sh.merge_cells(f'A2:{L_}2'); sh['A2'].font=Font(bold=True,size=13,color='1F5F3A'); sh['A2'].alignment=Alignment(horizontal='center')
wb=openpyxl.Workbook(); ws=wb.active; ws.title='Inventário'
ws.append(['FAZENDA AGROPECUÁRIA SANTA ADRIANA II']); ws.merge_cells('A1:G1'); ws['A1'].font=Font(bold=True,size=26,color='FFFFFF'); ws['A1'].fill=PatternFill('solid',fgColor='1F5F3A'); ws['A1'].alignment=Alignment(horizontal='center',vertical='center'); ws.row_dimensions[1].height=48
ws.append(['Inventário da Farmácia']); ws.merge_cells('A2:G2'); ws['A2'].font=Font(bold=True,size=16,color='1F5F3A'); ws['A2'].alignment=Alignment(horizontal='center'); ws.row_dimensions[2].height=26
ws.append([f'Contagem de 02/12/2026 · {len(L)} itens · lançado no sistema de gestão']); ws.merge_cells('A3:G3'); ws['A3'].font=Font(italic=True,color='595959'); ws['A3'].alignment=Alignment(horizontal='center')
H=['Grupo','Produto','Quantidade','Unidade','Validade','Situação','Observação']
ws.append(H)
for i,c in enumerate(H,1):
  x=ws.cell(4,i); x.font=Font(bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='305496'); x.alignment=Alignment(horizontal='center'); x.border=B
grupo=None
for x in L:
  if x['g']!=grupo:
    grupo=x['g']; ws.append([grupo]); r=ws.max_row
    for i in range(1,8): ws.cell(r,i).fill=PatternFill('solid',fgColor='D9E1F2'); ws.cell(r,i).font=Font(bold=True)
  ws.append([x['g'],x['n'],x['q'],x['u'],x['val'],x['st'],x['d']]); r=ws.max_row
  for i in range(1,8):
    ws.cell(r,i).border=B
    if i in (3,4,5): ws.cell(r,i).alignment=Alignment(horizontal='center')
  ws.cell(r,6).fill=PatternFill('solid',fgColor=cores[x['st']]); ws.cell(r,6).font=Font(bold=x['st']!='OK')
for col,w in zip('ABCDEFG',[26,44,11,10,13,20,60]): ws.column_dimensions[col].width=w
ws.freeze_panes='A5'; ws.print_title_rows='4:4'; ws.page_setup.orientation='landscape'; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.page_margins=PageMargins(left=.3,right=.3,top=.4,bottom=.4)
for nome,filtro in [('Vencidos',lambda x:x['st']=='VENCIDO'),('Vencem em 90 dias',lambda x:x['st']=='Vence em até 90 dias')]:
  s=wb.create_sheet(nome); cab(s,5,nome); s.append(['Grupo','Produto','Quantidade','Unidade','Validade']); [setattr(c,'font',Font(bold=True)) for c in s[s.max_row]]
  for x in L:
    if filtro(x): s.append([x['g'],x['n'],x['q'],x['u'],x['val']])
  for col,w in zip('ABCDE',[26,44,11,10,12]): s.column_dimensions[col].width=w
r=wb.create_sheet('Resumo'); cab(r,4,'Resumo'); r.append(['Grupo','Itens','Vencidos','Vencem em 90 dias']); [setattr(c,'font',Font(bold=True)) for c in r[r.max_row]]
for g in dict.fromkeys(x['g'] for x in L):
  it=[x for x in L if x['g']==g]; r.append([g,len(it),sum(x['st']=='VENCIDO' for x in it),sum(x['st']=='Vence em até 90 dias' for x in it)])
r.append(['TOTAL',len(L),sum(x['st']=='VENCIDO' for x in L),sum(x['st']=='Vence em até 90 dias' for x in L)]); [setattr(c,'font',Font(bold=True)) for c in r[r.max_row]]
r.column_dimensions['A'].width=34
wb.save('Inventario_Farmacia_2026-12-02.xlsx')
print(len(L), collections.Counter(x['st'] for x in L))
