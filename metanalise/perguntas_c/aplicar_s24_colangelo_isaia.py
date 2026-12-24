"""F79 (S-24; Kie, 2026-12-24: «Separar o Colangelo» e «Todo erro encontrado será corrigido»).

COLANGELO 2966 (dados_fck l.804): a linha legada juntava as 8 misturas da Fig.5 e gravava so a barra G25 (345).
Desdobrada em 8 linhas (804 + 7 no fim da folha), conferidas no PDF a 2026-12-24:
- Unidade: UF = '1 cubic meter of reinforced concrete with a compressive strength of 30 MPa' (sec.3.1.1, p.1793); o eixo da
  Fig.5 (p.1799) e 'Global warming (kg CO2eq)'. Prova cruzada: o segmento Cement / consumo por m3 da Tab.3 da 0,88 kg/kg
  em C0, C25, C50 e C100 -- a figura esta por m3.
- Valores lidos por pixel na imagem original (2055 x 963 px; 0 em y=819, 450 em y=72, 1,66 px/kg; erro ~1 kg).
- O total e do concreto ARMADO (120 kg/m3 de aco, p.1794) do berco ao tumulo, com o aco liquido do credito da reciclagem
  ('Steel net recycling'); o bruto nao e publicado -> co2_bruto_disponivel = nao (F9), familia concreto_armado (D1).
ISAIA 5055 (l.65-76): titulo, autor e periodico gravados nao eram os da tese; e a nota «UHPC» nao tem apoio nela.
Correr uma vez, da raiz; depois recalcular_ci.py e classificar_base_portland.py (rodada_final.sh --recalcular).
"""
import json
import re

import openpyxl

BASE, FAM = 'meta_analysis_base.xlsx', 'lotes_familia/familias_revarredura.json'
LINHA = 804
# codigo: (y do topo da barra, y da base do segmento de aco) na imagem da Fig.5
PIXEL = {'C0': (168.7, 252.7), 'C25': (174.0, 252.7), 'C50': (147.9, 229.3), 'C100': (145.4, 226.5),
         'G0': (238.3, 318.4), 'G25': (245.1, 321.7), 'G50': (234.7, 322.4), 'G100': (236.0, 323.8)}
Y0, ESCALA = 819.0, (819.0 - 72.0) / 450


def clean(s):
    return re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', str(s))


def colangelo(ws, fam):
    assert ws.cell(LINHA, 1).value == 2966 and str(ws.cell(LINHA, 7).value).startswith('Betao Portland Tipo I')
    ncol, fim = ws.max_column, ws.max_row
    modelo = [ws.cell(LINHA, c).value for c in range(1, ncol + 1)]
    fam.pop(f'2966|{modelo[6]}', None)
    for i, (cod, (topo, aco)) in enumerate(PIXEL.items()):
        r = LINHA if i == 0 else fim + i
        co2, seg = round((Y0 - topo) / ESCALA), round((aco - topo) / ESCALA)
        for c in range(1, ncol + 1):
            ws.cell(r, c).value = modelo[c - 1]
        lig = 'cimento Portland CEM I' if cod[0] == 'C' else 'geopolimero de escoria de alto-forno (GGBFS)'
        mat = f'{cod} - concreto armado de {lig}, {cod[1:]}% de agregado reciclado'
        val = {
            7: mat,
            12: f'Tab.{3 if cod[0] == "C" else 4} (p.{1793 if cod[0] == "C" else 1794}): "compressive strength 30 MPa"',
            13: f'[F79 2026-12-24: linha legada das 8 misturas desdobrada; esta linha = {cod}. Unidade confirmada: UF = 1 m3 de '
                'concreto armado de 30 MPa (sec.3.1.1, p.1793). Antes a linha 804 gravava so a barra G25 (345).] '
                '[idade 2026-10-04: classe_sem_idade]',
            14: co2, 15: 'kg CO2-eq/m3',
            16: 'Fig.5, p.1799, leitura por pixel na imagem original (erro ~1 kg)',
            34: f'~{co2} kg CO2eq por m3 de concreto armado ({cod})',
            35: 'Fig.5, p.1799, eixo "Global warming (kg CO2eq)"',
            36: 'nenhuma - UF do artigo = 1 m3 (sec.3.1.1, p.1793); valor lido por pixel na Fig.5',
            37: co2, 44: co2,
            46: f'Fig.5 (p.1799), barra {cod}: o aco entra liquido da reciclagem ("Steel net recycling", ~{seg} kg); '
                'sec.3.1.3 (p.1794): "substitute primary steel somewhere else" | derivado: sim | o bruto do aco nao e publicado',
        }
        for c, v in val.items():
            ws.cell(r, c).value = clean(v) if isinstance(v, str) else v
        nota86 = ws.cell(r, 86).value
        if nota86:
            ws.cell(r, 86).value = str(nota86).replace('valor_gravado e media de 8 misturas lidas a olho.',
                                                       'valor_gravado = barra da propria mistura (F79).')
        fam[f'2966|{mat}'] = 'concreto_armado'
        print(r, cod, co2, 'aco', seg, 'sem aco', co2 - seg)


def isaia(ws):
    n = 0
    for r in range(2, ws.max_row + 1):
        if ws.cell(r, 1).value != 5055:
            continue
        ws.cell(r, 3).value = ('Concretos com altos teores de filer calcário em misturas binárias e ternárias com cinza volante: '
                               'resistência à compressão mecânica, microestrutura e sustentabilidade')
        ws.cell(r, 4).value = 'Isaia, Gustavo de Aguiar'
        ws.cell(r, 6).value = 'Tese (doutorado), UFSM'
        obs = str(ws.cell(r, 13).value or '').replace('UHPC sem silica de fumaca. ', '').replace(' ⚠️ UHPC.', '')
        ws.cell(r, 13).value = clean(obs + ' [F79 2026-12-24: titulo, autor e periodico corrigidos pela folha de rosto; '
                                     'a tese nao chama estes concretos de UHPC]')
        n += 1
    print('ISAIA:', n, 'linhas')


def main():
    wb = openpyxl.load_workbook(BASE)
    ws = wb['dados_fck']
    fam = json.load(open(FAM, encoding='utf-8'))
    colangelo(ws, fam)
    isaia(ws)
    wb.save(BASE)
    json.dump(fam, open(FAM, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


if __name__ == '__main__':
    main()
