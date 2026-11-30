"""Lança a 1ª IA das novilhas super precoce (30/11/2026). Uso: python3 importar_ia.py <anon_key>"""
import json,sys,uuid,collections,ssl,urllib.request
A=sys.argv[1]; U='https://sbzhptjphnowdbeqsxnx.supabase.co/rest/v1/rpc/assistente_executar'
ctx=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
def rpc(acao,dados):
  r=urllib.request.Request(U,json.dumps({'p_acao':acao,'p_dados':dados}).encode(),{'apikey':A,'Authorization':'Bearer '+A,'Content-Type':'application/json'})
  try: return json.load(urllib.request.urlopen(r,context=ctx,timeout=120))
  except urllib.error.HTTPError as e: raise SystemExit('ERRO: '+e.read().decode())
L=[l.rstrip('\n').split('|') for l in open('ia_super_precoce_2026-11-30.txt') if l.strip() and not l.startswith('#')]
c=rpc('contexto',{}); faz=c['fazendas'][0]['id']
for n in {x[0] for x in L}:
  if rpc('buscar_animal',{'numero':n}): raise SystemExit('já existe animal '+n+' - revisar')
ani={}; rep=[]
for n,part,obs in L:
  o=obs.lstrip('?')
  if n in ani:
    ani[n]['obs']+=' CONFERIR: número aparece 2 vezes na ficha da IA ('+o+').'; continue
  vaca='(vaca)' in o
  ani[n]=dict(id=str(uuid.uuid4()),fazenda_id=faz,controle=n,sexo='F',especie='Bovino',matriz=True,
    categoria='Vaca acima de 36 m' if vaca else 'Novilha 13-24 m',
    obs=('Vaca' if vaca else 'Novilha super precoce')+' cadastrada pela ficha da 1ª IA de 30/11/2026 (data de nascimento não informada).'+(' CONFERIR: '+o+'.' if obs.startswith('?') else (' Ficha: '+o+'.' if o else '')))
  rep.append(dict(animal_id=ani[n]['id'],data='2026-11-30',tipo='Inseminação',touro_semen='CHUMBO DA ELGE (200NE6744, Nelore PO) · partida '+part,
    protocolo='IATF 1ª IA novilhas super precoce (D0 21/11, D7 28/11) · GnRH na IA',obs='Ficha da IA 30/11/2026, 08:30-10:15.'+(' '+o+'.' if o else '')))
print('animais',rpc('inserir',{'tabela':'animais','linhas':list(ani.values())})['ids'].__len__())
print('inseminações',rpc('inserir',{'tabela':'reproducao','linhas':rep})['ids'].__len__())
p=collections.Counter(x[1] for x in L)
r=rpc('atualizar',{'tabela':'tarefas','id':'d6781d89-22e1-46d3-87c8-6644164a9372','campos':{'obs_execucao':
 f'30/11/2026, 08:30 às 10:15. Touro CHUMBO DA ELGE (200NE6744, Nelore PO). Todas com GnRH. {len(L)} inseminações na ficha ({len(ani)} animais diferentes: 7359 e 6893 aparecem 2 vezes). Doses usadas: {len(L)+1} ({len(L)} + 1 dose perdida). Partida 100826: {p["100826"]} doses; partida 280726: {p["280726"]} doses (+1 perdida, partida 100826). Anotado "não respondeu": 7181 e 6906. 1686 anotada como vaca.'}})
print(r['titulo'],'|',r['obs_execucao'])
print('animais ativos agora:',rpc('contexto',{})['animais_ativos'])
