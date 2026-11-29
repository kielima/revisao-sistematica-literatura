"""F71 (Kiê, 2026-11-29): tipo de publicação de cada estudo para a avaliação do viés de publicação (opção B).
cinzenta = tese/dissertação (fonte BDTD) ou trabalho de congresso (document_type Conference paper /
Proceedings Paper, ou periódico cujo nome é de anais: 'Conference', 'Proceedings'); periodico = o resto.
Saída: metanalise/f71_tipo_publicacao.csv (estudo, tipo_pub, detalhe). Correr da raiz do repo."""
import openpyxl, csv, re
ws = openpyxl.load_workbook('articles_final.xlsx', read_only=True).active
hdr = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]
I = {k: hdr.index(k) for k in ('source', 'document_type', 'journal')}
rows = {i: r for i, r in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2)}
est = sorted({int(r['estudo']) for r in csv.DictReader(open('metanalise/dados_metanalise.csv', encoding='utf-8'))})
with open('metanalise/f71_tipo_publicacao.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['estudo', 'tipo_pub', 'detalhe'])
    for e in est:
        r = rows[e]; src, dt, jn = r[I['source']], r[I['document_type']] or '', r[I['journal']] or ''
        if src == 'BDTD': t, det = 'cinzenta', 'tese_dissertacao'
        elif dt in ('Conference paper', 'Proceedings Paper') or re.search(r'conference|proceedings', jn, re.I):
            t, det = 'cinzenta', 'congresso'
        else: t, det = 'periodico', dt or 'artigo (document_type vazio)'
        w.writerow([e, t, det])
print('ok', len(est))
