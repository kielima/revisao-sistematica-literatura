"""D-112 (26/12/2026): ajuste das instruções da Etapa 2 da auditoria manual.

Decisão da Kiê de 26/12/2026 («Pode aplicar»). JÁ APLICADO nesse dia; fica como registro.

Muda só a Etapa 2: tira a opção «dúvida» e troca o texto resumido pelo critério usado na triagem
(CRITERIOS_E_NUANCES_RSL.md, Etapa 2; lotes_etapa2/PROMPT_E2.md). Não toca em respostas e para
se algum bloco da Etapa 2 já tiver «dúvida» respondida. Guarda cópia dos arquivos antes.
Atualiza também os scripts que geram os arquivos e o cálculo de concordância.

Uso: python3 dissertacao/auditoria_manual/aplicar_D112_etapa2.py <pasta_auditoria> [--aplicar]
Sem --aplicar, só mostra o que mudaria.
"""
import glob
import os
import shutil
import sys

import openpyxl
from openpyxl.styles import Alignment
from openpyxl.worksheet.datavalidation import DataValidation

FIM = 'Se a resistência for Rejeitado, deixe o CO₂ em branco (não avaliado).'
TEXTO = (
    'Resistência: Aceito se o artigo traz a resistência à compressão (medida ou classe de projeto) do material '
    'que estuda e pelo menos uma mistura chega a 20 MPa. CO₂: Aceito se o artigo traz a emissão em kg de CO₂ '
    'ligada à mesma mistura ou sistema, ou os números para calculá-la (por exemplo, o total e o volume de concreto). '
    'Só porcentagem, ou só o total do edifício sem o volume de concreto = Rejeitado. Valor de outra fonte vale se for '
    'da mesma mistura, ou do fator usado para ela, com a fonte citada. '
    'Confira texto, tabelas e figuras. Se mesmo assim o artigo não deixar claro, '
    'Rejeitado, com o motivo na nota. ' + FIM)
AVISO = ' Na Etapa 2 não use «dúvida»: se o artigo não deixar claro, marque Rejeitado e explique na nota.'
OPCOES = '"Aceito,Rejeitado"'
AQUI = os.path.dirname(os.path.abspath(__file__))


def valores(wb):
    return {(w.title, c.coordinate): c.value for w in wb for r in w.iter_rows() for c in r}


def trocar_lista(ws, faixas):
    """Troca a lista de opções das colunas de resposta da Etapa 2."""
    ws.data_validations.dataValidation = []
    dv = DataValidation(type='list', formula1=OPCOES, allow_blank=True)
    for f in faixas:
        dv.add(f)
    ws.add_data_validation(dv)


def ajustar(caminho):
    wb = openpyxl.load_workbook(caminho)
    antes = valores(wb)
    if 'LEIA PRIMEIRO' in wb.sheetnames:
        ins, ws, ini = wb['LEIA PRIMEIRO'], wb['S2_Etapa2'], 2
        ins['A4'] = ins['A4'].value + AVISO
        cel = next(r[0] for r in ins.iter_rows() if str(r[0].value).startswith('E2: '))
        cel.value = 'E2: ' + TEXTO
        esperadas = 2
    else:
        ins = ws = wb.active
        ini, cel, esperadas = 6, ws['A2'], 1
        if not str(ws['A6'].value).startswith('E2-') or not cel.value.endswith(FIM):
            raise SystemExit(f'{caminho}: não é um bloco da Etapa 2 no estado esperado')
        cel.value = TEXTO
    cel.alignment = Alignment(wrap_text=True, vertical='top')
    ins.row_dimensions[cel.row].height = 95
    if any(ws.cell(r, c).value == 'dúvida' for r in range(ini, ws.max_row + 1) for c in (7, 8)):
        raise SystemExit(f'{caminho}: há resposta «dúvida»; perguntar à Kiê antes de aplicar')
    trocar_lista(ws, [f'{c}{ini}:{c}{ws.max_row}' for c in 'GH'])
    depois = valores(wb)
    mudou = [k for k in depois if antes[k] != depois[k]]
    assert len(mudou) == esperadas, mudou
    return wb, mudou


# (arquivo, texto atual, texto novo)
SCRIPTS = [
    ('dividir_blocos.py', "'Aceito só se o próprio artigo traz um fck e um CO₂ ligados à mesma mistura ou sistema. "
     "Citação ou catálogo sem par = Rejeitado. " + FIM + "'", repr(TEXTO)),
    ('dividir_blocos.py', "da mesma mistura', 6, '\"Aceito,Rejeitado,dúvida\"'", "da mesma mistura', 6, '" + OPCOES + "'"),
    ('sortear_amostra.py', "'E2: o próprio artigo traz um par fck + CO₂ ligado à mesma mistura ou sistema "
     "(não vale só citação ou catálogo sem par). " + FIM + "'", repr('E2: ' + TEXTO)),
    ('sortear_amostra.py', 'explique na coluna de nota.', 'explique na coluna de nota.' + AVISO),
    ('sortear_amostra.py', '[6, 7, 8], [9, 40, 25, 6, 25, 30, 14, 14, 30], dv)',
     "[6, 7, 8], [9, 40, 25, 6, 25, 30, 14, 14, 30],\n    DataValidation(type='list', formula1='" + OPCOES + "', allow_blank=True))"),
    ('calcular_concordancia.py', 'Na Etapa 2,\n«dúvida» sai do denominador e é contada à parte.',
     'Na Etapa 2,\n«dúvida» não é resposta válida (D-112).'),
    ('calcular_concordancia.py', 'if r[c] is not None and r[c] not in VALIDAS]',
     "if r[c] is not None and (r[c] not in VALIDAS or (etapa == 'E2' and r[c] == 'dúvida'))]"),
]


def main(pasta, aplicar):
    novos = {}
    for nome, velho, novo in SCRIPTS:
        t = novos.get(nome) or open(os.path.join(AQUI, nome), encoding='utf-8').read()
        assert t.count(velho) == 1, (nome, velho)
        novos[nome] = t.replace(velho, novo)
    arquivos = glob.glob(os.path.join(pasta, 'AUDITORIA_MANUAL_cega_*.xlsx'))
    arquivos += [os.path.join(pasta, 'blocos', f'BLOCO_{b:02d}_de_34.xlsx') for b in range(7, 17)]
    prontos = [(a, *ajustar(a)) for a in arquivos]
    for a, _, mudou in prontos:
        print(os.path.basename(a), mudou)
    if not aplicar:
        print('Nada foi gravado. Usar --aplicar só depois da confirmação da Kiê.')
        return
    copia = os.path.join(pasta, 'versoes_anteriores_D112')
    os.makedirs(copia)
    for a, wb, _ in prontos:
        shutil.copy2(a, copia)
        wb.save(a)
    for nome, t in novos.items():
        with open(os.path.join(AQUI, nome), 'w', encoding='utf-8') as f:
            f.write(t)
    print('Aplicado. Cópias em', copia)


if __name__ == '__main__':
    main(sys.argv[1], '--aplicar' in sys.argv)
