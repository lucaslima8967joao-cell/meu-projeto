"""Lança a contagem da farmácia (02/12/2026) passada pelo Lucas. Uso: python3 farmacia_contagem_2026-12-02.py <anon_key>"""
import json,sys,ssl,calendar,urllib.request
A=sys.argv[1]; U='https://sbzhptjphnowdbeqsxnx.supabase.co/rest/v1/rpc/assistente_executar'
ctx=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
def rpc(a,d):
  r=urllib.request.Request(U,json.dumps({'p_acao':a,'p_dados':d}).encode(),{'apikey':A,'Authorization':'Bearer '+A,'Content-Type':'application/json'})
  try: return json.load(urllib.request.urlopen(r,context=ctx,timeout=120))
  except urllib.error.HTTPError as e: raise SystemExit('ERRO: '+e.read().decode())
def fim(m,a): return f'{a}-{m:02d}-{calendar.monthrange(a,m)[1]:02d}'
M='Medicamento'; E='Equipamento/Material'
# nome, categoria, unidade, qtd, (mes,ano) validade ou None, descrição
P=[
# Antibióticos
('Pencivet Plus PPU 50 mL',M,'frasco',12,(1,2028),'Antibiótico · penicilinas · MSD'),
('Cantrimol 30 mL',M,'frasco',9,(11,2029),'Antibiótico + anti-inflamatório · Biogénesis Bagó'),
('Zelotril Plus 100 mL',M,'frasco',2,(2,2027),'Antibiótico · enrofloxacina'),
('Corta Curso 50 mL',M,'frasco',2,(9,2026),'Antibiótico · doxiciclina + benzetimida (diarreia) · Agener União'),
('Borgal 50 mL',M,'frasco',1,(3,2028),'Antibiótico · sulfadoxina + trimetoprima · MSD'),
('Clamoxyl 50 mL',M,'frasco',5,(1,2028),'Antibiótico · amoxicilina · Zoetis'),
('Fortgal Plus 50 mL',M,'frasco',4,(2,2028),'Antibiótico + anti-inflamatório · Agener União'),
('Terracam Plus 50 mL',M,'frasco',2,(7,2027),'Antibiótico · oxitetraciclina + piroxicam · Agener União'),
('Terramicina LA 50 mL',M,'frasco',5,(7,2027),'Antibiótico · oxitetraciclina longa ação · Zoetis'),
('Kinetomax 100 mL',M,'frasco',2,(7,2027),'Antibiótico · enrofloxacina · Elanco'),
('CEF 50 100 mL',M,'frasco',3,(4,2027),'Antibiótico · ceftiofur · Agener União'),
('Terramicina pó solúvel 100 g',M,'pacote',9,(1,2028),'Antibiótico oral · oxitetraciclina · Zoetis'),
# Tristeza parasitária
('Tristezina 20 mL',M,'frasco',1,(7,2027),'Tristeza parasitária · diminazeno + fenazona · UCB'),
('Imizol 15 mL',M,'frasco',3,(10,2027),'Tristeza parasitária · imidocarb · MSD'),
('Ganaseg 30 mL',M,'frasco',7,(7,2027),'Tristeza parasitária · diminazeno'),
# Anti-inflamatórios
('D-500 50 mL',M,'frasco',6,(2,2029),'Analgésico/antitérmico · dipirona · Zoetis'),
('Diuzon 50 mL',M,'frasco',5,(2,2028),'Anti-inflamatório · dexametasona + diurético · Chemitec'),
('Banamine 50 mL',M,'frasco',5,(2,2028),'Anti-inflamatório · flunixina meglumina · MSD'),
# Vitaminas e minerais
('Catosal B12 100 mL',M,'frasco',10,(11,2027),'Vitaminas e minerais · Elanco'),
('Monovin B12 20 mL',M,'frasco',2,(10,2027),'Vitaminas · Bravet'),
('Cobalzan 100 mL',M,'frasco',10,(12,2028),'Antianêmico mineralizante · Bravet'),
('Ferrodex 250 mL',M,'frasco',3,(11,2027),'Ferro injetável'),
('Monovin K 20 mL',M,'frasco',9,(3,2027),'Vitamina K · Bravet'),
('Óleo Canforado 20 mL',M,'frasco',7,(5,2028),'Estimulante · UCB'),
('Bioxan 500 mL',M,'frasco',5,(5,2028),'Composto Vallée · antitóxico/fortificante'),
('LiverTon 100 mL',M,'frasco',17,(9,2027),'Antitóxico/protetor hepático · Vaxxinova'),
# Parto
('OcitoPec 100 mL',M,'frasco',4,(9,2027),'Ocitocina sintética · Vaxxinova'),
('Ocitocina Forte UCB 100 mL',M,'frasco',5,(3,2026),'Ocitocina · UCB'),
# Cálcio / soros
('ValléeCálcio 250 mL',M,'frasco',6,(11,2026),'Cálcio, fósforo, magnésio e glicose · Vallée'),
('Fortemil 500 mL',M,'frasco',3,(3,2027),'Soro energético e hidratante com vitaminas · Ourofino'),
('Calfomag 500 mL',M,'frasco',5,(8,2027),'Cálcio, fósforo, magnésio + 20% dextrose · JA Saúde Animal'),
# Vermes e parasitas
('Thion C 1 L',M,'frasco',5,(7,2027),'Pour-on contra berne e bicheira · fenthion 15% · Agener União'),
('Ripercol L 150F 250 mL',M,'frasco',8,(5,2024),'Vermífugo · levamisol · Zoetis'),
('Dectomax 500 mL',M,'frasco',3,(11,2028),'Endectocida · doramectina · Zoetis'),
('Ivergen Platinum 3,15% 500 mL',M,'frasco',2,(1,2027),'Endectocida · ivermectina 3,15% · Biogénesis Bagó'),
('Solution 3,5% 1 L',M,'frasco',1,(5,2027),'Endectocida · ivermectina 3,5% · MSD'),
('Bov Guard Pour-on 5 L',M,'frasco',3,(1,2027),'Carrapaticida/mosquicida pour-on'),
# IATF
('Gonadiol 100 mL',M,'frasco',40,(4,2029),'IATF · benzoato de estradiol · Zoetis'),
('Ovalyse 100 mL',M,'frasco',5,(7,2028),'IATF · gonadorelina (GnRH) · Zoetis'),
('E.C.P. 10 mL',M,'frasco',119,(5,2029),'IATF · cipionato de estradiol · Zoetis'),
('Ciclase DL 100 mL',M,'frasco',38,(11,2028),'IATF · cloprostenol (prostaglandina) · Zoetis'),
('Sincrogest 50 mL',M,'frasco',3,(7,2029),'IATF · progesterona injetável · Ourofino'),
('Implante de progesterona (IATF)',M,'caixa',15,None,'Dispositivos de IATF. Contagem: 15 caixas, cada uma com 14 unidades de 10 dispositivos (A CONFIRMAR marca e total de dispositivos)'),
# Digestivo
('Blo-trol 150 mL',M,'frasco',2,(7,2028),'Timpanismo (estufado) · Zoetis'),
('Ruminol VTQ 100 mL',M,'frasco',1,(7,2028),'Estimulante ruminal oral · Vetoquinol'),
# Outros
('Verrutrat 20 mL',M,'frasco',4,(4,2025),'Verrugas (papilomatose) · UCB'),
('CB-30 TA 1 L','Limpeza/Desinfetante','frasco',1,None,'Desinfetante · Ourofino · validade não informada'),
# Mata bicheira / uso externo
('Umbicura 250 mL',M,'frasco',8,(12,2027),'Cura de umbigo'),
('Bertac 1 L',M,'frasco',1,(7,2028),'Larvicida (bicheira) · Pearson'),
('Cidental 250 mL',M,'frasco',11,(4,2028),'Spray cicatrizante/bicheira'),
('Ungüento Pearson 250 g',M,'pote',4,(4,2027),'Cicatrizante e repelente · Pearson'),
('Terra-Cortril Spray 125 mL',M,'frasco',2,(1,2028),'Spray · oxitetraciclina + hidrocortisona · Zoetis'),
('Tanidil 200 g',M,'pote',6,(10,2026),'Uso externo / mata bicheira'),
('Tanicid 200 g',M,'pote',6,(7,2027),'Uso externo / mata bicheira · Indubras'),
('Tinta de tatuagem (Tattoo) 50 mL',M,'frasco',12,None,'Tinta para tatuar orelha'),
# Materiais e equipamentos
('Vidro de pistola 5 mL',E,'un',14,None,'Reposição de vidro para pistola dosadora'),
('Vidro de pistola 3 mL',E,'un',4,None,'Reposição de vidro para pistola dosadora'),
('Agulha subcutânea (caixa com 10 pacotes)',E,'caixa',2,None,'2 caixas com 10 pacotes cada'),
('Kit reparo de pistola',E,'jogo',6,None,'1 caixa com 6 jogos'),
('Pistola dosadora nova',E,'un',2,None,''),
('Lápis marcador de brinco',E,'un',1,None,'Novo'),
('Termômetro clínico',E,'un',1,None,''),
('Termômetro de sêmen',E,'un',1,None,''),
('Aplicador de sêmen',E,'un',1,None,''),
('Descongelador de sêmen',E,'un',1,None,''),
('Aplicador de implante (IATF)',E,'un',13,None,''),
('Luva de inseminação descartável',E,'un',200,None,'2 caixas com 100 luvas'),
('Luva de látex (borracha natural)',E,'un',100,None,'1 caixa com 100'),
('Caixa de cirurgia',E,'un',1,None,'Com alguns instrumentos de procedimento'),
]
hoje='2026-12-02'
ex={i['nome'].lower() for i in rpc('contexto',{})['insumos']}
novos=[p for p in P if p[0].lower() not in ex]
ids=rpc('inserir',{'tabela':'insumos','linhas':[{'nome':n,'categoria':c,'unidade':u,'obs':o} for n,c,u,q,v,o in novos]})['ids']
mov=[]
for i,(n,c,u,q,v,o) in zip(ids,novos):
  m={'insumo_id':i,'data':hoje,'tipo':'Inventário','quantidade':q,'obs':'Inventário da farmácia 02/12/2026 (contagem do Lucas).'}
  if v:
    m['validade']=fim(*v)
    if m['validade']<hoje: m['obs']+=' VENCIDO.'
  mov.append(m)
r=rpc('inserir',{'tabela':'insumo_movimentos','linhas':mov})
print('cadastrados',len(ids),'contagens',len(r['ids']),'já existiam',[p[0] for p in P if p not in novos])
print('VENCIDOS:',[(n,f'{v[0]:02d}/{v[1]}') for n,c,u,q,v,o in P if v and fim(*v)<hoje])
print('ATÉ 90 DIAS:',[(n,f'{v[0]:02d}/{v[1]}') for n,c,u,q,v,o in P if v and hoje<=fim(*v)<='2027-03-02'])
