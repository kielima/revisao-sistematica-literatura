"""F67 (Kiê, 2026-11-28) — três campos por par: família (resistência), ligante e reciclado,
mais a marca de fronteira «CO2 inclui armadura».

Só leitura: não grava nada nos .xlsx. Lê metanalise/dados_metanalise.csv e as respostas da
revarredura de 04/10 (lotes_familia/resultado_lote*.json: tipo_ligante, papel_material,
material_residuo) e escreve metanalise/f67_campos_composicao.csv.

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


def ligante(x):
    if x.familia == "geopolimero":
        return "alcali_ativado"
    if x.familia == "ligantes":
        return "alternativo"
    if x.familia == "scm" or x.papel == "substituicao_ligante":
        return "portland_adicoes"
    return "portland"


def reciclado(x):
    if x.familia == "reciclado":
        return "sim"
    return "sim" if (x.papel in ("agregado", "fibra") and x.residuo == "sim") else "nao"


m["familia_res"] = m.fck.apply(familia_res)
m["ligante"] = m.apply(ligante, axis=1)
m["reciclado"] = m.apply(reciclado, axis=1)
m["inclui_armadura"] = (m.familia == "concreto_armado").map({True: "sim", False: "nao"})
m["fonte_campos"] = m.papel.notna().map({True: "revarredura_2026-10-04", False: "derivado_da_familia"})
cols = ["obs_id", "estudo", "estrato", "sem_bruto", "fck", "familia", "familia_res", "ligante",
        "reciclado", "inclui_armadura", "fonte_campos"]
m[cols].to_csv("metanalise/f67_campos_composicao.csv", index=False)
p = m[(m.estrato == "principal") & (m.sem_bruto == 0)]
print("principal:", len(p))
print(pd.crosstab([p.familia_res, p.ligante], p.reciclado, margins=True))
print(p.fonte_campos.value_counts())
