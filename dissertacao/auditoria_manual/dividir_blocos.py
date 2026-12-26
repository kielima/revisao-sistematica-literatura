"""D-103 (21/12/2026): divide a planilha cega da auditoria manual (D-101) em blocos pequenos
de 10 a 15 minutos, um arquivo por bloco. A amostra e a semente não mudam.

Uso: python3 dissertacao/auditoria_manual/dividir_blocos.py <pasta_auditoria>
"""
import sys, os, datetime as dt
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

PASTA = sys.argv[1]
mestre = openpyxl.load_workbook(os.path.join(PASTA, 'AUDITORIA_MANUAL_cega_2026-12-21.xlsx'))
# (aba, itens por bloco, o que fazer, minutos por item, lista de respostas)
PLANO = [
    ('S1_Etapa1', 5, 'ler {n} resumos e marcar se o material é moldável e se é para construção', 2, '"Aceito,Rejeitado,dúvida"'),
    ('S2_Etapa2', 2, 'abrir {n} {pdfs} e marcar se cada um tem resistência e CO₂ da mesma mistura', 6, '"Aceito,Rejeitado"'),
    ('S3_Pares', 3, 'abrir {n} {pdfs} e anotar o fck e o CO₂ da mistura indicada', 4, None),
    ('S3_Qualidade', 2, 'abrir {n} {pdfs} e dar 0, 0,5 ou 1 em cada item de qualidade', 7, '"0,0.5,1,dúvida"'),
]
AMA = PatternFill('solid', fgColor='FFF2CC'); B = Font(bold=True); WR = Alignment(wrap_text=True, vertical='top')
COMO = {
    'S1_Etapa1': 'Moldável: Rejeitado só se o produto final for de catálogo, com forma e dimensões fixas (tijolo, bloco de alvenaria, paver, telha). Nos outros casos, inclusive sem material definido, Aceito. Construção: Aceito se tiver relação com a construção civil, mesmo sem função estrutural.',
    'S2_Etapa2': 'Resistência: Aceito se o artigo traz a resistência à compressão (medida ou classe de projeto) do material que estuda e pelo menos uma mistura chega a 20 MPa. CO₂: Aceito se o artigo traz a emissão em kg de CO₂ ligada à mesma mistura ou sistema, ou os números para calculá-la (por exemplo, o total e o volume de concreto). Só porcentagem, ou só o total do edifício sem o volume de concreto = Rejeitado. Valor de outra fonte vale se for da mesma mistura, ou do fator usado para ela, com a fonte citada. Confira texto, tabelas e figuras. Se mesmo assim o artigo não deixar claro, Rejeitado, com o motivo na nota. Se a resistência for Rejeitado, deixe o CO₂ em branco (não avaliado).',
    'S3_Pares': 'fck em MPa e CO₂ em kg CO₂-eq por m³ de concreto, da mistura indicada. Na nota, diga a tabela ou figura e se precisou converter.',
    'S3_Qualidade': 'QA unidade funcional clara; QB método de ACV descrito; QC fonte dos dados de inventário; QD vida útil adotada pelo próprio estudo; QE fronteira do sistema declarada; QF CO₂ e resistência da mesma mistura; QG dispersão (IC ou DP) publicada.',
}
# datas sugeridas: 22/12 a 13/01, sem 24, 25 e 31/12 nem 01/01
dias = [dt.date(2026, 12, 22) + dt.timedelta(d) for d in range(23)]
dias = [d for d in dias if (d.month, d.day) not in ((12, 24), (12, 25), (12, 31), (1, 1))]

blocos = []
for aba, k, fazer, mpi, lista in PLANO:
    ws = mestre[aba]
    cab = [c.value for c in ws[1]]
    am = [j for j, c in enumerate(ws[2]) if c.fill.fgColor.rgb in ('00FFF2CC', 'FFFFF2CC')]
    larg = [ws.column_dimensions[openpyxl.utils.get_column_letter(j + 1)].width for j in range(len(cab))]
    linhas = [[c.value for c in r] for r in ws.iter_rows(min_row=2)]
    for i in range(0, len(linhas), k):
        blocos.append((aba, linhas[i:i + k], cab, am, larg, fazer, mpi, lista))
N = len(blocos)
os.makedirs(os.path.join(PASTA, 'blocos'), exist_ok=True)
lista_md = []
for b, (aba, ls, cab, am, larg, fazer, mpi, lista) in enumerate(blocos, 1):
    data = dias[min((b - 1) * len(dias) // N, len(dias) - 1)]
    meta = f'Bloco {b} de {N}: {fazer.format(n=len(ls), pdfs="PDF" if len(ls) == 1 else "PDFs")} (cerca de {mpi * len(ls)} min).'
    wb = openpyxl.Workbook(); s = wb.active; s.title = f'bloco_{b:02d}'
    s.append([meta]); s['A1'].font = Font(bold=True, size=12)
    s.append([COMO[aba]]); s.append(['Preencha só as colunas amarelas. Não consulte o banco nem as respostas da IA. Salve com o mesmo nome e avise o Duet.'])
    s.append([]); s.append(cab)
    for c in s[5]: c.font = B
    for l in ls: s.append(l)
    for j, w in enumerate(larg, 1): s.column_dimensions[openpyxl.utils.get_column_letter(j)].width = w
    for r in s.iter_rows(min_row=6):
        for c in r: c.alignment = WR
        for j in am: r[j].fill = AMA
    if lista:
        dv = DataValidation(type='list', formula1=lista, allow_blank=True); s.add_data_validation(dv)
        for j in am[:-1]:
            col = openpyxl.utils.get_column_letter(j + 1); dv.add(f'{col}6:{col}{5 + len(ls)}')
    s.merge_cells('A2:H2'); s['A2'].alignment = WR; s.row_dimensions[2].height = 48
    s.freeze_panes = 'A6'
    nome = f'BLOCO_{b:02d}_de_{N}.xlsx'
    wb.save(os.path.join(PASTA, 'blocos', nome))
    itens = ', '.join(str(l[0]) for l in ls)
    lista_md.append(f'- [ ] {data.strftime("%d/%m")} · Bloco {b} de {N} ({mpi * len(ls)} min): {fazer.format(n=len(ls), pdfs="PDF" if len(ls) == 1 else "PDFs")}. Arquivo `blocos/{nome}` ({itens})')
open(os.path.join(PASTA, 'blocos', 'LISTA_BLOCOS.md'), 'w').write('\n'.join(lista_md) + '\n')
print(N, 'blocos'); print('\n'.join(lista_md))
