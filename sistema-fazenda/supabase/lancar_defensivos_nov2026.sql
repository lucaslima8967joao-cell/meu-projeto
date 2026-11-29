-- Lança no Estoque os defensivos/insumos do levantamento do depósito (nov/2026).
-- Cola tudo no Supabase > SQL Editor e clica em Run. Pode rodar mais de uma vez sem duplicar.

insert into public.insumos (nome, categoria, unidade, obs) values
  ('Clorpirifós Fersol 480 EC', 'Defensivo',       'L',  'Inseticida. Ameribras, MAPA 07097. Tambor 20 L.'),
  ('Calaris',                   'Defensivo',       'L',  'Herbicida (mesotriona + atrazina). Syngenta, MAPA 09419. Tambor 20 L.'),
  ('Prefer',                    'Defensivo',       'L',  'Herbicida dessecante (glufosinato). Albaugh, MAPA 36322. Tambor 20 L. Conferir se está no depósito ou na sede do Retiro.'),
  ('Jaguar Ultra-S',            'Defensivo',       'L',  'Herbicida para pastagem (2,4-D + aminopiralide). Corteva, MAPA 05720. Tambor 20 L.'),
  ('Metarril WP E9',            'Defensivo',       'kg', 'Inseticida biológico (Metarhizium). Koppert, MAPA 06605. Pacote 1 kg.'),
  ('Camp-Max',                  'Outro',           'L',  'Adjuvante para calda. Prentiss. Galão 5 L.'),
  ('Concorde',                  'Adubo/Corretivo', 'L',  'Fertilizante foliar (aminoácidos). Compass Minerals/ICL. Balde 20 L. Validade: 3 anos da fabricação.')
on conflict (nome) do nothing;

-- Contagem (inventário) de 28/11/2026: o saldo de cada produto passa a ser esta quantidade.
insert into public.insumo_movimentos (insumo_id, data, tipo, quantidade, validade, responsavel_texto, obs)
select i.id, date '2026-11-28', 'Inventário', v.qtd, v.validade, 'Levantamento do depósito', v.obs
from (values
  ('Clorpirifós Fersol 480 EC', 100::numeric, date '2024-07-31', '5 tambores de 20 L. Vencido.'),
  ('Calaris',                   140,          date '2024-10-31', '7 tambores de 20 L. Vencido.'),
  ('Prefer',                    20,           date '2028-08-31', '1 tambor de 20 L.'),
  ('Jaguar Ultra-S',            20,           date '2028-11-30', '1 tambor de 20 L.'),
  ('Metarril WP E9',            30,           date '2024-07-02', '30 pacotes de 1 kg (13 bons, 17 empedrados). Vencido.'),
  ('Camp-Max',                  110,          date '2027-08-31', '22 galões de 5 L.'),
  ('Concorde',                  50,           null,              '2 baldes cheios + 1 pela metade. Conferir data de fabricação.')
) as v(nome, qtd, validade, obs)
join public.insumos i on i.nome = v.nome
where not exists (
  select 1 from public.insumo_movimentos m
  where m.insumo_id = i.id and m.tipo = 'Inventário' and m.data = date '2026-11-28'
);

-- Confere o resultado:
select nome, categoria, saldo, unidade from public.v_insumos
where nome in ('Clorpirifós Fersol 480 EC','Calaris','Prefer','Jaguar Ultra-S','Metarril WP E9','Camp-Max','Concorde')
order by nome;
