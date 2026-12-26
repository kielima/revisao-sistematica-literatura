"""D-101 (21/12/2026): sorteia a amostra da auditoria manual enxuta (semente 20261221)
e grava a planilha cega (para a Kiê) e o gabarito da IA (separado).

Uso: python3 dissertacao/auditoria_manual/sortear_amostra.py <pasta_saida>
"""
import sys, random, csv, os
import openpyxl, pandas as pd
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

SEED = 20261221
OUT = sys.argv[1]
rng = random.Random(SEED)

ws = openpyxl.load_workbook('articles_final.xlsx', read_only=True).worksheets[0]
rows = [(i, r) for i, r in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2)]
st = lambda r: r[19]
e1a = [x for x in rows if st(x[1]) != 'Duplicado' and x[1][35] == 'Aceito' and x[1][36] == 'Aceito']
e1r = [x for x in rows if st(x[1]) != 'Duplicado' and x[1][43] in ('E1_construcao', 'E1_moldavel', 'moldavel')]
e2a = [x for x in rows if x[1][38] == 'Aceito' and x[1][39] == 'Aceito' and st(x[1]) in ('Elegível', 'Revisao')]
e2r = [x for x in rows if x[1][43] in ('E2_resistencia', 'E2_co2') and st(x[1]) == 'Rejeitado']
qa = [x for x in rows if st(x[1]) == 'Elegível' and x[1][52] is not None]

def amostra(pop, n):
    return rng.sample(sorted(pop, key=lambda x: x[0]), n)

s_e1 = amostra(e1a, 15) + amostra(e1r, 15); rng.shuffle(s_e1)
s_e2 = amostra(e2a, 10) + amostra(e2r, 10); rng.shuffle(s_e2)
s_q = amostra(qa, 15)

d = pd.read_csv('metanalise/dados_metanalise.csv')
estudos = sorted(d.estudo.unique()); rng.shuffle(estudos)
pares = []
for e in estudos[:30]:
    sub = d[d.estudo == e].sort_values('obs_id')
    pares.append(sub.iloc[rng.randrange(len(sub))])
fx = openpyxl.load_workbook('meta_analysis_base.xlsx', read_only=True)['dados_fck']
loc = {i: (r[34], r[7]) for i, r in enumerate(fx.iter_rows(min_row=2, values_only=True), start=2)}
byrow = dict(rows)

def meta(r):
    return dict(titulo=r[0], autores=(str(r[1] or '')[:120]), ano=r[3], doi=r[9], pdf=r[10])

wb = openpyxl.Workbook()
B = Font(bold=True); WR = Alignment(wrap_text=True, vertical='top')
AMA = PatternFill('solid', fgColor='FFF2CC')
ins = wb.active; ins.title = 'LEIA PRIMEIRO'
for t in [
    'Auditoria manual das decisões da IA (D-101, semente 20261221)',
    '',
    'Responda sem consultar o banco, a planilha de triagem nem as respostas da IA. As respostas da IA estão noutro arquivo e só são comparadas no fim.',
    'Preencha só as colunas amarelas. Em caso de dúvida, escreva «dúvida» e explique na coluna de nota. Na Etapa 2 não use «dúvida»: se o artigo não deixar claro, marque Rejeitado e explique na nota.',
    '',
    'Sessão 1 (cerca de 1 h): aba S1_Etapa1. 30 artigos. Leia título e resumo e diga se o material é moldável e se é para construção (Aceito/Rejeitado).',
    'Sessão 2 (cerca de 2 h): aba S2_Etapa2. 20 artigos. Abra o PDF e diga se ele tem resistência à compressão (fck) e CO₂ por mistura, pareáveis (Aceito/Rejeitado).',
    'Sessão 3 (cerca de 2 h): aba S3_Pares, 30 pares de 30 estudos (fck em MPa e CO₂ em kg CO₂-eq/m³ da mistura indicada), e aba S3_Qualidade, 15 estudos com os itens QA a QG (0, 0,5 ou 1).',
    '',
    'Critérios, de forma resumida:',
    'E1 moldável: Rejeitado só se o produto final for de catálogo, com forma e dimensões fixas (tijolo, bloco de alvenaria, paver, telha). Nos outros casos, inclusive sem material definido, Aceito. E1 construção: Aceito se tiver relação com a construção civil, mesmo sem função estrutural.',
    'E2: Resistência: Aceito se o artigo traz a resistência à compressão (medida ou classe de projeto) do material que estuda e pelo menos uma mistura chega a 20 MPa. CO₂: Aceito se o artigo traz a emissão em kg de CO₂ ligada à mesma mistura ou sistema, ou os números para calculá-la (por exemplo, o total e o volume de concreto). Só porcentagem, ou só o total do edifício sem o volume de concreto = Rejeitado. Valor de outra fonte vale se for da mesma mistura, ou do fator usado para ela, com a fonte citada. Confira texto, tabelas e figuras. Se mesmo assim o artigo não deixar claro, Rejeitado, com o motivo na nota. Se a resistência for Rejeitado, deixe o CO₂ em branco (não avaliado).',
    'Qualidade: QA unidade funcional clara; QB método de ACV descrito; QC fonte dos dados de inventário; QD vida útil adotada pelo estudo; QE fronteira do sistema declarada; QF par CO₂–resistência na mesma mistura; QG dispersão (IC/DP) publicada.',
    '',
    'Quando terminar uma sessão, salve o arquivo com o mesmo nome e avise o Duet.',
]:
    ins.append([t])
ins.column_dimensions['A'].width = 140
ins['A1'].font = Font(bold=True, size=13)

dv = DataValidation(type='list', formula1='"Aceito,Rejeitado,dúvida"', allow_blank=True)
dvq = DataValidation(type='list', formula1='"0,0.5,1,dúvida"', allow_blank=True)

def aba(nome, cab, linhas, amarelas, larg, val=None):
    s = wb.create_sheet(nome); s.append(cab)
    for c in s[1]: c.font = B
    for l in linhas: s.append(l)
    for i, w in enumerate(larg, start=1): s.column_dimensions[openpyxl.utils.get_column_letter(i)].width = w
    for row in s.iter_rows(min_row=2):
        for c in row: c.alignment = WR
        for j in amarelas: row[j].fill = AMA
    if val is not None:
        s.add_data_validation(val)
        for j in amarelas[:-1]:
            col = openpyxl.utils.get_column_letter(j + 1); val.add(f'{col}2:{col}{len(linhas)+1}')
    s.freeze_panes = 'A2'
    return s

gab = []
L = []
for k, (i, r) in enumerate(s_e1, 1):
    m = meta(r)
    L.append([f'E1-{k:02d}', m['titulo'], m['autores'], m['ano'], r[7], None, None, None])
    gab.append(dict(item=f'E1-{k:02d}', linha=i, estrato='E1_aceito' if (i, r) in e1a else 'E1_rejeitado', ia_moldavel=r[35], ia_construcao=r[36], ia_criterio_saida=r[43]))
aba('S1_Etapa1', ['item', 'título', 'autores', 'ano', 'resumo', 'moldável?', 'construção?', 'nota'], L, [5, 6, 7], [9, 40, 25, 6, 90, 12, 12, 30], dv)

L = []
for k, (i, r) in enumerate(s_e2, 1):
    m = meta(r)
    L.append([f'E2-{k:02d}', m['titulo'], m['autores'], m['ano'], m['doi'], m['pdf'], None, None, None])
    gab.append(dict(item=f'E2-{k:02d}', linha=i, estrato='E2_aceito' if r[38] == 'Aceito' and r[39] == 'Aceito' else 'E2_rejeitado', ia_e2_resistencia=r[38], ia_e2_co2=r[39], ia_criterio_saida=r[43]))
aba('S2_Etapa2', ['item', 'título', 'autores', 'ano', 'DOI', 'PDF (Drive)', 'resistência (fck) pareável?', 'CO₂ pareável?', 'nota'], L, [6, 7, 8], [9, 40, 25, 6, 25, 30, 14, 14, 30],
    DataValidation(type='list', formula1='"Aceito,Rejeitado"', allow_blank=True))

L = []
for k, p in enumerate(pares, 1):
    r = byrow[int(p.estudo)]; m = meta(r)
    L.append([f'P-{k:02d}', p.rotulo, m['titulo'], m['pdf'], p.material, None, None, None])
    gab.append(dict(item=f'P-{k:02d}', linha=int(p.estudo), obs_id=int(p.obs_id), estrato='par_' + p.estrato, ia_fck=p.fck, ia_co2_kg_m3=p.co2_kg_m3, ia_co2_local=loc.get(int(p.obs_id), (None,))[0]))
aba('S3_Pares', ['item', 'estudo', 'título', 'PDF (Drive)', 'mistura (como gravada)', 'fck lido (MPa)', 'CO₂ lido (kg CO₂-eq/m³)', 'nota (tabela/figura, conversão)'], L, [5, 6, 7], [8, 22, 40, 30, 45, 12, 14, 35])

L = []
for k, (i, r) in enumerate(s_q, 1):
    m = meta(r)
    L.append([f'Q-{k:02d}', m['titulo'], m['autores'], m['ano'], m['pdf']] + [None] * 8)
    gab.append(dict(item=f'Q-{k:02d}', linha=i, estrato='qualidade', ia_QA=r[46], ia_QB=r[47], ia_QC=r[48], ia_QD=r[49], ia_QE=r[50], ia_QF=r[51], ia_QG=r[54], ia_total=r[52]))
aba('S3_Qualidade', ['item', 'título', 'autores', 'ano', 'PDF (Drive)', 'QA', 'QB', 'QC', 'QD', 'QE', 'QF', 'QG', 'nota'], L, [5, 6, 7, 8, 9, 10, 11, 12], [8, 40, 25, 6, 30, 7, 7, 7, 7, 7, 7, 7, 30], dvq)

os.makedirs(OUT, exist_ok=True)
wb.save(os.path.join(OUT, 'AUDITORIA_MANUAL_cega_2026-12-21.xlsx'))
cols = sorted({k for g in gab for k in g}, key=lambda c: (c != 'item', c != 'linha', c != 'estrato', c))
os.makedirs(os.path.join(OUT, 'gabarito_ia_nao_abrir'), exist_ok=True)
with open(os.path.join(OUT, 'gabarito_ia_nao_abrir', 'GABARITO_IA_2026-12-21.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(gab)
print(len(s_e1), len(s_e2), len(pares), len(s_q), 'itens:', len(gab))
