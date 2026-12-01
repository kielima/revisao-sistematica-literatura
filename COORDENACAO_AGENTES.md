---
titulo: Coordenação entre agentes no vault da RSL
descricao: Regras para vários agentes/sessões Claude trabalharem no mesmo repositório sem conflitos nem decisões duplicadas
tags: [academico-e-pesquisa, metodologia, governanca]
status: rascunho — por confirmar pela Kiê
ultima_atualizacao: 2026-11-09
---

# Coordenação entre agentes — vault REVISÃO SISTEMÁTICA DE LITERATURA

> **Ler antes de começar qualquer frente de trabalho.** Proposta de 2026-11-09 (pedido da Kiê: «um markdown centralizando todo o fluxo de operações entre diferentes agentes»). Tudo o que está marcado **«por confirmar»** é proposta minha, ainda sem decisão da Kiê.

## 1. Porque existe este ficheiro (o incidente que o motivou)

Medido a 2026-11-09: **dois agentes trabalhavam em paralelo na mesma frente (transporte A4) sem saberem um do outro.**

| | Sessão «Metanálise» (F40) | Agente da tarefa #0619 (F41–F43) |
|---|---|---|
| Ramo | `claude/f40-a4-extracao` (32 commits, **não** integrado no `main`) | `claude/rsl-619-*`, `claude/gifted-lovelace-dv478n` → `main` (#336–#338) |
| Selecção | 152 estudos com `a4_somavel=sim` (26 lotes + releituras) | 146 estudos com pares `indeterminado` (14 lotes, ainda sem resultados) |
| Pasta de trabalho | `lotes_a4/` | `lotes_transporte/` |
| Regra da massa volúmica | só impressa ou soma do traço; «não vamos assumir nada» | impressa > soma do traço > **2.400 kg/m³** como premissa nossa (F43, Kiê 09/11) |

**60 estudos estão nas duas listas** (leitura dupla dos mesmos PDFs) e as duas regras de massa volúmica divergem. Nenhum conflito de Git (pastas diferentes), mas trabalho duplicado e critérios incompatíveis — o tipo de erro que o Git **não** detecta (conflito semântico). Resolução em §7.

## 2. Princípios (e de onde vêm)

Resumo das pesquisas de 2026-11-09; as fontes são de blogues/fornecedores e preprints, **indicativas, não normativas**.

1. **Uma tarefa, um ramo, um agente, um clone.** Isolar o diretório de trabalho de cada agente evita sobrescritas ([Augment](https://augmentcode.com/guides/git-worktrees-parallel-ai-agent-execution), [DEV](https://dev.to/jsmanifest/parallel-ai-coding-with-git-worktrees-run-multiple-agents-without-conflicts-11na)). Aqui: cada sessão em nuvem tem o seu clone; **o ramo é a unidade de posse**.
2. **Dividir por fronteira de domínio, não por ficheiro** — evitar que dois agentes toquem nos mesmos ficheiros por ângulos diferentes ([Augment](https://www.augmentcode.com/guides/how-to-run-a-multi-agent-coding-workspace)). Aqui: cada frente tem a sua pasta `lotes_*/` e o seu `aplicar*.py`.
3. **Ficheiros-ponto-quente** (configuração, registos, migrações) são onde os conflitos nascem mesmo com tarefas independentes ([Verdent](https://www.verdent.ai/guides/answers/how-parallel-agents-avoid-codebase-conflicts)). Aqui: `meta_analysis_base.xlsx`, `articles_final.xlsx`, `DECISOES_METANALISE.md`, `CLAUDE.md`, `PROMPT_E2.md`.
4. **Reivindicar antes de editar** (claim de ficheiros/globs) ([Befall](https://mcpmarket.com/server/befall)). Aqui: o **registo de frentes** da §4.
5. **Um autor por transição de estado**: agentes-trabalhadores propõem, **um só escreve** no registo/estado partilhado ([taxonomia de falhas, Zartis](https://www.zartis.com/the-distributed-systems-playbook-for-multi-agent-ai/), relato em [Reddit](https://reddit.sentinel-team.org/posts/1t49k7p/snapshots/2026-05-08T19%3A17%3A52.632086Z) — anedótico). Aqui: **só o integrador escreve nos `.xlsx`** (§5).
6. **Escritas com verificação de versão** (compare-and-swap): só gravar se a versão lida ainda for a actual ([DEV](https://dev.to/mrvlad/the-write-your-agents-lost-and-why-nothing-errored-k1n)). Aqui: antes de gravar, `git fetch` e confirmar que o `.xlsx` não mudou no `main` nem em ramo aberto desde o clone.
7. **Falhas de passagem de testemunho** são a causa mais frequente: «entregue» confundido com «feito», dois agentes a repetir a mesma acção ([Zartis](https://www.zartis.com/the-distributed-systems-playbook-for-multi-agent-ai/), [CodeWave](https://codewave.com/insights/the-agent-harness/)). Aqui: o formato de entrega da §6 e o campo `texto_completo_lido`/`figuras_vistas` só `true` se verdadeiro.
8. **Binários não se fundem** (`.xlsx`): só bloqueio/posse única resolve; no Git simples o bloqueio é só convenção ([Git LFS locking](https://github.com/git-lfs/git-lfs/blob/prove/docs/proposals/locking.md)). Aqui: convenção da §5.
9. **Rastreabilidade**: cada acção liga a um identificador de tarefa ([Tian Pan](https://tianpan.co/blog/2025-10-14-why-multi-agent-llm-systems-fail)). Aqui: o **id da tarefa** (`#0619`, `#1583`…) e o **id F-nn** em todo commit e entrada de decisão.
10. **Limite prático de 2–3 sessões em paralelo por revisor** — o gargalo é a revisão humana ([MindStudio](https://www.mindstudio.ai/blog/parallel-agentic-development-git-worktrees/)). Aqui: **máx. 2 frentes de escrita em simultâneo** (por confirmar).

## 3. Mapa de posse (quem pode escrever o quê)

| Recurso | Dono (único escritor) | Os outros |
|---|---|---|
| `meta_analysis_base.xlsx` (`dados_fck`) | **Integrador** da frente activa (§5) | só entregam JSON + `aplicar*.py` |
| `articles_final.xlsx` | sessão da triagem/E2 em curso | idem |
| `metanalise/DECISOES_METANALISE.md` | cada frente acrescenta **só no fim**, com id F-nn reservado (§4) | não reescrever entradas alheias |
| `lotes_etapa2/PROMPT_E2.md` | sessão da E2 | só propõem regra nova |
| `CLAUDE.md` (resumo de estado) | **uma entrada por frente fechada**, no PR dessa frente | não editar entradas de outras frentes |
| `lotes_<frente>/` | agente da frente | só leitura |
| PDFs (Drive) | só Drive; escrita via `push-to-drive.yml` / `shrink-drive-pdf.yml`; recortes temporários → lixo no fim | nunca no repo (público, direitos de autor) |
| Dissertação (Word) | sessão local «Texto Dissertação» (skill `dissertacao-tracked-changes`) | pedem por `SendMessage`/tarefa, não editam |
| Supabase (tarefas #nnnn) | quem tem a tarefa; comentário ao fechar | não fechar tarefa alheia |
| Site (`kielima-site`) | repositório próprio, PRs próprios | — |

## 4. Registo de frentes activas (reservar ANTES de começar)

Regra: antes de uma frente nova, **ler esta tabela, correr o §8.1, e acrescentar uma linha por PR pequeno** (só este ficheiro). Se já houver linha para a mesma pasta/ficheiro/tema, **parar e perguntar à Kiê** quem fica com ela.

| Frente | Id F | Tarefa | Ramo | Pasta | Ficheiros partilhados que vai escrever | Estado |
|---|---|---|---|---|---|---|
| A4 fase 2 — extracção por estudo (a4_somavel=sim) | F40 | — | `claude/f40-a4-extracao` | `lotes_a4/` | `dados_fck` (por gravar) | extracção feita (152 estudos + 35 relidos); **superada** pela lista única F45/F46 (decisão da Kiê em #1828/#1829) — ramo só como referência cruzada (F51) |
| A4 fases 1–3 — classificação/lotes/motor | F41–F43 | #0619 | `claude/rsl-619-*` | `lotes_transporte/`, `metanalise/` | `dados_fck` (por gravar) | F41–F43 no `main` |
| A4 fase 2 — leitura dos 86 estudos de `lotes_transporte/` que o F40 **não** cobre | F44 | #1805 | `claude/rsl-1805-a4-fase2-lotes` | `lotes_transporte/` (`restante_loteNN.json`, `resultado_loteNN.json`, `aplicar.py`) | `dados_fck` cols 87–97 | leitura concluída em 2026-11-11 (PRs #340/#341 em `main`; ver F44); **gravada em 2026-11-15 pela F46** |
| A4 fase 2 — **lista única**: releitura dos 60 estudos em comum F40×F42 pelo prompt da F42 (decisão da Kiê, #1828, opção b — responde à pergunta 1 do §10) | F45 | #1805 | `claude/rsl-1805-a4-comum60` | `lotes_transporte/` (`comum_loteNN.json`, `resultado_comum_loteNN.json`, `aplicar.py`) | `dados_fck` cols 87–97 | leitura concluída em 2026-11-15 (60 estudos, 323 pares; ver F45); **gravada em 2026-11-15 pela F46** |
| A4 fase 2 — **gravação** da F44+F45 em `dados_fck` (integrador: agente RSL, decisão da Kiê em #1829, opção a) | F46 | #1805 | `claude/rsl-1805-gravar-a4-fase2` | `lotes_transporte/` (`aplicar.py`) | `meta_analysis_base.xlsx` `dados_fck` cols 87–97 (721 pares de 146 estudos; 36 pares com massa volúmica retida — #1831, #1832, RØNNING) | gravado em 2026-11-15 (ver F46) |
| Limiar 20 MPa como filtro do painel/modelo (`FCK_MIN=20`); escape do par 3419 l.1002; docstrings F22→F33 (achado do Portfólios, 16/11) | F47 | — (chamado @Metanalise) | `claude/gifted-lovelace-3dbsge` | raiz, `metanalise/` | `meta_analysis_base.xlsx` `dados_fck` l.1002 col 13 (`observacoes`, só carimbo); `metanalise-export.py`; `metanalise/dados_metanalise.csv`; `metanalise/resultados/forest_site.json` | feito em 2026-11-16 (ver F47); por confirmar pela Kiê |
| A4 fase 3 — **motor de cálculo** (grelha 0–300 km × 4 modos SIDAC, massa F43/F46), só leitura | F48 | #1806 | `claude/rsl-1806-motor-a4` | `metanalise/` | `metanalise/motor_a4.py`, `transporte_a4_motor.csv`, `transporte_a4_grelha.csv`, `transporte_a4_sidac.json` (novos; nenhum `.xlsx` tocado) | feito em 2026-11-16 (ver F48); pontos (a)–(c) por confirmar pela Kiê |
| A4 fase 4 — **validação** do motor contra os 140 pares com `co2_a4` publicado, só leitura | F49 | #1807 | `claude/rsl-1807-validar-a4` | `metanalise/` | `metanalise/validar_a4.py`, `transporte_a4_validacao.csv`, `VALIDACAO_A4_1807.md` (novos; nenhum `.xlsx` tocado) | feito em 2026-11-16 (ver F49); recomendação de sensibilidade de factor por confirmar pela Kiê |
| Releitura dos casos «por confirmar» da F44 — #1830 (10 estudos), #1831 (massa seca) e #1832 (3 SUSPEITO), a pedido da Kiê; só evidência, sem gravação | F50 | #1830, #1831, #1832 | `claude/rsl-1830-releitura-a4` | `lotes_transporte/` (`releitura_1830_A.json`, `releitura_1830_B.json`, `RELEITURA_1830_1832_2026-11-16.md`) | nenhum `.xlsx` tocado | feito em 2026-11-16 (ver F50); decisões da Kiê pendentes nas três tarefas |
| A4 fase 2b — massa volúmica dos 124 estudos somáveis fora das 14 listas (92 `sim` + 32 `provavel`), prompt F42, lista única; gravação pelo integrador (F46) | F51 | #1860 | `claude/rsl-1860-a4-fase2b` | `lotes_transporte/` (`fase2b_loteNN.json`, `resultado_fase2b_loteNN.json`, `aplicar.py`), `metanalise/` | `meta_analysis_base.xlsx` `dados_fck` cols 87–97 (493 pares de 124 estudos; massa em 254; 56 retidos — #1831/#1832/premissa); `transporte_a4_motor.csv`, `transporte_a4_grelha.csv` refeitos | gravado em 2026-11-17 (ver F51); premissas e DERIVADA por confirmar pela Kiê |
| Aplicação da decisão da Kiê na #1830 (F50 → «só enquadramento» = `provavel`; ESPARHAM → `indeterminado`; SKIBICKI in situ declarado); rótulos de confiança do motor refeitos | F52 | #1830 | `claude/gifted-lovelace-d5j2w0` | `lotes_transporte/` (`aplicar_1830.py`), `metanalise/` | `meta_analysis_base.xlsx` `dados_fck` cols 87 (2 células, ESPARHAM) e 97 (carimbo em 66 linhas dos 10 estudos); `motor_a4.py`, `transporte_a4_motor.csv`, `transporte_a4_grelha.csv` | gravado em 2026-11-17 (ver F52); generalização `provavel_F42`/`declarado_F42` aos estudos F45/F51 por confirmar |
| #1810 — idade do ensaio dos 16 estudos entrados no painel depois de 04/10 (45 pares), lista final dos 317 pares sem idade com motivo | F53 | #1810 | `claude/gifted-lovelace-kvj3qh` | `lotes_idade/` (`lote20/21.json`, `resultado_lote20/21.json`, `aplicar_1810.py`, `IDADE_VAZIA_2026-11-18.csv`, `RELATORIO_1810_2026-11-18.md`) | `meta_analysis_base.xlsx` `dados_fck` col 10 (10 células → 28; 1 célula limpa) e col 13 (carimbo em 48 linhas); `metanalise/dados_metanalise.csv` | gravado em 2026-11-18 (ver F53); releitura dos 96 estudos de 04/10 por confirmar (recomendação: não) |
| #1812 — intervalos de confiança: contagem do potencial (328 estudos QG = 0; 6 estudos por ler) e lote IC-C | F54 | #1812 | `claude/gifted-lovelace-ozohc0` | `lotes_ic/` (`lote_icC.json`, `resultado_icC.json`, `aplicar_icC.py`) | `meta_analysis_base.xlsx` `dados_fck` cols 26–33 (25 IC do fck novos, 4 corrigidos, 4 IC do CO₂, 4 limpos), col 8 (HAFEZ 2684: 4 fck de projecto → medido, por confirmar), col 13 (carimbo em 12 linhas), cols 38–39 recalculadas; `metanalise/dados_metanalise.csv`; `metanalise/resultados/forest_site.json` | gravado em 2026-11-21 (ver F54) |
| Aplicação da decisão da Kiê na #1831 («C»: massa volúmica por tipo de fabricação; a seca em estufa não substitui a fresca; pré-fabricado usa a massa do elemento, seca marcada; coerência CO₂/A4) nos 27 pares retidos pela F46/F51 | F55 | #1831 | `claude/gifted-lovelace-x1jqfl` | `lotes_transporte/` (`aplicar_1831.py`, `aplicar.py`), `metanalise/` | `meta_analysis_base.xlsx` `dados_fck` cols 88–90 (16 massas, 26 origens/citações), col 87 (2 células, PAULA JUNIOR → `elemento_prefabricado`), col 97 (carimbo em 27 linhas); `motor_a4.py`, `transporte_a4_motor.csv`, `transporte_a4_grelha.csv` | gravado em 2026-11-22 (ver F55); IRSHIDAT l.886 passa a #1832 |
| #1336 — fluxograma PRISMA 2020 do desenho de 4 etapas: documento reescrito, script de contagem por filtro explícito, CSV e SVG de exclusões por critério (#0594) | F56 | #1336, #0594 | `claude/gifted-lovelace-3nkhpl` | `00_REFERENCIAS/PRISMA/` (`FLUXOGRAMA_PRISMA_2020_DOC.md`, `contar_funil_prisma.py`, `FUNIL_PRISMA.csv`, `EXCLUSOES_POR_CRITERIO.svg`), `metanalise/DECISOES_METANALISE.md` | nenhum `.xlsx` tocado | feito em 2026-11-22 (ver F56); regularizações de `etapa_saida`/`criterio_saida` listadas, por decidir |
| #1969 — decisões da revisão da v20 (ci primário, D2/D5–D8 fechadas, A2 como sensibilidade em vez de QH, corte de dados 03/12) e sensibilidade A2 | F57 | #1969, #1971 | `claude/gifted-lovelace-4yssat` | `metanalise/DECISOES_METANALISE.md`, `metanalise/exportar_a2.py`, `metanalise/sensibilidade_a2.R`, `metanalise/resultados/sensibilidade_a2*.csv`, `a2_por_par.csv` | nenhum `.xlsx` tocado | feito em 2026-11-22 (ver F57) |
| #1832 — massa volúmica dos 3 SUSPEITO (GRENGG, BAYKARA, RABIE) | F58 | #1832 | `claude/rsl-1832-massa-suspeito` | `lotes_transporte/` (`aplicar_1832.py`) | `meta_analysis_base.xlsx` `dados_fck` cols 88–90, 97 (3 linhas) | feito em 2026-11-25 (ver F58) |
| Linha crítica até 02/12 (só planeamento, `metanalise/LINHA_CRITICA_2026-12-02.md`) | — | #1976 | `claude/retomada-confirmacao-pdf-6tsyhg-tnc4ro` | `metanalise/` | nenhum `.xlsx` | proposta de 26/11, aguarda D1–D4 |
| #1808 parte R — sensibilidade do ci ao A4 (grupo `sim`, 50–300 km, SIDAC ×1/×1,5/×2,5) | F59 | #1808 | `claude/gifted-lovelace-51d124` | `metanalise/` (`sensibilidade_a4.R`, `resultados/sensibilidade_a4.csv`) | nenhum `.xlsx` | feito em 2026-11-27 (ver F59); painel por fazer |
| D2 da linha crítica — secundários só como sensibilidade, só os 9 prováveis (#1811) | F60 | #1811 | `claude/retomada-confirmacao-pdf-6tsyhg-tnc4ro` | `metanalise/` | nenhum `.xlsx` | decisão registada 27/11; leitura dos 8 por fazer (PDFs pela Kiê) |
| D3 da linha crítica — buscas não actualizadas, passa a limitação (#1971) | F61 | #1971 | `claude/retomada-confirmacao-pdf-6tsyhg-tnc4ro` | `metanalise/` | nenhum `.xlsx` | decisão registada 27/11 |
| D4 da linha crítica — corte de dados seg 30/11 23:59, rodada final ter 01/12, congelamento qua 02/12 (#1976) | F62 | #1976 | `claude/retomada-confirmacao-pdf-6tsyhg-tnc4ro` | `metanalise/` | nenhum `.xlsx` | decisão registada 27/11; **depois do corte, nenhum PR altera os `.xlsx` até 02/12** |
| A4 como tabela na dissertação + controlo interactivo no painel (#1808 parte painel) | F63 | #1808 | `claude/retomada-confirmacao-pdf-6tsyhg-tnc4ro` | `metanalise/` + kielima-site `public/metanalise/`, `public/assets/metanalise.*` | nenhum `.xlsx` | decisão 27/11; correr `exportar_a4_site.R` + `inserir_a4_site.py` na rodada final |
| Ajuste do modelo com `sparse = TRUE` (mesmos resultados, ~50× mais rápido) | F64 | #1976 | `claude/retomada-confirmacao-pdf-6tsyhg-tnc4ro` | `metanalise/funcoes_modelo.R`, `metanalise_rma_mv_REML_v5.R` | nenhum `.xlsx` | testado 28/11 contra todos os resultados integrados |
| Rodada final antecipada para 28/11 e números congelados (`RESULTADOS_CONGELADOS_2026-11-28.md`) | F65 | #1976 | `claude/retomada-confirmacao-pdf-6tsyhg-tnc4ro` | `metanalise/` | nenhum `.xlsx` | **CONGELADO a 28/11: nenhum PR altera os `.xlsx` nem `metanalise/resultados/` sem nova decisão da Kiê** |
| F66–F74 usados por outras sessões sem linha neste registo (ver `metanalise/DECISOES_METANALISE.md`) — linha acrescentada a 01/12 | F66–F74 | — | — | — | — | registo atrasado; consultar sempre o último `## F` de DECISOES antes de reservar |
| A4 no painel por volume total da obra × distância (superfície 3D, viagens de caminhão) | F75 | #1808 | `claude/retomada-confirmacao-pdf-6tsyhg-tnc4ro` | `metanalise/exportar_a4_site.R`, kielima-site `public/metanalise/`, `public/assets/` | nenhum `.xlsx` | 01/12 |
| A4 no painel por família / reciclado / ligantes alternativos (16 cenários) | F76 | #1808 | `claude/retomada-confirmacao-pdf-6tsyhg-tnc4ro` | `metanalise/exportar_a4_site.R`, `inserir_a4_site.py`, kielima-site `public/` | nenhum `.xlsx` | 01/12 |
| _próximo id livre_ | **F77** | | | | | |

Ids F-nn: reservar o seguinte na tabela **antes** de o usar em commit ou em `DECISOES_METANALISE.md` (evita duas frentes com o mesmo número).

## 5. Ficheiros binários (`.xlsx`) — padrão «JSON paralelo, integrador único»

É o que o projecto já faz (resultados em JSON + `aplicar*.py`); passa a ser regra explícita:

1. Agentes em paralelo produzem **só artefactos de texto** (JSON/CSV/`.py`/`.md`) na pasta da sua frente — fundem-se bem em Git.
2. **Um integrador por vez** corre o `aplicar*.py` e faz **um só commit** do `.xlsx` no fim do lote/etapa (menos histórico: cada commit guarda ~6 MB).
3. Antes de gravar: `git fetch`; clone/ramo novo a partir do `main` actual; confirmar que nenhum ramo aberto alterou o `.xlsx` (§8.2); gravar; rodar os scripts de recálculo (`recalcular_ci.py`, `classificar_base_portland.py`…) conforme a frente; PR; **só então** o próximo integrador começa.
4. `aplicar*.py` só preenche células vazias (ou usa lista explícita de excepções) e é idempotente; correr `aplicar.py` seguido de `aplicar_verif.py` quando existirem os dois.
5. Nunca resolver conflito de `.xlsx` «escolhendo um lado»: refazer o `aplicar` sobre o `main` actual.
6. Backups: não commitar (`02_ARQUIVOS ANTERORES/` está no `.gitignore`); o commit anterior é o backup.

## 6. Formato de entrega de um agente (testemunho)

Ao terminar, cada agente deixa **no ramo da frente** (e não só no chat):

- ficheiro(s) de resultado em `lotes_<frente>/resultado_*.json` (nomes com o nº do lote, nunca reutilizar ficheiros do scratchpad);
- o que **não** fez (estudos com leitura parcial, figuras não vistas) em campo explícito;
- entrada no `DECISOES_METANALISE.md` com **data, autor, id F-nn, id de tarefa, onde está aplicada** e «por confirmar» se for decisão minha;
- commit + push (o hook de paragem recusa ficheiros por commitar);
- depois do push, PR para o `main` (criado pronto para revisão) e subscrição dos eventos do PR.

«Concluído» só vale com o ficheiro no repositório. Erro apanhado por amostragem → auditar o lote inteiro desse agente (regra da Kiê, 2026-08-31).

## 7. Regras de decisão entre frentes

1. **Critério de dados: decide a Kiê, uma pergunta de cada vez, em texto no chat.** Sem decisão escrita, vale a regra mais restritiva («não vamos assumir nada»).
2. **Duas regras em conflito: vale a mais recente aprovada pela Kiê e a mais antiga é marcada «superada por Fnn»** (como a F30 superou a F29). A F43 (massa volúmica 2.400 kg/m³ como premissa «nossa») é posterior à regra estrita do F40 → **vale a F43**; os valores do F40 com massa volúmica de outra origem mantêm-se, com a origem registada por par (impressa / soma do traço / premissa). **Por confirmar** que isto não contradiz a intenção da Kiê.
3. **Trabalho duplicado:** o segundo agente a descobrir a duplicação para, regista-a no §4 e comunica à Kiê; não apaga nem reescreve o trabalho do outro.
4. Decisões minhas ainda não validadas ficam «por confirmar» (regra de 2026-10-04).

## 8. Checklists

### 8.1 Antes de começar (30 segundos)
```bash
git fetch origin
git branch -r                                   # ramos abertos
git log origin/main --since="7 days ago" --format='%h %ad %s' --date=short
git diff --name-only origin/main...origin/<ramo> # o que cada ramo aberto toca
```
Ler o §4. Se alguém já toca na mesma pasta/ficheiro/tema → parar.

### 8.2 Antes de escrever num `.xlsx`
```bash
git fetch origin
for b in $(git branch -r | grep -v HEAD); do git diff --name-only origin/main...$b | grep -E '\.xlsx$' && echo "  ^ $b"; done
```
Resultado vazio = livre. Qualquer linha = esse ramo é o integrador activo; esperar ou combinar com a Kiê.

### 8.3 Ao fechar
Resultados no ramo → decisão registada → `CLAUDE.md` (uma linha de estado) → PR → §4 actualizado (estado «feito»).

## 9. Regras permanentes do repositório (resumo, vigentes desde 2026-11-02)

- Clone **novo** a partir do `main`; nunca fazer push de cópia anterior à reescrita de 2026-11-02.
- Ramos existentes: apagar só com autorização; branches `scratch/*` para transportar PDFs **não** se usam.
- PDFs só no Drive; nunca dados pessoais da Kiê (email) a serviços externos.
- Convenção de nomes, índices de colunas e armadilhas do conector do Drive: ver `CLAUDE.md`.

## 10. Por confirmar / perguntas à Kiê

1. ~~Quem fica com a **extracção A4**: manter os 152 estudos já lidos (F40) e usar o F42 só para os 86 estudos que o F40 não cobre, ou unificar numa única lista?~~ **Respondida pela Kiê em 2026-11-15 (#1828): opção b, lista única** — os 60 em comum são relidos pelo prompt da F42 (frente F45); a fase 2 do A4 em `lotes_transporte/` passa a cobrir os 146 estudos das 14 listas num só formato.
2. **Máx. 2 frentes de escrita** em simultâneo — aceite?
3. O registo da §4 vive neste ficheiro (PR pequeno por linha) — ou prefere que viva na tarefa do Supabase?
4. ~~Quem é o **integrador** por defeito do `meta_analysis_base.xlsx`: a sessão «Metanálise»?~~ **Respondida pela Kiê em 2026-11-15 (#1829): opção a** — o agente RSL grava a fase 2 do A4 (F44+F45) em branch `claude/rsl-1805-*` + PR, com o diff explicado linha a linha (frente F46). A regra do §5 continua: um integrador por vez, `aplicar.py` só em células vazias, verificação de que nenhum ramo aberto tocou o `.xlsx` antes de gravar.
