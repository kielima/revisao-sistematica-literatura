---
titulo: Resultados congelados da metanálise (28/11/2026)
descricao: Todos os números da metanálise na versão congelada — fonte única para os capítulos de Resultados, Discussão, Conclusão e Resumo
tags: [academico-e-pesquisa, meta-analise, resultados]
status: revisado
ultima_atualizacao: 2026-11-28
---

# Resultados congelados da metanálise — 28/11/2026

> **Congelado por decisão da Kiê (28/11/2026, F65): «vamos deixar a rodada final a de hoje mesmo».** Estes são os números da dissertação. Não mudam sem nova decisão registada em `metanalise/DECISOES_METANALISE.md`. Rodada: dados do `main` a 28/11 (último `.xlsx` integrado a 25/11, F58), modelo `rma.mv` REML com matrizes esparsas (F64), conferência de 22 pontos sem falhas (`metanalise/resultados/CONFERENCIA_RODADA.md`). O painel kielima.com/metanalise mostra exactamente estes números.

Gerado por `metanalise/gerar_resultados.py` em 2026-11-28 14:52, commit `4b7ef59`. Fonte de cada número: os ficheiros de `metanalise/resultados/` e `00_REFERENCIAS/PRISMA/FUNIL_PRISMA.csv` dessa versão. Unidade do `ci`: kg CO₂-eq/(m³·MPa); do `ci_t`: kg CO₂-eq/(m³·MPa·ano). IC = intervalo de confiança de 95 %; IP = intervalo de predição de 95 %.

## 1. Fluxo PRISMA

| Caixa | n | Filtro |
|---|---|---|
| Registos identificados nas bases | 5.093 | todas as linhas de articles_final.xlsx; por base: Web of Science 1917 / Scopus 1427 / Engineering Village 763 / MDPI 475 / Science Direct 411 / BDTD 72 / SciELO 28 |
| Duplicados removidos antes da triagem | 2.630 | status_triagem = 'Duplicado' (remocao pre-triagem, nao e criterio de exclusao) |
| Registos triados por metadados | 2.463 | status_triagem <> 'Duplicado' |
| Excluidos na Etapa 1 | 272 | primeiro criterio E1 (ano, tipo_doc, moldavel, construcao) <> 'Aceito'; E1_ano 1 / E1_tipo_doc 9 / E1_moldavel 72 / E1_construcao 190; inclui 1 registo(s) SEM decisao (celula vazia), ver regularizacoes |
| Textos completos procurados | 2.191 | os quatro criterios E1 = 'Aceito' |
| Texto completo nao obtido | 6 | E1 completo e E2_resistencia vazia (sem PDF): status_triagem = 'Sem acesso' 6 |
| Textos completos avaliados | 2.185 | E1 completo e E2_resistencia preenchida (leitura integral do PDF) |
| Excluidos na Etapa 2 - falta de dado extraivel | 1.643 | E2_resistencia <> 'Aceito' (1303: sem fck proprio pareavel a um CO2 proprio, ou fck < 20 MPa) ou, com fck, E2_co2 <> 'Aceito' (340: sem CO2 absoluto) |
| Artigos aceites na Etapa 2 | 542 | E2_resistencia = 'Aceito' e E2_co2 = 'Aceito' |
| Excluidos na Etapa 3 - material geograficamente restrito | 18 | E3_regional <> 'Aceito': 14 com E3_regional = 'Rejeitado' + 4 com E3_regional vazio e status 'Rejeitado' (rejeitados por restricao geografica na triagem antiga C6, linhas [2805, 4707, 4720, 4938]; a regularizar) |
| Artigos que passam a Etapa 3 | 524 | E3_regional = 'Aceito' (466 Elegível + 58 Revisao) |
| Revisoes sem ACV propria - ramo de citacao | 58 | status_triagem = 'Revisao' (nao pontuam; as fontes primarias que citam entram pelo ramo 'outros metodos', aba estudos_secundarios) |
| Artigos incluidos na revisao (corpus) | 466 | status_triagem = 'Elegível'; E4_estrato: principal 362, sensibilidade 104 |
| Estrato de sensibilidade - fora do RESULTADO PRINCIPAL, dentro do corpus | 104 | E4_estrato = 'sensibilidade' (E4_qualidade_total < 4,0 de 7; notas: 0 (1), 1 (2), 1.5 (3), 2 (7), 2.5 (12), 3 (40), 3.5 (39)). Exclusao do resultado principal, nao do corpus: entra na analise de sensibilidade |
| Estudos no resultado principal | 362 | E4_estrato = 'principal' (E4_qualidade_total >= 4,0 de 7) |
| Registos identificados por busca de citacoes nas revisoes catalogadas | 108 | aba estudos_secundarios (F36): SCOPE et al., 2021 73 / NASIR et al., 2024 22 / ONSONGO et al., 2025 13 |
| Ja estavam no banco (contados no fluxo principal) | 17 | estado_extracao = 'ja_no_banco' |
| Relatorios a procurar/avaliar (pendentes, tarefa #1811) | 91 | estado_extracao = 'pendente' (65) ou 'sem_doi' (26) |

## 2. Corpus da metanálise

- Pares fck × CO₂ no painel e no modelo: **1.498**, de **398** estudos.
- Estrato principal: 1.158 pares, 311 estudos.
- Estrato sensibilidade: 340 pares, 87 estudos.
- Pares só com CO₂ publicado com desconto (fora do cenário «sem desconto», F9): 49.

## 3. Resultado principal

Estrato principal, CO₂ sem desconto, `rma.mv` REML (metafor) com efeitos aleatórios estudo/formulação, matrizes esparsas (F64).

| Medida | Valor |
|---|---|
| k (pares) / estudos | 1.113 / 302 |
| ci médio [IC 95 %] | **10,54 [9,87–11,20]** |
| IP 95 % | 0,32 – 20,75 |
| τ² entre estudos / entre formulações | 23,17 / 3,88 |
| I² total | 99,95 % |
| Q (gl = 1.112) | 2.635.855, p < 0,001 |

## 4. Todas as análises do modelo v5

| Análise | k | Estudos | Estimativa [IC 95 %] | IP 95 % | I² |
|---|---|---|---|---|---|
| principal (ci, vi publicado + hibrido) | 1.113 | 302 | 10,54 [9,87–11,20] | 0,32 – 20,75 | 99,95 % |
| principal + sensibilidade (A7) | 1.449 | 388 | 10,19 [9,64–10,75] | 0,54 – 19,84 | 99,93 % |
| principal, CV assumido 5% (A5) | 1.113 | 302 | 10,96 [10,30–11,61] | −0,84 – 22,75 | 99,98 % |
| principal, CV assumido 10% (A5) | 1.113 | 302 | 10,75 [10,13–11,38] | −0,33 – 21,84 | 99,96 % |
| principal, CV assumido 15% (A5) | 1.113 | 302 | 10,49 [9,89–11,09] | 0,08 – 20,90 | 99,96 % |
| principal, CO2 com desconto (F1, F9: inclui os pares so com desconto) | 1.158 | 311 | 10,38 [9,71–11,05] | −0,09 – 20,86 | 99,96 % |
| principal, so cimento Portland | 930 | 272 | 10,78 [10,22–11,33] | 2,86 – 18,69 | 99,91 % |
| ci_t (kg CO2-eq/(m3.MPa.ano)), principal com vida util | 1.113 | 302 | 0,195 [0,181–0,209] | −0,017 – 0,407 | 99,95 % |
| ci no mesmo subconjunto com vida util (comparacao com ci_t) | 1.113 | 302 | 10,54 [9,87–11,20] | 0,32 – 20,75 | 99,95 % |

## 5. Famílias de material (subgrupos)

> **Nota F67/F68 (28/11/2026):** estes 7 grupos (D1–D8) **não** são usados na dissertação com o nome «família». O grupo `uhpc` daqui («o artigo chama-lhe UHPC», inclui 86–90 MPa) não é a família UHPC (fck > 100 MPa) — ver secção 9.

| Família | k | ci [IC 95 %] |
|---|---|---|
| concreto_armado | 82 | 15,53 [13,48–17,58] |
| ligantes | 17 | 11,67 [8,46–14,87] |
| reciclado | 131 | 11,40 [10,29–12,51] |
| opc | 401 | 11,16 [10,39–11,93] |
| scm | 302 | 9,70 [8,83–10,58] |
| uhpc | 14 | 7,50 [3,75–11,26] |
| geopolimero | 166 | 5,16 [3,80–6,52] |

**Moderadores** (teste omnibus QM):

| Moderador | k | QM | p |
|---|---|---|---|
| familia | 1.113 | 111,11 | < 0,001 |
| base_portland | 1.113 | 54,75 | < 0,001 |
| idade_cat | 1.113 | 0,63 | 0,729 |

<details><summary>Coeficientes de cada moderador</summary>

| Moderador | Termo | Estimativa [IC 95 %] | p |
|---|---|---|---|
| familia | intrcpt | 11,16 [10,39–11,93] | < 0,001 |
| familia | familiaconcreto_armado | 4,37 [2,17–6,56] | < 0,001 |
| familia | familiageopolimero | −6,00 [−7,39 a −4,62] | < 0,001 |
| familia | familialigantes | 0,51 [−2,74 a 3,75] | 0,760 |
| familia | familiareciclado | 0,24 [−0,78 a 1,26] | 0,647 |
| familia | familiascm | −1,46 [−2,16 a −0,76] | < 0,001 |
| familia | familiauhpc | −3,66 [−7,47 a 0,15] | 0,060 |
| base_portland | intrcpt | 11,28 [10,58–11,98] | < 0,001 |
| base_portland | base_portlandnao | −4,90 [−6,20 a −3,60] | < 0,001 |
| idade_cat | intrcpt | 10,42 [9,67–11,18] | < 0,001 |
| idade_cat | idade_catnao_declarada | 0,56 [−0,91 a 2,03] | 0,454 |
| idade_cat | idade_catoutra | −0,25 [−2,76 a 2,26] | 0,845 |

</details>

## 6. Viés de publicação e robustez

- Egger multinível (moderador = erro-padrão): declive 0,803 (EP 0,133), p < 0,001; intercepto 7,32.
- Leave-one-study-out (302 estudos): μ entre 10,30 (sem o estudo 2849) e 10,58 (sem o estudo 4476).

## 7.1. Transporte das matérias-primas (A2, F57)

| Análise | k | Estudos | ci [IC 95 %] |
|---|---|---|---|
| principal, todos os pares (referencia) | 1.113 | 302 | 10,54 [9,87–11,20] |
| principal, A2 incluido (F57) | 648 | 177 | 10,72 [9,78–11,66] |
| principal, A2 incluido ou parcial (F57, extra) | 787 | 212 | 10,53 [9,71–11,36] |
| principal, A2 nao incluido (excluido/parcial/nao_declarado) | 465 | 128 | 10,22 [9,35–11,09] |

**Moderador** (diferença no ci): moderador A2 incluido (vs resto), principal: 0,47 [−0,85 a 1,80], p 0,482 (k 1.113).

## 7.2. Base de medição do fck (#1454)

| Análise | k | Estudos | ci [IC 95 %] |
|---|---|---|---|
| principal, todos os pares (referencia) | 1.113 | 302 | 10,54 [9,87–11,20] |
| principal, so cilindro | 128 | 34 | 10,42 [8,75–12,09] |
| principal, so cubo | 191 | 38 | 9,44 [7,97–10,90] |
| principal, so prisma | 53 | 11 | 9,49 [6,80–12,17] |
| principal, formato declarado (cil+cubo+prisma) | 372 | 83 | 10,00 [8,94–11,05] |
| principal, sem formato escrito (indeterminado/outro/misto) | 741 | 225 | 10,74 [9,91–11,58] |

**Moderador** (diferença no ci): cubo vs cilindro: −1,29 [−3,58 a 0,99], p 0,268 (k 372); prisma vs cilindro: −0,66 [−3,99 a 2,67], p 0,699 (k 372).

## 7.3. Transporte até à obra (A4, F59)

| Análise | k | Estudos | ci [IC 95 %] | Δ vs sem A4 |
|---|---|---|---|---|
| principal, sem A4 (referencia) | 1.113 | 302 | 10,54 [9,87–11,20] | 0,0 % |
| principal, A4 grupo sim, 50 km, SIDAC x1 | 1.113 | 302 | 10,67 [10,00–11,33] | 1,2 % |
| principal, A4 grupo sim, 100 km, SIDAC x1 | 1.113 | 302 | 10,80 [10,13–11,47] | 2,5 % |
| principal, A4 grupo sim, 200 km, SIDAC x1 | 1.113 | 302 | 11,06 [10,38–11,73] | 5,0 % |
| principal, A4 grupo sim, 300 km, SIDAC x1 | 1.113 | 302 | 11,31 [10,63–12,00] | 7,4 % |
| principal, A4 grupo sim, 100 km, SIDAC x1.5 | 1.113 | 302 | 10,93 [10,26–11,60] | 3,7 % |
| principal, A4 grupo sim, 100 km, SIDAC x2.5 | 1.113 | 302 | 11,19 [10,51–11,86] | 6,2 % |
| principal, A4 grupo sim, 300 km, SIDAC x2.5 (pior caso) | 1.113 | 302 | 12,42 [11,68–13,17] | 17,9 % |
| principal, A4 grupos sim+provavel, 100 km, SIDAC x1 (opcao a parte, F38) | 1.113 | 302 | 10,93 [10,26–11,59] | 3,7 % |
| so grupo sim, sem A4 | 528 | 126 | 10,55 [9,43–11,67] | — |
| so grupo sim, A4 100 km, SIDAC x1 | 528 | 126 | 11,16 [10,03–12,28] | — |

## 7.4. Estudos secundários (F60)

| Análise | k | Estudos | ci [IC 95 %] |
|---|---|---|---|
| principal (referencia) | 1.113 | 302 | 10,54 [9,87–11,20] |
| principal + secundarios (F60) | 1.144 | 308 | 10,46 [9,81–11,12] |
| so secundarios | 31 | 6 | 7,16 [5,13–9,19] |

## 8. Acréscimo F66 — classes de resistência e metarregressão (28/11/2026, depois do congelamento)

> Acréscimo autorizado pela Kiê (F66, `DECISOES_METANALISE.md`). **Não altera nenhum número das secções 1–7.** Script `metanalise/metarregressao_resistencia_F66.R`; conferência no arranque reproduz o principal 10,54 [9,87–11,20], k 1.113. Classes pelo fck do par: Convencional ≤ 50 MPa; HPC 50–100 MPa; UHPC > 100 MPa.

### 8.1. Comparação directa das classes (estrato principal, sem desconto)

| Classe | Pares | Estudos | ci [IC 95 %] | ci_t [IC 95 %] |
|---|---|---|---|---|
| Convencional (≤ 50 MPa) | 849 | 268 | 11,02 [10,36–11,69] | 0,206 [0,192–0,220] |
| HPC (50–100 MPa) | 245 | 80 | 9,16 [8,32–10,01] | 0,171 [0,153–0,189] |
| UHPC (> 100 MPa) | 19 | 11 | 6,07 [3,47–8,67] | 0,090 [0,039–0,141] |

| Contraste | ci [IC 95 %] | p | ci_t [IC 95 %] | p |
|---|---|---|---|---|
| HPC − Convencional | −1,86 [−2,54 a −1,18] | < 0,001 | −0,035 [−0,049 a −0,021] | < 0,001 |
| UHPC − Convencional | −4,95 [−7,55 a −2,35] | < 0,001 | −0,116 [−0,167 a −0,065] | < 0,001 |
| UHPC − HPC | −3,09 [−5,75 a −0,43] | 0,023 | −0,081 [−0,133 a −0,029] | 0,002 |
| Moderador classe (QM) | 41,59 | < 0,001 | 40,76 | < 0,001 |

### 8.2. (removida pela F68)

A antiga análise «mesma resistência — grupo `uhpc` vs `opc`» (+65,3 %) usava o grupo D6 («o artigo chama-lhe UHPC»), que incluía misturas de 86–90 MPa. Pela F66/F67 a família UHPC é só fck > 100 MPa, e esse grupo deixa de existir na dissertação (Kiê, 28/11: «não é pra ter uhpc com menos de 100 MPa»). A pergunta «na mesma resistência, o que reduz o ci?» passa à secção 9.4.

## 9. Acréscimo F67/F68 — família, ligante e reciclado (28/11/2026, depois do congelamento)

> ⚠️ **Superada pela secção 14 (F77-b, Kiê, 07/12/2026: «Adota a nova. Escória de alto forno e cinza entra como reciclado.»).** Os números desta secção usam o reciclado antigo (só agregado ou fibra) e ficam como registo e comparação; a dissertação passou a usar a secção 14 (D-045).

> Acréscimo autorizado pela Kiê (F67, corrigido pela F68 na mesma noite). **Não altera nenhum número das secções 1–7.** Campos em `metanalise/f67_campos_composicao.csv` (`campos_composicao_F67.py`); modelos em `metanalise/composicao_F67.R`. Estrato principal, sem desconto, k 1.113 (sensibilidade sem armadura: k 1.031). F68: o ligante dos 15 pares da família UHPC (fck > 100 MPa) e afins foi lido na composição publicada (sílica ativa → «Portland com adições»); os outros pares seguem a família actual e o papel registado na revarredura de 04/10.

### 9.1. Efeito de cada campo (modelo aditivo, referência Convencional · Portland · sem reciclado)

| Termo | ci [IC 95 %] | p | CO₂ por m³ [IC 95 %] | p |
|---|---|---|---|---|
| Intercepto (referência) | 12,15 [11,42–12,88] | < 0,001 | 407,5 [382,9–432,2] | < 0,001 |
| Família HPC | −1,71 [−2,33 a −1,09] | < 0,001 | +68,7 [+24,5 a +112,9] | 0,002 |
| Família UHPC | −3,76 [−6,22 a −1,31] | 0,003 | +492,5 [+247,4 a +737,6] | < 0,001 |
| Ligante Portland com adições | −1,84 [−2,51 a −1,17] | < 0,001 | −75,9 [−98,3 a −53,6] | < 0,001 |
| Ligante álcali-ativado | −6,11 [−7,49 a −4,74] | < 0,001 | −122,4 [−179,7 a −65,1] | < 0,001 |
| Ligante alternativo | +0,44 [−2,80 a +3,67] | 0,791 | +44,9 [−81,6 a +171,3] | 0,487 |
| Reciclado (sim) | −0,07 [−1,03 a +0,88] | 0,879 | −32,8 [−76,8 a +11,1] | 0,143 |

### 9.2. Importância relativa de cada campo

| Desfecho | Campo | QM (gl) | p | ΔAIC ao retirar (ML) | R² marginal exclusivo / sozinho |
|---|---|---|---|---|---|
| ci | Família | 37,12 (2) | < 0,001 | 32,9 | 4,1 % / 3,6 % |
| ci | Ligante | 92,57 (3) | < 0,001 | 77,2 | 16,1 % / 15,8 % |
| ci | Reciclado | 0,02 (1) | 0,879 | −2,0 | 0,0 % / 0,2 % |
| CO₂/m³ | Família | 24,34 (2) | < 0,001 | 20,4 | 9,9 % / 11,7 % |
| CO₂/m³ | Ligante | 57,86 (3) | < 0,001 | 41,8 | 4,2 % / 6,2 % |
| CO₂/m³ | Reciclado | 2,15 (1) | 0,143 | 0,2 | 0,0 % / 0,0 % |

R² marginal do modelo completo: ci 19,9 %; CO₂ por m³ 16,0 %. O R² marginal é **adaptado** de Nakagawa e Schielzeth (2013): soma-se a variância amostral típica (Higgins e Thompson) ao denominador, o que não está no artigo original; a parte «exclusiva» é a diferença entre dois modelos ajustados à parte, não uma partição (pode dar ligeiramente negativa). O pseudo-R² foi retirado (F68). Sem armadura (k 1.031): ΔAIC ci ligante 65,3, família 32,9, reciclado −2,0. Leitura: no `ci` o ligante pesa mais pelas duas medidas; no CO₂ por m³ o ΔAIC põe o ligante à frente e o R² marginal a família — as medidas discordam nesse desfecho.

### 9.3. Combinações com ≥ 10 pares de ≥ 3 estudos (ci, ordem crescente)

| Família · ligante · reciclado | Pares | Estudos | ci [IC 95 %] | CO₂ por m³ [IC 95 %] |
|---|---|---|---|---|
| HPC · álcali-ativado · não | 85 | 21 | 5,23 [3,64–6,83] | 346,3 [271,0–421,6] |
| Convencional · álcali-ativado · não | 75 | 34 | 5,44 [4,09–6,80] | 290,5 [236,1–345,0] |
| UHPC · Portland com adições · não | 12 | 6 | 7,09 [3,11–11,06] | 973,6 [630,4–1.316,7] |
| HPC · Portland com adições · não | 66 | 28 | 8,69 [7,69–9,69] | 392,4 [341,7–443,2] |
| HPC · Portland · sim | 15 | 9 | 9,55 [7,51–11,60] | 407,1 [267,0–547,1] |
| HPC · Portland · não | 72 | 40 | 9,60 [8,53–10,66] | 469,3 [418,5–520,0] |
| Convencional · Portland com adições · não | 262 | 79 | 9,94 [9,09–10,78] | 330,0 [296,4–363,6] |
| Convencional · Portland · sim | 118 | 48 | 12,17 [11,10–13,23] | 371,9 [328,5–415,4] |
| Convencional · Portland · não | 381 | 208 | 12,29 [11,55–13,03] | 409,6 [384,3–435,0] |
| Convencional · alternativo · não | 11 | 5 | 12,63 [8,93–16,33] | 351,4 [221,0–481,8] |

Dados insuficientes (< 10 pares ou < 3 estudos): UHPC · álcali-ativado (3 pares, 2 estudos), UHPC · Portland (2, 2), UHPC · Portland com adições · sim (2, 2), HPC · alternativo (6, 4), Convencional · álcali-ativado · sim (2, 1), HPC · álcali-ativado · sim (1, 1). As médias da 9.3 vêm de um modelo só com as combinações elegíveis (`combo − 1`), com a variância recalculada nesse subconjunto — pesos diferentes dos da 9.1.

### 9.4. Na mesma resistência, o que reduz o ci? (F68; substitui a antiga 8.2)

Modelo `log(ci) ~ ligante + reciclado + log(fck)` (curva de potência, formato fixado antes da rodada da F66; `vi_log = vi/ci²`), k 1.113. A família não entra: é a própria resistência.

| Termo | Diferença na mesma fck [IC 95 %] | p | Reta (sensib.) | Curva log (sensib.) |
|---|---|---|---|---|
| Portland com adições | −16,3 % [−21,2 a −11,0] | < 0,001 | −1,67 (p < 0,001) | −1,75 (p < 0,001) |
| Álcali-ativado | −53,3 % [−59,5 a −46,2] | < 0,001 | −5,94 (p < 0,001) | −6,00 (p < 0,001) |
| Ligante alternativo | +18,9 % [−19,5 a +75,7] | 0,384 | +0,59 (p = 0,719) | +0,85 (p = 0,593) |
| Reciclado (sim) | −5,1 % [−12,9 a +3,4] | 0,231 | −0,22 (p = 0,649) | −0,50 (p = 0,282) |

Expoente do log(fck): −0,660 [−0,748 a −0,573]. Os três formatos concordam em sentido e significância. Ficheiro: `resultados/f68_mesma_resistencia.csv`.

## 10. Acréscimo F69 — região geográfica (28/11/2026, depois do congelamento)

> F77-b (07/12/2026): o valor ajustado por família + ligante + reciclado foi refeito com o reciclado amplo — ver 14.5.

> Acréscimo autorizado pela Kiê (F69). **Não altera nenhum número das secções 1–9.** Região = continente do país do autor de correspondência (aproximação da matriz energética local, não o local de produção). Scripts `metanalise/regiao_F69.py` e `metanalise/regiao_F69.R`; saída `resultados/f69_regiao_continente.csv`.

| Continente | Pares | Estudos | ci [IC 95 %] | ci_t [IC 95 %] |
|---|---|---|---|---|
| Europa | 420 | 121 | 9,94 [8,90–10,98] | 0,172 [0,150–0,194] |
| Ásia | 261 | 83 | 10,45 [9,14–11,75] | 0,195 [0,168–0,223] |
| América do Norte | 174 | 33 | 10,51 [8,53–12,49] | 0,229 [0,186–0,272] |
| América do Sul | 149 | 38 | 11,69 [9,82–13,57] | 0,225 [0,185–0,266] |
| Oceania | 95 | 22 | 11,85 [9,49–14,22] | 0,210 [0,160–0,261] |
| África | 14 | 5 | 11,76 [6,47–17,05] | 0,231 [0,114–0,347] |

Moderador continente (QM, gl 5): ci 4,14, p = 0,530 (com família + ligante + reciclado: 4,25, p = 0,514); ci_t 9,62, p = 0,087 (ajustado: 9,46, p = 0,092).

## 11. Acréscimo F71 — viés de publicação (29/11/2026, depois do congelamento)

> F77-b (07/12/2026): o valor ajustado por família + ligante + reciclado foi refeito com o reciclado amplo — ver 14.5.

> Acréscimo autorizado pela Kiê (F71). **Não altera nenhum número das secções 1–10.** O Egger da secção 6 continua registado, mas não mede viés de publicação nesta base (erro-padrão da variância híbrida por classe); a avaliação válida é esta.

| Análise | k / estudos | Estimativa [IC 95 %] | p |
|---|---|---|---|
| (A) Egger em log(ci), só dispersão publicada — declive | 191 / 45 | 2,29 [0,21–4,37] | 0,031 |
| (B) Periódico | 1.004 / 268 | ci 10,42 [9,72–11,12] | — |
| (B) Literatura cinzenta (teses 63/14 + congresso 46/20) | 109 / 34 | ci 11,53 [9,47–13,60] | — |
| (B) Cinzenta − periódico | 1.113 / 302 | +1,11 [−1,07 a +3,29] | 0,318 |
| (B) Cinzenta − periódico, ajustado (família, ligante, reciclado, continente) | 1.113 / 302 | +0,89 [−1,40 a +3,18] | 0,447 |

## 12. Acréscimo F72 — sensibilidades do ci_t (29/11/2026, depois do congelamento)

> Acréscimo autorizado pela Kiê (F72). **Não altera nenhum número das secções 1–11.** Estrato principal sem desconto, k 1.113, 302 estudos. Script `metanalise/sensibilidade_cit_F72.R`.

| Vida útil usada no ci_t | ci_t [IC 95 %] | Convencional | HPC | UHPC | UHPC − Conv. (p) | UHPC − HPC (p) |
|---|---|---|---|---|---|---|
| Hierarquia (principal) | 0,195 [0,181–0,209] | 0,206 | 0,171 | 0,090 | <0,001 | 0,002 |
| Média por grupo de composição, valores dos estudos | 0,179 [0,165–0,194] | 0,188 | 0,160 | 0,076 | <0,001 | <0,001 |
| Só modelos de durabilidade (média 96 anos) | 0,113 [0,106–0,121] | 0,122 | 0,095 | 0,043 | <0,001 | <0,001 |
| Só normas | 0,191 [0,179–0,203] | 0,200 | 0,165 | 0,108 | <0,001 | 0,017 |

Ressalva: 17 estudos com vida útil por modelo; no grupo «uhpc», 1 estudo (modelo) e 2 (declarada/citada).


## 13. Revisão F73 — vida útil de pontes e infraestruturas (29/11/2026)

> Decisão da Kiê (F73): sem a EN 1990, pontes e infraestruturas passam de 100 para 75 anos (categoria Normal, FHWA 2022b p. 5). **Muda só o ci_t**; o ci e todos os outros números ficam iguais. Os valores abaixo **substituem** os de ci_t das secções 4, 8.1, 10 e 12.

| Indicador | Antes (F65/F72) | Depois (F73) |
|---|---|---|
| ci_t principal | 0,195 [0,181–0,209] | **0,196 [0,182–0,210]**, IP −0,016–0,407 |
| ci_t Convencional / HPC / UHPC | 0,206 / 0,171 / 0,090 | **0,207 [0,193–0,221] / 0,172 [0,154–0,190] / 0,091 [0,040–0,141]** |
| ci_t UHPC − Conv. / UHPC − HPC (p) | <0,001 / 0,002 | <0,001 / 0,002 |
| ci_t só normas (citn) | 0,191 [0,179–0,203]; UHPC 0,108; UHPC−HPC p 0,017 | **0,200 [0,187–0,212]; UHPC 0,114; UHPC−HPC p 0,019** |
| ci_t média dos estudos (citf) / só modelos (citm) | 0,179 / 0,113 | iguais |
| ci_t por continente (p) | 0,087 (ajustado 0,092) | **0,084 (ajustado 0,088)** |
| ci_t Europa / Ásia / Am. Norte / Am. Sul / Oceania / África | 0,172 / 0,195 / 0,229 / 0,225 / 0,210 / 0,231 | **0,173 / 0,196 / 0,230 / 0,226 / 0,214 / 0,231** |

## 14. Revisão F77-b — reciclado com a definição ampla (07/12/2026)

> Decisão da Kiê (07/12/2026): «Adota a nova. Escória de alto forno e cinza entra como reciclado.» O campo «reciclado» passa a ser qualquer resíduo no traço — agregado ou fibra reciclados, mas também cinza, escória, sílica ativa e outros resíduos a substituir cimento ou como precursor álcali-ativado (`reciclado_amplo` em `f67_campos_composicao.csv`, 730 sim / 768 não; F77-a). Mesmos modelos da secção 9 (`composicao_F77b.R`, `regiao_F77b.R`, `vies_F77b.R`; resultados `resultados/f77b_*.csv`). **Não altera nenhum número das secções 1–8, 12 e 13;** substitui a secção 9 e os dois valores ajustados das secções 10 e 11.

### 14.1. Efeito de cada campo (modelo aditivo, referência Convencional · Portland · sem reciclado)

| Termo | ci [IC 95 %] | p | CO₂ por m³ [IC 95 %] | p |
|---|---|---|---|---|
| Intercepto (referência) | 12,21 [11,49–12,93] | < 0,001 | 406,8 [383,1–430,4] | < 0,001 |
| Família HPC | −1,77 [−2,39 a −1,14] | < 0,001 | +67,3 [+23,2 a +111,5] | 0,003 |
| Família UHPC | −3,84 [−6,29 a −1,38] | 0,002 | +472,6 [+227,5 a +717,8] | < 0,001 |
| Ligante Portland com adições | −1,58 [−2,34 a −0,81] | < 0,001 | −37,2 [−71,5 a −3,0] | 0,033 |
| Ligante álcali-ativado | −5,73 [−7,19 a −4,27] | < 0,001 | −84,9 [−146,3 a −23,4] | 0,007 |
| Ligante alternativo | +0,67 [−2,57 a +3,91] | 0,686 | +73,6 [−53,5 a +200,8] | 0,256 |
| Reciclado amplo (sim) | −0,45 [−1,13 a +0,23] | 0,194 | −44,4 [−76,7 a −12,1] | 0,007 |

### 14.2. Importância relativa de cada campo

| Desfecho | Campo | QM (gl) | p | ΔAIC ao retirar (ML) | R² marginal exclusivo / sozinho |
|---|---|---|---|---|---|
| ci | Família | 38,67 (2) | < 0,001 | 34,4 | 4,2 % / 3,6 % |
| ci | Ligante | 63,41 (3) | < 0,001 | 50,8 | 12,8 % / 15,8 % |
| ci | Reciclado amplo | 1,68 (1) | 0,194 | −0,3 | 0,0 % / 2,0 % |
| CO₂/m³ | Família | 22,74 (2) | < 0,001 | 18,8 | 10,0 % / 11,7 % |
| CO₂/m³ | Ligante | 11,31 (3) | 0,010 | 5,3 | 1,0 % / 6,2 % |
| CO₂/m³ | Reciclado amplo | 7,26 (1) | 0,007 | 5,3 | 0,5 % / 4,5 % |

R² marginal do modelo completo: ci 19,9 %; CO₂ por m³ 16,5 %. Sem armadura (k 1.031): ΔAIC ci ligante 45,1, família 34,4, reciclado −0,7. Leitura: no `ci` o ligante continua a pesar mais pelas duas medidas e o reciclado amplo não acrescenta informação; no CO₂ por m³ a família passa à frente pelas duas medidas e o reciclado amplo conta (p = 0,007).

### 14.3. Combinações com ≥ 10 pares de ≥ 3 estudos (ci, ordem crescente)

| Família · ligante · reciclado | Pares | Estudos | ci [IC 95 %] | CO₂ por m³ [IC 95 %] |
|---|---|---|---|---|
| HPC · álcali-ativado · sim | 75 | 19 | 4,58 [2,89–6,27] | 345,4 [267,1–423,8] |
| Convencional · álcali-ativado · sim | 67 | 26 | 5,49 [4,11–6,86] | 291,0 [234,2–347,8] |
| UHPC · Portland com adições · não | 11 | 6 | 7,19 [3,37–11,01] | 1.009,4 [645,3–1.373,4] |
| Convencional · álcali-ativado · não | 10 | 9 | 7,31 [4,45–10,17] | 301,9 [172,4–431,5] |
| HPC · álcali-ativado · não | 11 | 4 | 7,99 [5,23–10,76] | 378,8 [189,5–568,1] |
| HPC · Portland com adições · sim | 43 | 20 | 8,53 [7,50–9,57] | 385,5 [331,3–439,8] |
| HPC · Portland com adições · não | 23 | 12 | 8,65 [7,26–10,04] | 413,4 [300,2–526,6] |
| HPC · Portland · sim | 15 | 9 | 9,36 [7,35–11,37] | 404,7 [265,6–543,8] |
| HPC · Portland · não | 72 | 40 | 9,44 [8,43–10,46] | 463,3 [410,2–516,3] |
| Convencional · Portland com adições · não | 74 | 29 | 9,80 [8,52–11,07] | 342,3 [289,4–395,2] |
| Convencional · Portland com adições · sim | 188 | 57 | 9,83 [8,99–10,67] | 320,5 [284,6–356,4] |
| Convencional · Portland · sim | 120 | 49 | 12,02 [11,03–13,02] | 367,2 [326,2–408,1] |
| Convencional · Portland · não | 379 | 208 | 12,21 [11,54–12,88] | 406,4 [382,3–430,5] |

Dados insuficientes: Convencional · alternativo · não (3 pares, 2 estudos), Convencional · alternativo · sim (8 pares, 3 estudos), HPC · alternativo · não (4 pares, 2 estudos), HPC · alternativo · sim (2 pares, 2 estudos), UHPC · álcali-ativado · sim (3 pares, 2 estudos), UHPC · Portland · não (2 pares, 2 estudos), UHPC · Portland com adições · sim (3 pares, 3 estudos).

### 14.4. Na mesma resistência, o que reduz o ci?

| Termo | Diferença na mesma fck [IC 95 %] | p | Reta (sensib.) | Curva log (sensib.) |
|---|---|---|---|---|
| Portland com adições | −12,0 % [−18,1 a −5,6] | < 0,001 | −1,32 (p < 0,001) | −1,26 (p < 0,001) |
| Álcali-ativado | −50,3 % [−57,2 a −42,3] | < 0,001 | −5,44 (p < 0,001) | −5,33 (p < 0,001) |
| Ligante alternativo | +21,0 % [−18,0 a +78,5] | 0,338 | +0,88 (p = 0,587) | +1,27 (p = 0,427) |
| Reciclado amplo (sim) | −6,9 % [−12,6 a −0,9] | 0,024 | −0,56 (p = 0,094) | −0,73 (p = 0,028) |

Expoente do log(fck): −0,669 [−0,758 a −0,581]. O reciclado amplo é significativo no modelo principal (potência) e na curva log, não na reta.

### 14.5. Região e viés com o ajuste refeito

Só mudam os valores ajustados por família + ligante + reciclado: região, ci p = 0,494 (era 0,514), ci_t p = 0,087 (era 0,088); viés, cinzenta − periódico ajustado p = 0,446 (era 0,447). Médias por continente, Egger e comparação sem ajuste não mudam. Ficheiros: `resultados/f77b_regiao_continente.csv`, `resultados/f77b_vies_publicacao.csv`.
