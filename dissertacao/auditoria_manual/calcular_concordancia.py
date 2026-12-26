"""D-110 (26/12/2026): concordância entre as respostas da Kiê e as da IA nas Etapas 1 e 2.

Só abre o gabarito depois de os 34 blocos estarem completos, para manter a auditoria cega.

Regra da Kiê (26/12/2026): o segundo critério de uma etapa não é avaliado se o primeiro foi
Rejeitado («não deve ser avaliado se foi rejeitado no C1»). Assim, na Etapa 1, «construção» em
branco com «moldável» Rejeitado é «não avaliada»: sai do denominador e nunca conta como erro.
O mesmo vale quando foi a IA que rejeitou no primeiro critério; aí a divergência, se houver, já
aparece em «moldável». «Construção» em branco com «moldável» Aceito é resposta em falta.
A Etapa 2 usa a mesma sequência (resistência, depois CO₂), por decisão da Kiê de 26/12/2026
(«Pular o CO₂»).

[Por confirmar] Na Etapa 1, «dúvida» vale Aceito (regra da dúvida, CRITERIOS_E_NUANCES_RSL.md). Na Etapa 2,
«dúvida» não é resposta válida (D-112).

Não calcula o limite de Wilson nem trata os pares fck × CO₂ e os itens de qualidade: as regras
de comparação desses ainda não foram decididas.

Uso: python3 dissertacao/auditoria_manual/calcular_concordancia.py <pasta_auditoria>
"""
import collections
import csv
import glob
import os
import sys

import openpyxl

N_BLOCOS = 34
VALIDAS = {'Aceito', 'Rejeitado', 'dúvida'}
# etapa -> (coluna da resposta, coluna do gabarito), na ordem em que os critérios se aplicam
CRITERIOS = {
    'E1': [('moldável?', 'ia_moldavel'), ('construção?', 'ia_construcao')],
    'E2': [('resistência (fck) pareável?', 'ia_e2_resistencia'), ('CO₂ pareável?', 'ia_e2_co2')],
}


def limpar(v):
    return str(v).strip() if v is not None and str(v).strip() else None


def ler_blocos(pasta):
    """Devolve ({item: {coluna: resposta}}, [problemas]). Não abre o gabarito."""
    respostas, problemas = {}, []
    arquivos = sorted(glob.glob(os.path.join(pasta, 'blocos', f'BLOCO_*_de_{N_BLOCOS}.xlsx')))
    if len(arquivos) != N_BLOCOS:
        problemas.append(f'{len(arquivos)} arquivos de bloco, esperados {N_BLOCOS}')
    for arq in arquivos:
        ws = openpyxl.load_workbook(arq).active
        cab = [c.value for c in ws[5]]
        for linha in ws.iter_rows(min_row=6, values_only=True):
            if not linha[0]:
                continue
            item, r = linha[0], {c: limpar(v) for c, v in zip(cab, linha)}
            respostas[item] = r
            etapa = item.split('-')[0]
            if etapa in CRITERIOS:
                (c1, _), (c2, _) = CRITERIOS[etapa]
                exigidas = [c1] if r[c1] == 'Rejeitado' else [c1, c2]
                problemas += [f'{item}: resposta inválida em «{c}»' for c in (c1, c2)
                              if r[c] is not None and (r[c] not in VALIDAS or (etapa == 'E2' and r[c] == 'dúvida'))]
            elif etapa == 'P':
                exigidas = [c for c in cab if c.startswith(('fck lido', 'CO₂ lido'))]
            else:
                exigidas = [c for c in cab if c in ('QA', 'QB', 'QC', 'QD', 'QE', 'QF', 'QG')]
            problemas += [f'{item}: falta «{c}»' for c in exigidas if r[c] is None]
    return respostas, problemas


def decisoes(etapa, v1, v2):
    """Aplica a sequência: o segundo critério só existe se o primeiro não foi Rejeitado."""
    if etapa == 'E1':
        v1, v2 = ('Aceito' if v == 'dúvida' else v for v in (v1, v2))
    return v1, (None if v1 == 'Rejeitado' else v2)


def comparar(respostas, gabarito):
    """Conta, por etapa e critério: concorda, diverge, dúvida, não avaliada."""
    cont = collections.defaultdict(collections.Counter)
    for item, g in gabarito.items():
        etapa = item.split('-')[0]
        if etapa not in CRITERIOS:
            continue
        cols = CRITERIOS[etapa]
        kie = decisoes(etapa, *(respostas[item][c] for c, _ in cols))
        ia = decisoes(etapa, *(limpar(g[c]) for _, c in cols))
        for (nome, _), k, i in zip(cols, kie, ia):
            if k is None or i is None:
                res = 'não avaliada'
            elif k == 'dúvida':
                res = 'dúvida'
            else:
                res = 'concorda' if k == i else 'diverge'
            cont[etapa, nome][res] += 1
    return cont


def main(pasta):
    respostas, problemas = ler_blocos(pasta)
    if problemas:
        print(f'Auditoria incompleta ({len(problemas)} pendências). O gabarito não foi aberto.')
        print('\n'.join(problemas))
        return 1
    with open(os.path.join(pasta, 'gabarito_ia_nao_abrir', 'GABARITO_IA_2026-12-21.csv')) as f:
        gabarito = {g['item']: g for g in csv.DictReader(f)}
    for (etapa, nome), c in comparar(respostas, gabarito).items():
        n = c['concorda'] + c['diverge']
        print(f'{etapa} {nome}: {c["concorda"]}/{n} concordam; '
              f'{c["dúvida"]} em dúvida; {c["não avaliada"]} não avaliadas')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
