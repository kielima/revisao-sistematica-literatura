"""F67 (Kiê, 2026-11-28) — três campos por par: família (resistência), ligante e reciclado,
mais a marca de fronteira «CO2 inclui armadura».

Só leitura: não grava nada nos .xlsx. Lê metanalise/dados_metanalise.csv e as respostas da
revarredura de 04/10 (lotes_familia/resultado_lote*.json: papel_material e material_residuo)
e escreve metanalise/f67_campos_composicao.csv.

O ligante parte da família ACTUAL do par (dados_metanalise.csv), não do campo tipo_ligante da
revarredura: esse campo descreve o par como estava a 04/10 e ficou desactualizado onde o valor
gravado mudou depois (ex.: obs 840, estudo 3099 — a 04/10 era o controlo Portland, desde 07/10
é o SHGPC álcali-ativado). F68 (28/11): os pares da família UHPC têm o ligante lido na
composição publicada (LIGANTE_LIDO, abaixo), porque o papel da revarredura só regista o que o
estudo testou e a sílica ativa da receita-base do UHPC não aparecia.

Regras (decididas pela Kiê a 28/11, ver F67 em DECISOES_METANALISE.md):
- familia_res: Convencional fck <= 50; HPC 50 < fck <= 100; UHPC fck > 100 (só pela resistência).
- ligante: alcali_ativado (família D3) | alternativo (D4: CSA, magnésio, gesso...) |
  portland_adicoes (família scm, ou o par substitui cimento por adição — papel
  'substituicao_ligante') | portland (restante).
- reciclado: sim quando a família é 'reciclado' ou o resíduo entra como agregado/fibra
  (papel 'agregado'/'fibra' com material_residuo = 'sim').
- inclui_armadura: sim quando a família é 'concreto_armado' (D1).
Pares sem resposta da revarredura (entraram depois de 04/10): derivados só da família.
"""
import glob
import json

import pandas as pd

d = pd.read_csv("metanalise/dados_metanalise.csv")
rows = []
for f in sorted(glob.glob("lotes_familia/resultado_lote*.json")):
    for art in json.load(open(f, encoding="utf-8")):
        for p in art.get("pares", []):
            rows.append(dict(sheet_row=p.get("sheet_row"), papel=p.get("papel_material"),
                             residuo=p.get("material_residuo")))
r = pd.DataFrame(rows).drop_duplicates("sheet_row", keep="last")
m = d.merge(r, left_on="obs_id", right_on="sheet_row", how="left")


def familia_res(f):
    return "Convencional" if f <= 50 else ("HPC" if f <= 100 else "UHPC")


# F68 (Kiê, 2026-11-28): composição lida no PDF de cada estudo com pares da família UHPC
LIGANTE_LIDO = {
    27: ("portland", "WAGNER 2023: composição do UHPC não publicada (remete a Oberndorfer et al. 2021)"),
    65: ("portland", "ISAIA 2021 Tab.4.11: traço REF só com CP (424 kg/m3), sem adição"),
    485: ("portland_adicoes", "JOACHIM 2024 Tab.3: sílica ativa 169 kg/m3"),
    486: ("portland_adicoes", "JOACHIM 2024 Tab.3: sílica ativa 169 kg/m3"),
    487: ("portland_adicoes", "JOACHIM 2024 Tab.3: sílica ativa 169 kg/m3"),
    488: ("portland_adicoes", "JOACHIM 2024 Tab.3: sílica ativa 169 kg/m3"),
    489: ("portland_adicoes", "JOACHIM 2024 Tab.3: sílica ativa 169 kg/m3"),
    941: ("portland_adicoes", "KANG 2024: cimento e sílica ativa como ligantes"),
    1018: ("portland_adicoes", "KHAN 2024: controlo com PC e sílica ativa densificada"),
    1019: ("portland_adicoes", "KHAN 2024: RGP e EAFS substituem PC e sílica ativa"),
    1139: ("portland_adicoes", "LARSEN 2017 Tab.2: sílica ativa 7,46 t na ponte UHPC"),
    1160: ("portland_adicoes", "GURSEL 2019: 570 kg/m3 de cimento + 60 kg/m3 de sílica ativa"),
    1221: ("portland_adicoes", "GLANZ 2023 Tab.1: PC-ref com sílica ativa 170 kg/m3"),
    1377: ("portland_adicoes", "SAMEER 2019: sílica ativa 135-164 kg/m3"),
    1378: ("portland_adicoes", "SAMEER 2019: sílica ativa 135-164 kg/m3"),
}
# F79 (Kiê, 2026-12-24): COLANGELO 2966 desdobrado nas 8 misturas (Tab.3 e 4, p. 1793–1794)
LIGANTE_LIDO.update({o: ("alcali_ativado", "COLANGELO 2020 Tab.4: escória ativada com NaOH e silicato")
                     for o in (2148, 2149, 2150, 2151)})
LIGANTE_LIDO.update({o: ("portland", "COLANGELO 2020 Tab.3: só CEM I") for o in (804, 2145, 2146, 2147)})
# (reciclado = agregado/fibra, reciclado_amplo = qualquer resíduo): C0 sem resíduo; G0 só com escória
RECICLADO_LIDO = {804: ("nao", "nao"), 2148: ("nao", "sim")}
RECICLADO_LIDO.update({o: ("sim", "sim") for o in (2145, 2146, 2147, 2149, 2150, 2151)})


def ligante(x):
    if x.obs_id in LIGANTE_LIDO:
        return LIGANTE_LIDO[x.obs_id][0]
    if x.familia == "geopolimero":
        return "alcali_ativado"
    if x.familia == "ligantes":
        return "alternativo"
    if x.familia == "scm" or x.papel == "substituicao_ligante":
        return "portland_adicoes"
    return "portland"


def reciclado(x):
    if x.obs_id in RECICLADO_LIDO:
        return RECICLADO_LIDO[x.obs_id][0]
    if x.familia == "reciclado":
        return "sim"
    return "sim" if (x.papel in ("agregado", "fibra") and x.residuo == "sim") else "nao"


# 2026-12-05 (Kiê: «Escória e cinza também entra como reciclável»): definição alargada só para o painel
# (agrupamento «Reciclado» de kielima.com/metanalise) — qualquer resíduo no traço, também a substituir
# cimento ou como precursor álcali-ativado. A coluna `reciclado` (F67, agregado/fibra) não muda.
def reciclado_amplo(x):
    if x.obs_id in RECICLADO_LIDO:
        return RECICLADO_LIDO[x.obs_id][1]
    if reciclado(x) == "sim" or x.residuo == "sim":
        return "sim"
    return "nao"


m["familia_res"] = m.fck.apply(familia_res)
m["reciclado_amplo"] = m.apply(reciclado_amplo, axis=1)
m["ligante"] = m.apply(ligante, axis=1)
m["reciclado"] = m.apply(reciclado, axis=1)
m["inclui_armadura"] = (m.familia == "concreto_armado").map({True: "sim", False: "nao"})
m["fonte_campos"] = m.papel.notna().map({True: "revarredura_2026-10-04", False: "derivado_da_familia"})
m.loc[m.obs_id.isin(LIGANTE_LIDO), "fonte_campos"] = "composicao_lida_F68"
m.loc[m.obs_id.isin(RECICLADO_LIDO), "fonte_campos"] = "composicao_lida_F79"
m["nota_ligante"] = m.obs_id.map(lambda o: LIGANTE_LIDO.get(o, ("", ""))[1])
cols = ["obs_id", "estudo", "estrato", "sem_bruto", "fck", "familia", "familia_res", "ligante",
        "reciclado", "inclui_armadura", "fonte_campos", "nota_ligante", "reciclado_amplo"]
m[cols].to_csv("metanalise/f67_campos_composicao.csv", index=False)
p = m[(m.estrato == "principal") & (m.sem_bruto == 0)]
print("principal:", len(p))
print(pd.crosstab([p.familia_res, p.ligante], p.reciclado, margins=True))
print(p.fonte_campos.value_counts())
