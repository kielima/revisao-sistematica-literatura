"""F73 (Kiê, 2026-11-29): EN 1990 sai da dissertação (norma não consultada; só slides do JRC).
Vida útil por norma conforme a aplicação passa a apoiar-se em fontes com PDF na pasta:
  - edifício / pré-fabricado corrente: ABNT NBR 15575-1:2025, Tab. 25 (p. 59) e Tab. C.5 (p. 81), VUP mínima da estrutura 50 anos;
  - pavimento e aplicação não definida: 50 anos, premissa nossa igual à VUP mínima da NBR 15575-1;
  - ponte e infraestrutura: 100 -> 75 anos, categoria Normal da FHWA (2022b, p. 5) (Kiê: «Sim»).
Altera em dados_fck: col 52 (vida_util_ci_t) e col 58 (vida_util_norma) onde o 100 vinha da norma pela
aplicação; col 55 (vida_util_citacao) só o prefixo da fonte. Colunas 19, 53, 54, 56, 57, 59 intactas.
Depois: recalcular_ci.py e preparar_dados.py.
"""
import openpyxl, csv
X = 'meta_analysis_base.xlsx'
PREF = [
 ('EN 1990 Tab. 2.1 cat. 4 (estruturas de edificios); NBR 15575-1 Tab. C.5 (estrutura, minimo 50)',
  'NBR 15575-1:2025 Tab. 25 p.59 e Tab. C.5 p.81 (estrutura, VUP minima 50) [F73]'),
 ('EN 1990 Tab. 2.1 cat. 4 (estruturas de edificios e correntes)',
  'NBR 15575-1:2025 Tab. C.5 p.81 (estrutura, VUP minima 50; por extensao a pre-fabricado corrente) [F73]'),
 ('EN 1990 Tab. 2.1 cat. 4 (outras estruturas correntes) - por confirmar',
  'premissa nossa: 50 anos = VUP minima da estrutura, NBR 15575-1:2025 Tab. C.5 p.81 (pavimento, por confirmar) [F73]'),
 ('EN 1990 Tab. 2.1 cat. 5 (pontes e outras obras de engenharia civil)',
  'FHWA 2022b p.5: categoria Normal 75 anos (pontes); infraestrutura por extensao [F73]'),
 ('EN 1990 Tab. 2.1 cat. 4 - aplicacao nao definida no estudo, vida util atribuida por nos',
  'premissa nossa: 50 anos = VUP minima da estrutura, NBR 15575-1:2025 Tab. C.5 p.81 - aplicacao nao definida no estudo [F73]'),
]
wb = openpyxl.load_workbook(X); ws = wb['dados_fck']
log = []
for r in range(2, ws.max_row + 1):
    fonte, base, apl = ws.cell(r, 53).value, ws.cell(r, 54).value, ws.cell(r, 56).value
    cit = ws.cell(r, 55).value
    if fonte in ('norma_aplicacao', 'norma_padrao') and isinstance(cit, str):
        for a, b in PREF:
            if cit.startswith(a):
                ws.cell(r, 55).value = b + cit[len(a):]; break
    if apl in ('ponte', 'infraestrutura'):
        if fonte == 'norma_aplicacao' and ws.cell(r, 52).value == 100:
            ws.cell(r, 52).value = 75; log.append((r, 'col52', 100, 75, apl))
        if ws.cell(r, 58).value == 100 and not (base == 'norma' and fonte in ('declarada', 'citada')):
            ws.cell(r, 58).value = 75; log.append((r, 'col58', 100, 75, apl))
wb.save(X)
with open('lotes_vidautil/F73_ALTERACOES_2026-11-29.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['sheet_row', 'coluna', 'antes', 'depois', 'aplicacao']); w.writerows(log)
print(len(log), 'células; col52:', sum(1 for x in log if x[1] == 'col52'), 'col58:', sum(1 for x in log if x[1] == 'col58'))
