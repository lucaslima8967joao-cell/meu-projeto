"""Importa as folhas de nascimentos 2026 no sistema (via Assistente).
Uso: python3 importar.py <anon_key> [--gravar]   (sem --gravar só mostra a prévia)"""
import json, sys, uuid, collections, ssl, urllib.request
A=sys.argv[1]; GRAVAR='--gravar' in sys.argv
U='https://sbzhptjphnowdbeqsxnx.supabase.co/rest/v1/rpc/assistente_executar'
ctx=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
def rpc(acao,dados):
  r=urllib.request.Request(U,json.dumps({'p_acao':acao,'p_dados':dados}).encode(),{'apikey':A,'Authorization':'Bearer '+A,'Content-Type':'application/json'})
  try: return json.load(urllib.request.urlopen(r,context=ctx,timeout=120))
  except urllib.error.HTTPError as e: raise SystemExit('ERRO: '+e.read().decode())
L=[l.rstrip('\n').split('|') for l in open('transcricao_2026.txt') if l.strip() and not l.startswith('#')]
MES={'07':('Julho/2026','2026-07-15'),'08':('Agosto/2026','2026-08-15'),'09':('Setembro/2026','2026-09-15'),'10':('Outubro/2026','2026-10-15'),'??':('mês não anotado na folha (provável novembro/2026)','2026-11-15')}
SEM_LIGAR={'8026','8599','8081','8022','8293','8605'}   # número da mãe ilegível/inexistente: não liga a nenhuma vaca
ctxt=rpc('contexto',{}); faz=ctxt['fazendas'][0]['id']
assert ctxt['animais_ativos']==0, 'já existem animais cadastrados - revisar antes de importar'
usos=collections.defaultdict(list)
for a,m,s,mm,o in L:
  if m and a not in SEM_LIGAR: usos[m].append(a)
maes={}
for m,filhos in usos.items():
  obs=['Matriz cadastrada a partir das folhas "Nascimentos 2026" (filho(s): '+', '.join(filhos)+').']
  linhas=[x for x in L if x[0] in filhos]
  if any('Primípara' in x[4] or 'Prim' in x[4] for x in linhas): obs.append('Anotada como primípara.')
  if any('CHIP' in x[4] for x in linhas): obs.append('Número anotado na folha como CHIP.')
  if any(x[4].startswith('?') for x in linhas): obs.append('CONFERIR o número desta matriz (anotação duvidosa na folha).')
  if len(filhos)>1: obs.append('CONFERIR: aparece como mãe de '+str(len(filhos))+' bezerros (gêmeos, número repetido ou erro).')
  maes[m]=dict(id=str(uuid.uuid4()),fazenda_id=faz,controle=m,sexo='F',matriz=True,especie='Bovino',categoria='Vaca acima de 36 m',obs=' '.join(obs))
bez=[]; nasc=[]
for a,m,s,mm,o in L:
  ob=o.lstrip('?'); raca='NEL' if ob.upper().startswith('NE') else 'Angus' if (ob.upper().startswith('AN') or 'ANGUS' in ob.upper()) else None
  mes,data=MES[mm]; mae=maes.get(m) if a not in SEM_LIGAR else None
  t=['Folha "Nascimentos 2026" - '+mes+'; data de nascimento APROXIMADA (dia 15), a folha só traz o mês.']
  t.append('Mãe anotada: '+(m or 'sem número')+'.')
  if ob: t.append('Folha: '+ob+'.')
  if raca is None: t.append('Raça não anotada na folha.')
  if o.startswith('?') or a in SEM_LIGAR: t.append('CONFERIR na folha.')
  if mae and len(usos[m])>1: t.append('CONFERIR: a mãe '+m+' aparece também no '+', '.join(x for x in usos[m] if x!=a)+'.')
  i=str(uuid.uuid4())
  bez.append(dict(id=i,fazenda_id=faz,controle=a,sexo=s,raca=raca,nascimento=data,especie='Bovino',categoria='Bezerro' if s=='M' else 'Bezerra',mae_id=mae['id'] if mae else None,obs=' '.join(t)))
  nasc.append(dict(bezerro_id=i,mae_id=mae['id'] if mae else None,data=data,obs='Importado das folhas de nascimentos 2026 ('+mes+').'))
c=collections.Counter((b['sexo'],b['raca']) for b in bez)
print('matrizes',len(maes),'| bezerros',len(bez),'| sem mãe ligada',sum(1 for b in bez if not b['mae_id']),'|',dict(c))
print('exemplo bezerro:',json.dumps(bez[0],ensure_ascii=False)[:600])
print('exemplo matriz :',json.dumps(next(iter(maes.values())),ensure_ascii=False)[:400])
if not GRAVAR: raise SystemExit('prévia (nada gravado)')
def lotes(x,n=200):
  for k in range(0,len(x),n): yield x[k:k+n]
tot=0
for g in lotes(list(maes.values())): tot+=len(rpc('inserir',{'tabela':'animais','linhas':g})['ids'])
print('matrizes gravadas',tot); tot=0
for g in lotes(bez): tot+=len(rpc('inserir',{'tabela':'animais','linhas':[{k:v for k,v in b.items() if v is not None} for b in g]})['ids'])
print('bezerros gravados',tot); tot=0
for g in lotes(nasc): tot+=len(rpc('inserir',{'tabela':'nascimentos','linhas':[{k:v for k,v in b.items() if v is not None} for b in g]})['ids'])
print('nascimentos gravados',tot)
print('animais ativos agora:',rpc('contexto',{})['animais_ativos'])
