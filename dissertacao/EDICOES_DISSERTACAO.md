# Registo de edições da dissertação (tracked changes)

Gerido pela skill `dissertacao-tracked-changes`. Uma linha por pedido; estados: `pendente`, `enviado (cartão, data)`, `aplicado (tracked, data)`, `por resolver (motivo)`.

| id | data | origem | secção alvo | texto proposto | estado |
|---|---|---|---|---|---|
| — | 2026-10-18 | teste do canal (sessões locais) | introdução/metodologia (parágrafo livre) | teste de edição com tracked changes no `v20`; **por confirmar** se as revisões estão no ficheiro | aplicado e confirmado (2026-10-23, workflow `ler-revisoes-docx.yml`, run 39678132534): 3 alterações em tracked changes (autor Claude, 18/10) numa frase da Introdução do v20.docx — vírgula removida, oração redundante «, principal ligante do concreto,» removida, «insubstituível» → «dificilmente substituível» — com 3 comentários |

## Perguntas de agosto/2026 ainda abertas no v20.docx (comentários do autor «Claude», 19/08)
Respostas propostas em 2026-10-23; E-001 aplicada ao Word em 2026-11-02 (lote abaixo); E-002 a E-004 já resolvidas em agosto — dependem da Kiê (e, quando aprovadas, de um cartão para a sessão local).

| id | origem | pergunta | resposta proposta | estado |
|---|---|---|---|---|
| E-001 | glossário vs. secção ABCIC/SNIC (capítulo «Desmaterialização da Construção Civil») | MRV: «Monitoramento» ou «Mensuração»? E o resto da frase | **APROVADO pela Kiê em 2026-10-23.** Fonte lida por completo: SNIC (SEGS, 01/12/2020), p. 2: «um sistema de Monitoramento, Relato e Verificação (MRV) robusto e confiável seja implementado» antes de uma política de precificação de carbono. Penna (2025, página ABCIC, 100%) e Roadmap Net Zero 2025 (PDF ABCP, 44 p.) NÃO têm MRV, RenovaCalc nem EPD. Reescrever a frase «A ABCP e a ABCIC recomendam a adoção de EPDs setoriais, o uso da ferramenta RenovaCalc e a construção, no médio prazo, de um sistema de mensuração, relato e verificação (MRV) robusto, considerado pré-requisito para a eventual implantação do mercado regulado de carbono brasileiro (SNIC, 2015; Penna, 2025).» por: **«O setor defende que, antes da entrada em vigor de uma política de precificação de carbono, seja implementado um sistema de Monitoramento, Relato e Verificação (MRV) robusto e confiável (SNIC, 2020).»** EPDs setoriais e RenovaCalc saem (sem fonte lida). Pendentes à parte: ano da referência SNIC (2015 → 2020 pelo documento) e «ABCIC» (a fonte nomeia SNIC e ABCP). | aplicado (tracked, 2026-11-02); pendente a entrada SNIC 2015/2020 na lista de referências |
| E-002 | correções da banca #1100 | «Simplificar» as strings de busca: (a) apagar o relato das 3 tentativas ou (b) só cortar redundância? | **Recomendação (b)**, com o relato condensado numa frase («testaram-se strings de maior e menor abrangência; a final recuperou N documentos») e as strings intermédias movidas para apêndice. Mantém o rigor do processo iterativo (PRISMA) e atende à banca. | resolvido fora deste registo (#1100, 19/08/2026: Kiê cortou as tentativas intermédias) |
| E-003 | correções da banca #1105 | Origem de fck = 29 MPa (CC) e 121 MPa (UHPC) no fim de «Unidade Funcional» | **UHPC 121 MPa: coincide com a mediana do fck das 39 observações UHPC da metanálise (121,5 MPa; `metanalise/dados_metanalise.csv`, família `uhpc`).** **CC 29 MPa: não coincide com nenhuma mediana atual** (opc 35,0; concreto armado 34,5; reciclado 34,1; todos 39,4) — pode vir de uma versão anterior do banco ou de um estudo específico. **Por confirmar** antes de citar; sugestão: citar a mediana da metanálise para ambos e atualizar o valor de CC. | resolvido fora deste registo (#1105, 19/08/2026: SUMITOMO; PIMENTEL; JACINTHO, 2021) |
| E-004 | correções da banca #1126 | IPCC/ONU nas referências: expandir a sigla? | **Sim, expandir** — pedido da banca (Renata), a ABNT permite as duas formas e a expansão não custa nada: «INTERGOVERNMENTAL PANEL ON CLIMATE CHANGE (IPCC).» e «ORGANIZAÇÃO DAS NAÇÕES UNIDAS (ONU).» nas 3 entradas. | resolvido fora deste registo (#1126, 19/08/2026) |

## Lote de 2026-11-02 (sessão local «Texto Dissertação», edição direta no v20.docx, autor «Claude», 29 comentários)
Escolhas da Kiê nessa sessão: números do funil como marcadores [N]; só decisões fechadas; texto do fck alinhado ao código. O registo ficou num clone temporário sem commit e foi reconstruído a 2026-12-03 a partir do histórico da sessão. A última coluna diz o que as entradas D-xxx posteriores mudaram.

| id | origem | secção alvo | o que mudou | estado (02/11) | depois |
|---|---|---|---|---|---|
| E-005 | CRITERIOS (4 etapas), F18/F20/F30, Etapa 3 | Protocolo: lista de critérios e Tabela 6 | lista antiga apagada; critérios em 4 etapas, limiar de 20 MPa (#1332), aceitação do CO2, regionalização | aplicado (tracked); normas e USGS por conferir/referenciar | #1332: checklist em D-013, pendente |
| E-006 | #1331 | Protocolo | parágrafo sobre viés de relato e relatórios não recuperados | aplicado; [N] por contar | [N] por D-020/D-021; restante em D-013, pendente |
| E-007 | Etapa 1, critério 5 | Buscas nas bases | frase do acesso aberto corrigida | aplicado | — |
| E-008 | reestruturação 24/08 | Triagem (N8N) | parágrafo: triagem refeita em 4 etapas | aplicado | — |
| E-009 | checklist QA–QG, terços, #1333 | Controle de qualidade | Q1–Q6 → QA–QG; nota de corte → terços; justificativa | aplicado; [N]; remissão «Gráfico 5» a corrigir no campo | substituído por D-008 (corte 4,0/7, não terço; aplicado 29/11) |
| E-010 | funil vivo | Resumo (PRISMA) | parágrafo reescrito com [N]; revisões sem ACV | aplicado; Figura 11 por refazer (#1336) | — |
| E-011 | A9/F16, 5b, F1/F9, F38–F40, #1583 | Normalização | CO2 por m3, créditos, módulos EN 15804 e A4 SIDAC, fck sem conversões (Tabela 7 apagada), idade 28 d | aplicado; SIDAC/EN 206/EHE-08 por referenciar | idade: D-009 (aplicado 29/11) |
| E-012 | F22/F33 | ci_t | hierarquia da vida útil | aplicado; desfecho primário ci × ci_t por decidir (A6) | decidido na F57 (ci primário, ci_t secundário) |
| E-013 | A1, #0311 | Modelo e Análise estatística | estrutura estudo/formulação; link do GitHub | aplicado | — |
| E-014 | F22 | Resumo, abstract, ACV, próximos passos | unidade do ci_t com m3; 101/174 → [N] | aplicado | — |
| E-015 | B5–B7, D2/D5–D8, A6 | Famílias, subgrupos, Egger, §807 | só comentários a apontar o desatualizado | por resolver (decisões por confirmar) | famílias D2/D5–D8 e A6 fechadas na F57; ver D-001…D-014 |

## Pendentes do congelamento de 28/11/2026 (F65) — para a sessão do Word

**Fonte única dos números:** `metanalise/RESULTADOS_CONGELADOS_2026-11-28.md` (todos com vírgula decimal, prontos a copiar). **Decisões:** `metanalise/DECISOES_METANALISE.md` (F-id ao lado de cada item). Nenhum destes itens foi ainda aplicado ao Word; estado inicial `pendente`. Aplicar com a skill `dissertacao-tracked-changes` (alterações controladas no original) e actualizar o estado aqui.

| id | secção alvo | o que entra | fonte | estado |
|---|---|---|---|---|
| D-001 | Resultados — corpus e PRISMA (#1937, #1942) | Fluxograma e números: 5.093 → 2.630 duplicados → 2.463 → 272 (E1) → 2.191 → 6 sem texto → 2.185 → 1.643 (E2) → 542 → 18 (E3) → 524 → 58 revisões → **466 corpus** → 104 sensibilidade → **362 principal**; 1.498 pares de 398 estudos; [N] do corpus = 466 | congelado §1–2; `00_REFERENCIAS/PRISMA/FLUXOGRAMA_PRISMA_2020_DOC.md`; F56 | aplicado (conferido na v21 a 2026-12-07: matriz de conformidade, elemento 20) |
| D-002 | Resultados — resultado principal (#1937) | **ci = 10,54 [9,87–11,20] kg CO₂-eq/(m³·MPa)**, k 1.113, 302 estudos; IP 0,32–20,75; τ² 23,17 / 3,88; I² 99,95 %; Q e p | congelado §3 | aplicado (tracked, antes de 2026-11-29; 5.1.1 com Tabela 12) |
| D-003 | Resultados — análises do modelo (#1937) | principal + sensibilidade 10,19; CV assumido 5/10/15 %; com desconto 10,38; só Portland 10,78; **ci_t 0,195 [0,181–0,209]** kg CO₂-eq/(m³·MPa·ano) | congelado §4; F33, F57 | aplicado (tracked, 2026-11-29: 5.1.1 ci_t; 5.1.2 com Tabelas 13 e 14) |
| D-004 | Resultados — famílias e moderadores (#1937) | 7 famílias (concreto armado 15,53 … geopolímero 5,16); moderadores família e base Portland p < 0,001; idade do ensaio p = 0,729 | congelado §5; D2/D5–D8 | superado pelas D-015, D-016 e D-045 (as 7 famílias deram lugar a classes de resistência + ligante/reciclado); fechado 2026-12-07 |
| D-005 | Resultados — viés e robustez (#1937) | Egger multinível (declive 0,803, p < 0,001); leave-one-out 10,30–10,58 | congelado §6 | substituído por D-019 (o Egger de §6 não mede viés nesta base) |
| D-006 | Resultados — sensibilidades (#1937) | A2 (10,72 vs 10,54, moderador p = 0,482); corpo de prova (cubo vs cilindro p = 0,268); **A4 como tabela** (sem A4 10,54 → 100 km 10,80 → pior caso 12,42, +17,9 %); secundários 10,46 (31 pares, 6 estudos) | congelado §7; `metanalise/resultados/tabela_a4_dissertacao.md`; F57, #1454, F59/F63, F60 | aplicado (tracked, 2026-11-29: 5.1.1 ci_t; 5.1.2 com Tabelas 13 e 14) |
| D-007 | Método — modelo | `rma.mv` (metafor), REML, efeitos aleatórios estudo/formulação, **matrizes esparsas** (F64); vi publicado + híbrido (A3–A5); `ci` = desfecho primário, `ci_t` secundário (F57) | F64, A3–A6, F57 | aplicado (tracked, 2026-11-29) |
| D-008 | Método — estratificação por qualidade (#1333) | 7 itens E4; corte 4,0/7 = percentil 33 com empates a subir; 104 abaixo (22 %, não 33 %, por 63 empates em 4,0) | `metanalise/LINHA_CRITICA_2026-12-02.md` §1; F56 | aplicado (tracked, 2026-11-29) |
| D-009 | Método — idade do ensaio (#1583) | hierarquia: ensaio próprio > idade escrita no artigo > norma citada > notação de norma (Cxx/yy, HA-xx) > vazio | CLAUDE.md (idade, 04/10); F53 | aplicado (tracked, 2026-11-29) |
| D-010 | Método — vida útil do `ci_t` | hierarquia declarada > citada > norma pela aplicação > 50 anos (premissa nossa, explícita) | F33 | aplicado (tracked, 2026-11-29) |
| D-011 | Método — transporte A4 | fórmula A4 = factor SIDAC × massa volúmica × distância; só grupo `sim` (prováveis à parte); factores ×1,5/×2,5; painel interactivo com superfície 0–300 km | F38, F40, F43, F59, F63 | aplicado (tracked, 2026-11-29) |
| D-012 | Limitações | buscas até 15/04/2025 (F61); secundários só como sensibilidade, 6 de 9 lidos — FERNANDO 2021 e SALAS 2018 em falta (F60); A4 sem regresso em vazio e massa 2.400 kg/m³ quando não declarada (F43/F48); 886 pares sem formato de corpo de prova escrito (#1454) | F60, F61, F48, #1454 | aplicado (conferido na v21 a 2026-12-07: 7.1 Limitações cobre buscas até 15/04/2025, secundários em parte, A4 com 2.400 kg/m³ e sem volta, corpo de prova não informado) |
| D-013 | Método — #1331 e #1332 | justificativas pedidas nessas tarefas — enunciado e checklist copiados do app em `dissertacao/D-013_ENUNCIADOS_1331_1332.md` (os [N] já entraram por D-020/D-021; falta conferir na v20 os pontos restantes: limitação da direção do viés, NBR 6118 item 8.2.1, comparação com EN 1992/ACI 318, sem conversão cubo→cilindro) | tarefas #1331/#1332 | aplicado e aceito (D-046, 2026-12-07) |
| D-014 | Discussão, Conclusão, Resumo (#1938–#1940, prazo 11/12) | escrever a partir de D-001…D-012 | congelado | Discussão (D-022), Conclusão (D-024) e Resumo/Abstract (D-025) aplicados em 29/11 |
| D-015 | Resultados 5.1.3 — classes de resistência (F66) + Método + Discussão | Classes Convencional (≤ 50), HPC (50–100), UHPC (> 100 MPa) pelo fck: ci 11,02 / 9,16 / **6,07**, UHPC − HPC −3,09 (p = 0,023), ci_t UHPC − HPC −0,081 (p = 0,002); análise «mesma resistência» do grupo antigo removida (F68). Na 5.1.3 as classes entram antes das famílias (por confirmar). Método: definição das classes + metarregressão; Limitações: 19 pares UHPC e extrapolação | congelado §8; F66 | aplicado (tracked, 2026-11-29: Método «Famílias de resistência e moderadores» + 5.1.3 com Tabela 15) |
| D-016 | Toda a dissertação + 5.1.3 + Método + Discussão (F67) | «Família» passa a ser só Convencional / HPC / UHPC (pelo fck); os 7 grupos D1–D8 viram os campos «ligante» e «reciclado», e o concreto armado vira marca de fronteira (sensibilidade). Trocar o termo «família» em todo o texto já proposto (Tabela 14, moderadores). Resultados: ligante e família influenciam ci e CO₂/m³ (p < 0,001), reciclado não; combinações elegíveis com menor ci: HPC + álcali 5,23, Convencional + álcali 5,44, UHPC + Portland com adições 7,09; na mesma resistência álcali −53 %, adições −16 % (F68, §9.4); nenhum «UHPC» abaixo de 100 MPa no texto. Medida de importância principal por decidir | congelado §9; F67, F68 | aplicado (tracked, 2026-11-29: Método ligante/reciclado/armado/combinações/mesma resistência + 5.1.3 com Tabelas 16–18) |
| D-017 | Cap. 3, subseção nova «Importância relativa dos moderadores» (depois de «Análises de subgrupo», p. 82) + Referências | Explica, em linguagem simples, o que é metarregressão (Viechtbauer, 2010, p. 1, 3-4) e as duas medidas de importância apresentadas lado a lado: ΔAIC (Akaike, 1974, p. 716; Burnham; Anderson, 2004, p. 271; ML pela regra de Viechtbauer, 2010, p. 34) e R² marginal adaptado (Nakagawa; Schielzeth, 2013, p. 133, 137; variância típica de Higgins e Thompson apud Cheung, 2014, p. 215); justifica não usar o pseudo-R² (Cheung, 2014, p. 216). Acrescentadas às Referências: AKAIKE 1974, BURNHAM; ANDERSON 2004, NAKAGAWA; SCHIELZETH 2013 (PDFs em 01_REFERÊNCIAS/02_METODOLOGIA) | F67, F68 | aplicado (tracked, 2026-11-29) |
| D-018 | Método «Famílias de resistência e moderadores» (parágrafo da região) + fim da 5.1.3 (Tabela 19) + Limitações | Região = continente do país do autor de correspondência (F69); continente não significativo no ci (p = 0,530; ajustado 0,514) nem no ci_t (p = 0,087). Falta: limitação «país do autor ≠ local de produção» no bloco de Limitações (D-012) | congelado §10; F69 | aplicado (limitação da região presente em 7.1 da v21, conferido 2026-12-07) |
| D-019 | Método (parágrafo do viés de publicação) + Resultados 5.1.4 | Egger em log(ci) só nos 191 pares/45 estudos com dispersão publicada: declive 2,29 [0,21–4,37], p = 0,031 (estudos menos precisos com ci maior); periódico 10,42 × cinzenta 11,53, p = 0,318 (ajustado 0,447); leave-one-out 10,30–10,58. Sai a citação a Sterne et al. (2011), sem PDF | congelado §6, §11; F71 | aplicado (tracked, 2026-11-29) |
| D-020 | Método, parágrafo do viés de relato da Etapa 2 | «[N] registros excluídos exclusivamente por ausência de dado» → 1.643 (1.303 sem resistência própria pareável + 340 sem CO2 absoluto), igual ao fluxograma PRISMA | F56; `00_REFERENCIAS/PRISMA/FUNIL_PRISMA.csv` | aplicado (tracked, 2026-11-29) |
| D-021 | Método, parágrafo do limiar de 20 MPa | «([N] misturas)» → «(87 misturas de 45 estudos incluídos)» = 67 (`DADOS_FCK_EXCLUIDOS_FCK_ABAIXO_20MPA_2026-09-08.csv`, só Elegíveis) + 19 (`lotes_sem_par/RETIRADAS_FCK_MENOR_20_2026-09-27.csv`) + 1 (SANDANAYAKE, F47). Último [N] da v20 | F47 | aplicado (tracked, 2026-11-29) |
| D-022 | Capítulo 6, Discussão (antes vazio) | Seis subseções aprovadas uma a uma pela Kiê em 29/11/2026: 6.1 ecoeficiência média (Damineli et al., 2010); 6.2 resistência como motor da ecoeficiência (Larsen et al., 2017; Terán-Cuadrado et al., 2024; Boni, Silva e Helene, 2024); 6.3 composição pesa mais que a resistência (Scrivener et al., 2018; Marinković et al., 2023); 6.4 papel da vida útil (Marinković, Carević e Dragaš, 2021; NBR 15575-1; FHWA, 2022b; Rai e Wille, 2025); 6.5 fronteira, transporte e créditos (Xi et al., 2016; Cao et al., 2020; Sohail et al., 2021); 6.6 confiabilidade da evidência (Egger et al., 1997). Todas as páginas conferidas nos PDFs; um comentário por subseção com a origem dos números. Pendências abertas no Supabase: #1992 SIDAC, #1993 PRISMA n71/n160, #1994 Higgins e Thompson, #1995 EN 1990, #1996 sensibilidades do ci_t | congelado §4, §8–§11; Resultados 5.1–5.2 | aplicado (tracked, 2026-11-29) |
| D-023 | Conclusão + Introdução (Estrutura do Trabalho) | Decisões da Kiê em 29/11/2026: (1) o veredito sobre a hipótese vai para a Conclusão, não para a Discussão — ajustar a frase «Capítulo 6 (Discussão) … e retoma a hipótese da pesquisa», que passa ao Capítulo 7; (2) o objetivo específico 2 (viabilidade ambiental e econômica frente ao crédito de carbono) fica no texto e entra na Conclusão como limitação (não executado) e trabalho futuro; (3) objetivo específico 1 passa a «Quantificar e comparar a ecoeficiência do UHPC frente ao concreto convencional e ao de alto desempenho (HPC) pelos índices ci, em kg CO₂eq/(m³·MPa), e ci_t, em kg CO₂eq/(m³·MPa·ano).» (aprovado 29/11) | decisão da Kiê | aplicado (tracked, 2026-11-29: objetivo 1, Estrutura do Trabalho caps. 6 e 7) |
| D-024 | Capítulo 7, Conclusão (antes vazio) | Texto aprovado pela Kiê em 29/11/2026: resposta ao objetivo geral; veredito da hipótese (confirmada no ci, com ressalvas no ci_t; na ACV dependente da vida útil); objetivos 1, 2 (não executado) e 3 (ODS); quatro contribuições; 7.1 Limitações; 7.2 Trabalhos futuros. Números do congelado §2, §8.1, §9 e Resultados 5.2. Estudos secundários «apenas em parte», sem número (6 de 9 não reconferido) | congelado; D-023 | aplicado (tracked, 2026-11-29) |
| D-025 | Resumo e Abstract | Reescritos com aprovação da Kiê (29/11/2026): parágrafo único, 298 palavras (NBR 6028), resultados no passado; saem «101 observações de 174 estudos», o mercado de carbono (objetivo 2 não executado), a vida útil de 350 anos e a EN 15978 do Abstract; Abstract = tradução fiel. Palavras-chave mantidas | congelado; D-024 | aplicado (tracked, 2026-11-29) |
| D-026 | Resultados 5.1.1, depois do parágrafo do ci_t | Parágrafo novo com as três sensibilidades do ci_t prometidas no Método (vida média dos estudos 0,179; só modelos 0,113; só normas 0,191; UHPC o menor em todas, p ≤ 0,017; ressalva de 17 estudos com modelo e 1–2 no grupo do UHPC), aprovado pela Kiê em 29/11/2026 | F72 | aplicado (tracked, 2026-11-29) |
| D-027 | Método (preenchimento do ci_t), Cap. 2 ACV (vida útil), Tabela 9, Resultados 5.1.1/5.1.3 (Tabelas 15 e 19), Discussão 6.4, Conclusão, Referências | F73 aprovado pela Kiê em 29/11/2026: EN 1990 retirada de todo o texto e das Referências (sem PDF da norma). 50 anos pela ABNT NBR 15575-1 (ABNT, 2025a, p. 59, 81); pontes e infraestruturas 75 anos, categoria Normal (FHWA, 2022b, p. 5); a NBR 6118 só define o conceito, sem anos (ABNT, 2023, p. 15). ci_t atualizado: principal 0,196 [0,182–0,210]; classes 0,207 / 0,172 / 0,091; sensibilidade só normas 0,200 [0,187–0,212]; continente p = 0,084; Tabela 19 com os valores F73. O ci não muda | congelado §13; F73 | aplicado (tracked, 2026-11-29) |
| D-028 | Método (PRISMA: 2 parágrafos iniciais, controle de qualidade, fluxograma, viés de relato), Fonte da Figura do PRISMA, Referências | #1993 aprovado pela Kiê em 29/11/2026: citação de Page et al. (2021) trocada do n71 (sem PDF) para o n160 (explanation and elaboration, PDF em 01_REFERÊNCIAS/02_METODOLOGIA). Corrigidos: duas citações diretas que não estavam no artigo (eram do PRISMA 2009) → p. 1; risco de viés Item 12 → Item 11 (p. 11); fluxograma de «quatro etapas» (2009) → descrição da Fig. 1 do PRISMA 2020 (p. 19); páginas acrescentadas (p. 1-2, 4-13, 19); «(2021)..» → «(2021).» | #1993 | aplicado (tracked, 2026-11-29) |
| D-029 | Método (dois parágrafos do A4), Limitações, Fonte da Tabela 14, Referências | #1992 aprovado pela Kiê em 29/11/2026: SIDAC citado como MME; CBCS (2022), versão 22.04.27; factores impressos no texto (0,10 betoneira; 0,07 truck e carreta 4 eixos; 0,06 carreta 5 eixos); só a ida, sem a volta (Guerreiro; Cachola; Pacca, 2022, p. 1); Limitações com a fonte e o raciocínio condicional (volta ≤ dobro do factor, coberto pelo ×2,5). Duas referências novas. Fontes em 01_REFERÊNCIAS/02_METODOLOGIA/SIDAC | F74 | aplicado (tracked, 2026-11-29) |
| D-030 | Método (parágrafo da heterogeneidade; parágrafo do R² marginal) | #1994 aprovado pela Kiê em 29/11/2026: PDF de Higgins e Thompson (2002) salvo em 01_REFERÊNCIAS/02_METODOLOGIA. Escala 25/50/75% retirada (não está no artigo; é de Higgins et al., 2003) e trocada pela sugestão provisória dos autores: < 30% leve, > 50% notável (p. 1553); definição do I² com p. 1539; variância típica citada direto (p. 1546, eq. 9 = composicao_F67.R) em vez de apud Cheung. Nova pendência #2005: Cochrane Handbook (Higgins et al., 2023) e Riley; Higgins; Deeks (2011) sem PDF na pasta | #1994 | aplicado (tracked, 2026-11-29) |
| D-031 | Referências | #2005 aprovado pela Kiê em 29/11/2026: retiradas duas referências não citadas no texto — STERNE et al. (2011), órfã desde a D-019, e BRASIL, Ministério da Saúde (diretrizes de revisão sistemática e meta-análise de acurácia diagnóstica). Comentário na referência seguinte (VAN ECK; WALTMAN) | #2005 | aplicado (tracked, 2026-11-29) |
| D-032 | Cap. 2 (três parágrafos do concreto) + Referências | #2005 aprovado pela Kiê em 29/11/2026: citações de Mehta; Monteiro (2014) e Neville (2011), edições em inglês sem PDF na pasta, trocadas por Mehta; Monteiro (2008), conferida no PDF: p. 3-8, 659 (uso do concreto), p. 6 (moldagem em variedade de formas), p. 10-14 (componentes), p. 655, 662 (desafios ecológicos; fator clínquer 0,86 → 0,62 com adições). Referências MEHTA; MONTEIRO 2014 e NEVILLE 2011 retiradas; Neville (2016) PT continua | #2005 | aplicado (tracked, 2026-11-29) |
| D-033 | Método (duas frases do intervalo de predição) + Referências | #2005 aprovado pela Kiê em 29/11/2026: Riley; Higgins; Deeks (2011, BMJ) sem PDF (pago; o BMJ não abriu nem pela CAPES) trocado por Higgins et al. (2023, seção 10.10.4.3, «Prediction intervals from a random-effects meta-analysis»), salva em 01_REFERÊNCIAS/_BAIXADOS_2026-11-29/PAGINAS_WEB. Referência RILEY 2011 retirada | #2005 | aplicado (tracked, 2026-11-29) |

## D-034 — Três erros de metadado nas Referências (#2005) — aplicado (tracked, 2026-11-29)
- **Decisão:** Kiê, 29/11/2026 («Pode»).
- **Kable; Pich; Maslin-Prothero (2012):** DOI 10.1016/j.nedt.2012.02.006 (outro artigo) → 10.1016/j.nedt.2012.02.022.
- **Yu; Spiesz; Brouwers (2014):** v. 54 → v. 56 (Cement and Concrete Research, p. 29-39; DOI 10.1016/j.cemconres.2013.11.002).
- **Felix; Possan (2018):** DOI …100009 (outro artigo da mesma revista) → 10.1590/s1983-41952018000100008.
- **Prova:** PDF de cada um em 01_REFERÊNCIAS/_BAIXADOS_2026-11-29 + Crossref.
- **Aplicação:** alterações controladas, autor Claude, um comentário por referência; script /home/claude/disc/aplicar_refs.py; versão de trabalho final68 (md5 bbd9731a292f4852dd8b751d9c8cefbb).

## D-035 — Peters-Stanley, IPCC e MCTI (#2005) — aplicado (tracked, 2026-11-29)
- **Decisão:** Kiê, 29/11/2026 («Aprovo», itens 2, 3 e 4).
- **Peters-Stanley; Yin (2013):** «créditos equivalem a uma tonelada de CO₂ não emitida» → «cada crédito corresponde a uma tonelada de CO₂ equivalente reduzida, evitada ou removida (…, 2013, p. 5)»; referência ganha URL (forest-trends doc_3898.pdf) e acesso. Prova: relatório completo, p. 5 e glossário p. xix.
- **IPCC (2023a):** páginas acrescentadas — p. 8 (A.2.1, A.2.2, A.3) e p. 4 (A.1), do Sumário para Formuladores de Políticas (p. 3-32 do livro).
- **MCTI:** frase «atualizou a metodologia de cálculo» substituída — a nota técnica NT_FE_jun25 (MCTI, 2025, p. 1) diz que a metodologia ficou inalterada e a base de dados do ONS foi ampliada (biomassa, conjuntos solares e eólicos); referência MCTI 2025 passa a ser a nota técnica; citação «(MCTI/SIRENE, 2026)» → «(MCTI, 2026)». Valor 0,0518 tCO₂/MWh refeito com a planilha (média ago/2025–jul/2026) e confere.
- **ACI SP-336 (2019b):** conferido no PDF (impresso em dez. 2019) — sem mudança.
- **Aplicação:** script /home/claude/disc/aplicar_lote5.py; versão de trabalho final69 (md5 f8e7ef409ecb12ae6e884ebc799368cd). PDFs/páginas em 01_REFERÊNCIAS/_BAIXADOS_2026-11-29.
- **Pendente:** RILEM 2024 (siglas MBB e QPA descritas errado; afirmações sem fonte) — proposta a apresentar.

## D-036 — Subseção da RILEM alinhada ao Green Commitment (#2005) — aplicado (tracked, 2026-11-29)
- **Decisão:** Kiê, 29/11/2026 («Aprovo»).
- **Achado:** o RILEM Green Commitment (RILEM, 2025) — única fonte da RILEM salva — não menciona Acordo de Paris, neutralidade 2050, ISO, IPCC nem economia circular; siglas MBB e QPA estavam descritas errado; «coordenado pela BAM» e «troca de experiências sobre ACV» sem fonte; a referência «RILEM Week 2024» apontava só para a página inicial.
- **Mudanças:** siglas CUC, MBB, QPA corrigidas; todas as citações «RILEM, 2024» → «RILEM, 2025»; primeiro e segundo parágrafos da RILEM reescritos pelo que a fonte diz; terceiro parágrafo reduzido à lacuna declarada (consenso sobre captura de CO₂ nas EPDs, TC CUC); quadro-síntese (prazo «Sem prazo próprio», siglas, método «Sem método próprio; apoio a EPDs (TC CUC)», fonte RILEM (2025)); primeira frase da seção da fib limitada à EN 15978 (FIB, 2024a); referência RILEM Week 2024 removida.
- **Prova:** página e PDF do Green Commitment e roadmap da fib em 01_REFERÊNCIAS/_BAIXADOS_2026-11-29.
- **Aplicação:** script /home/claude/disc/aplicar_rilem.py; final70 (md5 6bba2e59b92e26a128a37e0c750012d8).
- **Complemento (Kiê, 29/11, «Pode»):** removido também «atribuindo ao membro nacional ou à associação setorial a responsabilidade por definir trajetórias específicas» (sem fonte); script aplicar_rilem2.py; final71 (md5 c4ecfeac4f36e049d81f853ebb8c2fa6).

## D-037 — FHWA e EF 3.1 (#2005) — aplicado (tracked, 2026-11-30)
- **Decisão:** Kiê, 30/11/2026 («Aprovo sim»).
- **FHWA (2013a):** «fibras, cura interna e controle multiescalar» → «fibras e controle multiescalar de fissuras, em concretos com cinza volante e agregado reciclado (FHWA, 2013a, p. 1)»; referência aponta para o PDF 13079.pdf (a página .cfm está com erro).
- **FHWA (2022a):** a EDC News só diz que o transporte é o maior emissor de GEE dos EUA; os 29% vêm do boletim AID-PT (FHWA, 2023b, p. 3); «infraestrutura rodoviária» → «setor de transportes». Referência aponta para a cópia do Internet Archive (captura 18/06/2026).
- **FHWA (2023b):** referência corrigida para «AID-PT newsletter: fall 2023» (PDF); Climate Challenge lançado em 2022, não 2023, sem «metas próprias»; frase das lacunas trocada pelas necessidades citadas por participante (VDOT), p. 3.
- **EF 3.1:** referência EUROPEAN COMMISSION 2022 (página EPLCA que mudou) substituída por ANDREASI BASSI et al. (2023), relatório JRC, DOI 10.2760/798894; p. 8 sustenta EF 3.1 = fatores do AR6.
- **Ainda sem citação (não alterado):** parágrafo da medição da FHWA — ISO/EPA, programas indutores, Ordem Executiva 14057.
- **Aplicação:** /home/claude/disc/aplicar_fhwa.py; final72 (md5 143f464b6762eba992064a7c812275fd). Arquivos em 01_REFERÊNCIAS/_BAIXADOS_2026-11-29.

## D-038 — Booth (2012) substituído por Grant e Booth (2009) (#2005) — aplicado (tracked, 2026-11-30)
- **Decisão:** Kiê, 30/11/2026 («Sim»).
- **Motivo:** livro de Booth, Papaioannou e Sutton (2012) é pago e sem acesso pela CAPES; citado uma vez (cap. de método).
- **Mudança:** «…sendo amplamente recomendada para pesquisas baseadas em evidências (Booth, Papaioannou e Sutton, 2012, p. 32-33)» → «…pois relata seus métodos de forma transparente, permitindo que outros pesquisadores repliquem o processo (Grant; Booth, 2009, p. 102)»; referência de 2012 removida.
- **Prova:** Grant e Booth (2009), p. 102 (conferida no PDF), em 01_REFERÊNCIAS/_BAIXADOS_2026-11-29.
- **Aplicação:** /home/claude/disc/aplicar_booth.py; final73 (md5 d6338f209b80c55f4a8d08d8394cb4c8).

## D-039 — De Brito e Saikia (2013) substituído (#2005) — aplicado (tracked, 2026-11-30)
- **Decisão:** Kiê, 30/11/2026 («Aprovo»).
- **Motivo:** livro pago e sem acesso; os «50% das emissões globais» contradiziam os 37% (PNUMA, 2024) do resumo e dos capítulos 1 e 2.
- **Mudança:** frase de abertura da seção de agregado reciclado → dados europeus de Marinković et al. (2023, p. 1: 50% das matérias-primas, 46% dos resíduos, 36% dos GEE) + 37% global (PNUMA, 2024); referência De Brito e Saikia (2013) removida. Perdeu-se o dado «40% dos agregados naturais mundiais» (sem fonte disponível).
- **Aplicação:** /home/claude/disc/aplicar_brito.py; final74 (md5 81672f7744ac631fcd0da9d592e1b536).

## D-040 — 37% do PNUMA é CO₂ de energia e processos, não GEE (#2005) — aplicado (tracked, 2026-11-30)
- **Decisão:** Kiê, 30/11/2026 («Aprovo»).
- **Achado:** PNUMA (2024) não tinha PDF na pasta; baixado (wedocs.unep.org) para 01_REFERÊNCIAS/_BAIXADOS_2026-11-29. Na p. 17: 37% das emissões globais de CO₂ relacionadas à energia e a processos (operação + produção de materiais); ~21% das emissões globais de GEE. A dissertação dizia «37% das emissões globais de GEE» em 5 lugares.
- **Mudanças:** resumo, abstract, cap. 1 (acrescenta os 21% de GEE e p. 17), início do cap. 2 (p. 17), frase nova da seção de agregado reciclado (D-039); DOI 10.59117/20.500.11822/45095 na referência.
- **Por conferir:** «a produção de cimento Portland é a principal fonte de CO₂ do setor» (resumo/abstract) — sem fonte com essas palavras.
- **Aplicação:** /home/claude/disc/aplicar_pnuma.py; final75 (md5 c16fe44dc7d876f8f3dd088849e7639a).

## D-041 — Christiansen (2025) ajustado à prévia oficial (#2005) — aplicado (tracked, 2026-11-30)
- **Decisão:** Kiê, 30/11/2026 («Aprovo»).
- **Contexto:** guia pago (ACI, US$ 129), fora da CAPES; prévia oficial gratuita (capa, ficha, sumário) salva em 01_REFERÊNCIAS/_BAIXADOS_2026-11-29.
- **Mudanças:** p. 52 na apresentação do guia; frase das estratégias reescrita pelo sumário (seção 3.2, p. 40-42; cap. 5, p. 68-74; inclui otimização da dosagem e do projeto estrutural); lacunas sem fonte substituídas pela seção de variabilidade no relato do GWP (p. 47); referência: ISBN 979-8-218-85914-5, autora «CHRISTIANSEN, Mary.».
- **Ressalva:** citações apoiadas nos títulos do sumário, não no miolo do guia.
- **Aplicação:** /home/claude/disc/aplicar_christiansen.py; final76 (md5 dfac9d408cbd74b1eac70d6454de24e5).

## D-042 — Harmonização dos dados (secção do Método, Limitações, Referências) — aplicado (tracked, 2026-12-05)
- **Pedido:** Kiê, 05/12/2026 («Minha dissertação tem harmonização dos dados?» → «Sim» à proposta de edições).
- **Diagnóstico:** o procedimento já era uma harmonização (kg CO₂eq/m³ só com números impressos; ci e ci_t; bruto vs. com desconto; A1–A4; fck medido, idade e corpo de prova registados), mas chamava-se só «normalização». Não harmonizados: método de caracterização do GWP (ex.: KOCAK 4855 GWP20), base de dados de fundo, alocação dos coprodutos (ex.: PATRISIA, económica), médio→característico e cubo↔cilindro.
- **Mudanças (autor Claude, 4 comentários + 1 na referência):** (1) título «Normalização dos dados e medida de efeito» → «Harmonização e normalização dos dados e medida de efeito»; (2) frase de abertura «a etapa de normalização dos dados» → «as etapas de harmonização e normalização dos dados»; (3) parágrafo novo a abrir a secção, com a definição de Heath e Mann (2012) e o que foi/não foi harmonizado; (4) parágrafo novo nas Limitações («Por fim, a harmonização dos dados foi parcial…»); (5) referência HEATH; MANN (2012), J. Ind. Ecol., v. 16, n. S1, p. S8-S11, DOI 10.1111/j.1530-9290.2012.00478.x, antes de HIGGINS.
- **Por confirmar:** PDF de Heath e Mann (2012) por obter; definição lida na página do OSTI (osti.gov/biblio/1041356) e metadados no RePEc/IDEAS. **Fechado a 24/12/2026 pela D-106** (PDF conferido, p. S10).
- **Verificado sem mudança:** a tabela «fck = fcm,28 − Δ» (24 linhas, 10 artigos, banco de maio, `script_padronizacao_fck_nominal.py`), o parágrafo das «21/101 observações», o resumo com «101 observações de 174 estudos» e o bloco do cronograma (Gráfico 9) já estavam apagados em alterações controladas anteriores, à espera de aceitação. Nenhum dos 24 fck nominais está nos dados congelados (`metanalise/dados_metanalise.csv` usa os medidos: ASSUNÇÃO 47,4/52,7/48,4; HABIBI 33,9/33,4; TEPLY 71,9/47,2/70,5; MIR 52,3/56,5; DU 38,72; CHOI 86,3/90,1; SOLTANZADEH 58,1…; BHAGAT e COELHO fora dos 1.498 pares). As listas de tabelas e de figuras ainda mostram «Tabela 3 – Fator de conversão…» e «Gráfico 9»: somem ao atualizar os campos no Word (F9) depois de aceitar as revisões.
- **Aplicação:** feita a partir da sessão na nuvem com acesso à pasta da dissertação (sem cartão): `dissertacao/scripts/aplicar_D042_harmonizacao.py` sobre o v20 com md5 dfac9d408cbd74b1eac70d6454de24e5 (= final76 da D-041); resultado md5 bb546dd2343b4c765535bcb2e679d6d1, gravado por cima do original. Validação: só 3 parágrafos novos e 2 alterados no diff de texto; tabelas 26, imagens 34 e secções 18 iguais; abre no LibreOffice e no python-docx.

## D-043 — Gráficos da metanálise vindos da página — aplicado (tracked, 2026-12-05)
- **Decisão:** Kiê, 05/12/2026 («1. Aprovo o mapa. 2. Sim, todos gráficos entram. 3. Pode ir pra trabalhos futuros.»).
- **Regra:** as figuras vêm só de `metanalise/figuras_pagina/` (exportadas de kielima.com/metanalise por `kielima-site/scripts/exportar-figuras.mjs`); não se refazem gráficos fora da página. Legenda «Gráfico n» (como os Gráficos 1–7); fonte «Autoria própria (2026), a partir de kielima.com/metanalise».
- **Mapa aprovado:**
  - Gráfico 7 (Controle de qualidade): imagem trocada pelo funil por etapa (`funil_etapas`), legenda mantida.
  - Gráfico 8 (5.1.1, depois da Tabela 12): dispersão fck × CO₂/m³, 1.113 pares do estrato principal, cor por classe.
  - Gráfico 9 (5.1.3, depois da Tabela 15): forest do ci por classe (Convencional/HPC/UHPC), estrato principal.
  - Gráfico 10 (5.1.3): forest do ci_t por classe (resposta 2 da Kiê).
  - Gráfico 11 (junto da Tabela 19): mapa de países do autor de correspondência.
  - Gráfico 12 (Harmonização e normalização): unidades de CO₂ publicadas.
  - Rede de citações: em Trabalhos futuros (resposta 3).
  - Fora: superfície A4 (Tabela 14, F63), indicadores, funil em trapézio (Figura 11 segue o PRISMA 2020). «Todos gráficos entram» lido como resposta à pergunta do ci_t — por confirmar.
- **Bloqueio:** a primeira leva (PR #385) usa principal+sensibilidade, os 7 grupos antigos, ponto decimal, forest sem eixo e «terço» no funil (contra a D-008). Correções pedidas ao tópico da página; insere-se quando chegar a leva corrigida.
- **Aplicação (05/12/2026):** `dissertacao/scripts/aplicar_D043_graficos.py` sobre o v20 (md5 antes bb546dd2…, depois b7219aea…), figuras de `metanalise/figuras_pagina/` no commit b461668 (PR #388). Autor Claude, um comentário por gráfico, legendas com campo SEQ dentro da inserção. A numeração final segue a ordem do texto (difere da do mapa aprovado): Gráfico 7 funil por etapa (imagem trocada); **8** unidades de CO₂ (Harmonização e normalização, depois do parágrafo do numerador); **9** dispersão do estrato principal por classe (5.1.1, depois da Tabela 12); **10** e **11** forest ci e cit por classe (5.1.3, depois da Tabela 15, com nota dos símbolos); **12** mapa (depois da Tabela 19); **13** rede de citações (Trabalhos futuros). Cada um com uma frase de remissão no texto e «Fonte: Autoria própria (Lima, 2026), a partir do painel interativo da metanálise (kielima.com/metanalise).»
- **Imagens trocadas (05/12/2026, mesma tarde):** `rede_citacoes` (gralha «O artigos» retirada) e `dispersao_fck_co2_principal` (rótulo do eixo y já não sobrepõe a escala), do commit 0e272ca (PR #390), só os ficheiros em `word/media/` e a altura da rede; texto inalterado.
- **Por fazer:** atualizar campos (F9) depois de aceitar as revisões (Lista de Gráficos e numeração; o Gantt «Gráfico 9» apagado ainda conta até aceitar).

## D-044 — Versão integrada v21 no projeto (2026-12-05)
- **Pedido da Kiê (05/12/2026):** usar a versão com as revisões que ela aceitou como base e integrar tudo num único arquivo, guardado no projeto. A partir daqui, a versão oficial é `/mnt/project-files/dissertacao/DISSERTAÇÃO_KIÊ_v21.docx` e as edições passam a ser feitas lá (Kiê: «vamos fazer isso mesmo»).
- **Diagnóstico do arquivo enviado (`DISSERTAÇÃO_KIÊ_v20 1.docx`, md5 43aef3c4…):** o texto é o do v20 com as revisões anteriores a 05/12 aceites, mas o arquivo passou por um conversor (Google Docs): perdeu os estilos de legenda e de fonte, os 53 campos SEQ de numeração das tabelas e gráficos, a ficha catalográfica, a remissão em campo da Figura 10 e todos os comentários menos um. Usá-lo como base estragaria as listas de figuras e tabelas.
- **Como foi integrado:** partiu-se do v20 do Word (com D-042 e D-043 em alterações controladas, md5 b7219aea… + imagens trocadas) e aceitaram-se, por script, todas as revisões anteriores a 05/12/2026 (2.967), que é o estado do arquivo da Kiê; ficaram por aceitar só as de hoje (D-042 harmonização e D-043 gráficos: 59 inserções, 2 eliminações), com os seus 12 comentários + o comentário F67/F68 que a Kiê manteve. Scripts: `dissertacao/scripts/limpar_restos_green_deal.py` e `aceitar_revisoes_ate.py`. Conferido parágrafo a parágrafo contra o arquivo da Kiê: o texto bate, salvo as diferenças da conversão (maiúsculas da capa e títulos, hífen não separável) e o ponto abaixo.
- **Diferença a confirmar:** no arquivo da Kiê os dois parágrafos do Green Deal aparecem duas vezes (na secção da Comissão Europeia e repetidos no fim da secção de ACV, depois da Figura 13). A repetição tinha sido apagada a 23/11; no v21 fica só a da secção da Comissão Europeia.
- **Fechado (07/12/2026, regra da Kiê de 07/12 para o que já foi conversado):** fica só na secção da Comissão Europeia. Conferido na v21 de 07/12 (17:16 UTC): sem alterações controladas pendentes (D-042/D-043/D-045 aceitas, ver D-048); «Green Deal» só no título e nos dois parágrafos da secção da Comissão Europeia e na referência EUROPEAN COMMISSION (2019).

## D-045 — «Reciclado» com a definição ampla (F77-b) — aplicado (tracked, 2026-12-07)
- **Decisão da Kiê (07/12/2026):** «Adota a nova. Escória de alto forno e cinza entra como reciclado.» O moderador «reciclado» passa a ser qualquer resíduo no traço (agregado, fibra, cinza, escória, sílica ativa como adição ou precursor). Registo: `metanalise/DECISOES_METANALISE.md` F77-b; números na secção 14 de `metanalise/RESULTADOS_CONGELADOS_2026-11-28.md`.
- **Aplicado na v21** (`/mnt/project-files/dissertacao/DISSERTAÇÃO_KIÊ_v21.docx`, md5 antes 91e8f63a…, depois 9a653548…) por `dissertacao/scripts/aplicar_D045_reciclado.py`, autor Claude, 25 comentários (ids 583–607): Método (definição do moderador e sobreposição com «Portland com adições»); 5.1.3 (472,6 e 67,3 kg/m³; coeficientes do modelo conjunto; Tabela 16, 14 células; importância relativa e Tabela 17, 10 células; combinações e Tabela 18 — 10 linhas apagadas, 13 novas; mesma resistência −50,3 % / −12,0 % / reciclado −6,9 %; região ajustada p = 0,494; viés ajustado p = 0,446); Discussão (472,6; ΔAIC 50,8 × 34,4; parágrafo do reciclado reescrito, com os p = 0,879 / 0,143 da definição antiga como comparação com Marinković et al.; combinações 4,58 / 5,49 / 7,19; 50 % na mesma resistência); Conclusão (472,6; 50 % e 12 %); Resumo e Abstract (472,6; 50 %).
- **Conferido:** rejeitar todas as alterações de 07/12 devolve o texto anterior palavra por palavra; o Word abre (LibreOffice converte para PDF sem erro; Tabela 18 vista na página 100).
- **Não muda:** ci 10,54; classes 11,02 / 9,16 / 6,07; ci_t; A2/A4; Egger; Gráficos 7–13.
- ⚠️ **Para a tarefa agendada:** não reverter para os números da F67 (secção 9 dos congelados, reciclado só agregado/fibra). Os valores certos são os da secção 14.

## D-046 — D-013 aplicada: viés de relato nas Limitações e fonte do limiar de 20 MPa (#1331, #1332) — aplicado e aceito (2026-12-07)
- **Limitações (2.º parágrafo):** frase nova sobre o viés de relato da Etapa 2 — os 1.643 excluídos por ausência de dado podem diferir dos incluídos; é plausível que resultados favoráveis sejam quantificados com mais frequência (subestimaria a pegada média); a direção não foi testada; o Egger (F71) não o alcança. O Método (Triagem) já prometia essa discussão nas Limitações.
- **Método, limiar de 20 MPa:** «(ABNT, 2023, p. 22)» depois de «a classe C20» (mesma fonte já citada no cap. 4); frase nova «Em contrapartida, um concreto C16/20, estrutural pelo Eurocódigo 2, fica fora do corpus.» O número do item na NBR 6118:2023 (o enunciado cita 8.2.1 da edição de 2014) não foi conferido, por isso só a página.
- **Por fazer (S-07):** EN 1992-1-1 e ACI 318 continuam citados sem entrada nas Referências; pela regra de 25/11 falta o PDF na pasta 01_REFERÊNCIAS (comentário no parágrafo).
- Checklist completo da D-013 (`dissertacao/D-013_ENUNCIADOS_1331_1332.md`): pontos 1, 2, 4 e 5 já estavam no texto (D-020, D-021, D-006/D-012); faltavam o ponto 3 da #1331 e os pontos 1–2 da #1332.

## D-047 — S-03, S-05 e S-06 (TAREFAS_DISSERTACAO.md) — aplicado e aceito (2026-12-07)
- **S-03 (Método no passado):** «alimentarão» → «alimentaram» (Buscas); «serão conduzidas» → «foram conduzidas» e «estarão disponíveis» → «estão disponíveis» (Análise estatística); «serão apresentados» → «foram apresentados» (forest plots). Não restou outro verbo no futuro entre Metodologia e o fim do capítulo 3.
- **S-05 (frase sem fonte no Resumo e no Abstract):** «a produção de cimento Portland é a principal fonte de CO₂ do setor» → «a produção do cimento Portland, principal ligante do concreto, responde por cerca de 8% das emissões globais de CO₂» (o dado que o cap. 1 sustenta com Scrivener et al., 2018). Abstract em paralelo.
- **S-06 (ABCIC × ABCP):** a ABCIC é a Associação Brasileira da Construção Industrializada de Concreto (coautora do CT-101); o setor cimenteiro é a ABCP. Trocado no título da seção 2.5, na Estrutura do Trabalho, no 1.º parágrafo da seção e na linha da Tabela 5 (síntese comparativa: «ABCP e SNIC», a meta de −33% é do Roadmap 2019). ABCIC fica onde a fonte a nomeia (CT-101, Lista de Abreviações).
- **S-13:** ver D-049.
- **Conferidos sem nada a fazer:** S-04 (Sterne não aparece), S-08 (EN 1990 não aparece), S-09 (Riley, Neville 2011, 101 observações, 174 estudos não aparecem; «Gráfico 9 – Cronograma Gantt» só na lista antiga, some ao atualizar), S-10 (código CAPES 001 nos agradecimentos), S-11 (Publicações é mesmo o capítulo 8), S-14 (a Hipótese já não tem «muito»), S-15 (a v21 não cita a data da defesa).
- **Script:** `dissertacao/scripts/aplicar_D046_D047.py`, autor Claude, 13 comentários (ids 608–620). Diff de texto: só os 11 parágrafos previstos mudaram; tabelas 26, imagens 31, campos SEQ 49 iguais; validador da skill docx sem erro. md5 9a653548… → 2b5d832b….

## D-048 — Alterações controladas do Claude aceitas na v21 (2026-12-07)
- **Autorização da Kiê (07/12/2026):** «Pode aprovar tudo, se a gente conversou sobre isso é pq já são pra serem aceitas, só se tiver algo realmente que precisa da minha decisão ou algo que tem mudança mais significativa do escopo ou que vá interferir nos prazos ai vc pergunta, fora isso pode aprovar direto.»
- **Feito:** aceitas todas as revisões da v21 (D-042, D-043, D-045, D-046, D-047; 308 marcas; todas de autor Claude, não havia revisões de outros autores) com `aceitar_revisoes_ate.py z 2026-12-08 --manter <todos os ids>`. **Os 51 comentários ficaram** (trazem a fonte de cada mudança; a Kiê apaga quando quiser). Texto final idêntico ao texto visível antes de aceitar (diff vazio, 1.673 parágrafos).
- **Listas e sumário (#1944, S-01):** as legendas já estão em sequência (Figuras 1–15, Tabelas 1–21, Gráficos 1–13, todas com campo SEQ); as remissões no texto batem. O que estava errado eram só os campos das listas (sumário, Lista de Figuras, de Gráficos e de Tabelas), com o conteúdo antigo. Foi ligado `w:updateFields` no settings.xml: **ao abrir no Word aparece a pergunta «atualizar os campos?» — responder Sim** e as listas ficam certas. A Lista de Equações é texto fixo (páginas a conferir depois de atualizar).
- **Ficha catalográfica:** continua com «A definir : A definir», 2025, «50 v.il.», «Orientador: . Coorientador: Prof. Dr. Ana…» e «I. , .». Tem de ser refeita pelo gerador de fichas da PUC-Campinas (título, 2026, número de folhas, orientadora) — tarefa da Kiê. O PDF gerado pelo LibreOffice tem 132 páginas (o Word pode dar outro número).
- **Backups:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-07_1745.docx` (antes da D-046/D-047) e `…_1800_antes_de_aceitar.docx`. md5 final da v21: a1d0c62aae43701fab0e27a3006a2d5d.
- **Para a tarefa agendada de 10/12:** D-013 e S-03…S-15 já tratados (ver D-046/D-047); não repetir. Continuam para ela: referências em falta (S-07: USGS 2025, EN 1992-1-1, ACI 318, EN 206, EHE-08, NBR 8953, EN 15804), verificação de referências (#1122, começa em ANDREASI BASSI), páginas das citações (#0439). O tópico «Fechar a escrita da v21» trata da #1932 (tabela dos reciclados) e da #1239 (checklist PRISMA 2020).

## D-049 — S-13: «família de material» no sentido antigo (2026-12-07, aplicado e aceito pela autorização da D-048)
- Desde a F67/D-016, «família» é a família de resistência (Convencional, HPC, UHPC). Três restos do sentido antigo corrigidos: Estrutura do Trabalho (Capítulo 5) e Método (frentes metodológicas) «por família de material» → «por família de resistência»; Metanálise (aplicabilidade) «como a família do material» → «como a família de resistência e o tipo de ligante».
- Fica como está a sensibilidade do cit com «vida útil média por família de material»: descreve o agrupamento que o código da F33 usa (`metanalise-export.py`, `medias_vida_familia`, categoria antiga). Se a Kiê quiser, a tarefa agendada pode só confirmar isto contra o código.
- Script `dissertacao/scripts/aplicar_D049_familia.py`, 3 comentários (ids 621–623), aceito logo a seguir. Validador sem erro.

## D-050 — Tabela dos concretos com agregado natural e reciclado (#1932) — aplicado e aceito (2026-12-07)
- **Pedido da Ana (11/11):** «Montar uma tabela com esses concretos e os consumos típicos dos materiais em cada um deles», escrito no texto do item Concreto Reciclado (4.3); trazido de volta pela Kiê a 07/12 («nada fica para depois da defesa»).
- **No texto:** o marcador em maiúsculas saiu; entrou um parágrafo de leitura da tabela e a **Tabela 12 – Consumos de materiais por metro cúbico de concretos com agregado graúdo natural e reciclado** (7 linhas), com Fonte e Nota.
- **Fontes (PDFs lidos na pasta de referências do Drive):** Buttler (2003) — traço 1 : 1,4 : 2,4 em massa, a/c 0,41 (p. 100); consumo teórico de cimento 475 / 441 / 430 / 438 / 430 kg/m³ (Tabela 5.10, p. 111); a/c 0,41 / 0,45 / 0,48 / 0,45 / 0,48 (Tabela 5.40, p. 137); fc28 44,5 / 47,7 / 45,3 / 49,2 / 42,5 MPa (Tabela 5.44, p. 145). Marinković et al. (2023, p. 15, Tabela 4): cimento 350, areia 800, graúdo 1.100 kg natural ou 925 kg reciclado (volume equivalente), plastificante 3,5 kg. Areia e graúdo de Buttler **calculados por nós** (traço × cimento), dito na Nota.
- **Renumeração:** as Tabelas 12–21 passam a 13–22 (legendas por SEQ; a Lista de Tabelas atualiza ao abrir). As 11 remissões em texto simples foram corrigidas (Resultados e ACV paramétrica).
- **Para a Kiê conferir (comentário no parágrafo):** se quer também HPC e UHPC nesta tabela ou só os reciclados.
- Script `dissertacao/scripts/aplicar_D050_tabela_reciclados.py`, 12 comentários (ids 624–635), aceito logo a seguir (autorização da D-048). Validador sem erro; tabela vista no PDF (p. 94 no LibreOffice).

## D-051 — Referências cruzadas a seções com a numeração antiga + resto da S-06 (2026-12-07, aplicado e aceito)
- Numeração conferida nos títulos renderizados da v21 (o sumário ainda mostra a estrutura antiga até o Word atualizar os campos).
- 1.1: «caracterização completa do material… em detalhe no Capítulo 4» → «na seção 1.2» (o Capítulo 4 trata dos outros concretos).
- 2.7: «opção metodológica adotada no capítulo 4» → «no Capítulo 3».
- 3.1.3: «ferramentas descritas nas seções 4.1.4 e 4.1.5» → «3.1.4 e 3.1.5».
- 3.1.8 (vida útil): «modelo multinível descrito na seção 3.2.3» → «seção 3.1.8».
- 3.2.6: «fundamenta, na seção anterior, a adoção do… EF 3.1 (seção 3.2.6)» → «fundamenta a adoção do… EF 3.1 (seção 3.2.8)».
- 3.2.9: «abordagem atribucional… (seção 3.2.4)» → «(seção 3.2.2)».
- S-06 (resto): no 1.º parágrafo do Capítulo 2, «Associação Brasileira da Indústria de Cimento, ABCIC» → «Associação Brasileira de Cimento Portland, ABCP». A ABCIC fica onde se fala do boletim CT-101, que ela coassina.
- Conferidas e certas: seções 3.1.6, 5.1.1, 5.1.2, 5.2 e Capítulos 3 e 4 nas outras remissões.
- Script `dissertacao/scripts/aplicar_D051_referencias_secoes.py`, 8 comentários (ids 636–643).

## D-052 — Fluxograma do n8n redesenhado no Apêndice II (#1929) — aplicado e aceito (2026-12-07)
- **Decisão da Kiê (07/12, cartão):** «Redesenhar e pôr no Apêndice II». O fluxo original do n8n já não existe; a fonte é a captura de tela que tinha ficado na v21 sem uso (`word/media/image20.png`).
- **Figura 16 – Fluxo de triagem dos resumos configurado na plataforma n8n**, vertical e com letra maior (pedido da Ana), seis nós: gatilho agendado → leitura dos registros (Google Sheets) → condição (If; saídas true e false ligadas ao laço, como na captura) → laço sobre os registros (done = fim) → agente de IA (Gemini 2.0 Flash; Structured Output Parser; memória e ferramentas não usadas) → gravação do resultado (Google Sheets), com retorno ao laço. Parágrafo de introdução e Fonte («Autoria própria, redesenhada a partir da captura de tela do fluxo no n8n»).
- Última figura do documento, por isso nenhuma remissão muda. A Lista de Figuras atualiza ao abrir.
- Arquivo-fonte editável: `dissertacao/figuras/apendiceII_fluxo_n8n.svg` (PNG gerado com `node dissertacao/figuras/apendiceII_render.js`).
- Script `dissertacao/scripts/aplicar_D052_fluxo_n8n.py`, 1 comentário (id 644). Validador sem erro; figura vista no PDF (p. 132 no LibreOffice).
- D-051 e D-052 aceitas logo a seguir (autorização da D-048); backup `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-07_2000_antes_D051_D052.docx`.

## D-053 — Checklist PRISMA 2020 no Apêndice I (#1239) — aplicado e aceito (2026-12-07)
- **Tabela 23 – Checklist PRISMA 2020 desta dissertação**, no fim do Apêndice I (seção em paisagem), depois do PRISMA-P 2015; título do apêndice → «checklists PRISMA-P 2015 e PRISMA 2020». Parágrafo de introdução e Fonte.
- 42 linhas (27 itens com subitens). Texto dos itens copiado de Page et al. (2021, BMJ 372:n160), PDF da pasta de referências (a referência já citada na v21). Coluna «Onde está relatado» com a numeração renderizada da v21; coluna «Situação» com Sim / Parcial / Não.
- **Resultado:** 27 linhas Sim, 12 Parcial, 3 Não. Não: 15 (certeza da evidência, sem GRADE), 24a (registro da revisão) e 26 (conflito de interesses). Parcial: 1 (título sem «revisão sistemática»), 2, 8, 9 e 11 (quantos revisores e se independentes; o que foi automático está declarado), 16b, 17, 18, 19 (por estudo só no banco/painel), 22, 24b, 25.
- **Automação declarada (pedido da #1239):** itens 8, 9 e 11 — duplicatas no Parsifal; triagem n8n/Gemini 2.0 Flash só como histórico; Etapa 1 por agentes de IA em lotes com auditoria; extração com o Claude (JSON com página, script Python).
- **Achado:** 3.1.5 remete o prompt de extração ao Apêndice II, que traz o prompt da triagem n8n (anotado como S-17).
- Script `dissertacao/scripts/aplicar_D053_prisma2020.py`, 2 comentários (ids 645–646), aceito logo a seguir; backup `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-07_2030_antes_D053.docx`. Validador sem erro; tabela vista no PDF (pp. 132–135 no LibreOffice).

## D-054 — Revisão não registrada declarada (S-17a, item 24a do PRISMA 2020) — aplicado e aceito (2026-12-07)
- **Kiê (07/12):** «Não teve registro não.» Frase nova no fim do parágrafo do repositório público (3.1.1): «A revisão não foi registrada previamente em base de registro de revisões sistemáticas, como o PROSPERO ou o OSF Registries; o seu protocolo é o descrito nesta seção (Tabela 7), conferido com o checklist PRISMA-P 2015 no Apêndice I.»
- Tabela 23, linha 24a: «Não» → «Sim» (onde: 3.1.1). Balanço do checklist: 28 Sim, 12 Parcial, 2 Não.
- A pedido da Kiê, a lição (registrar o protocolo antes de começar a próxima RSL) foi para a memória portável: `kielima/memoria-portavel`, `aprendizados/revisao-sistematica.md` (PR #2 desse repositório).
- Script `dissertacao/scripts/aplicar_D054_registro.py`, 2 comentários (ids 647–648), aceito logo a seguir; backup `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-07_2100_antes_D054.docx`.

md5 da v21 ao fim da execução: 4b61d4be47d76f8c74859098f79306f2

## D-055 — Gralha «CO²» → «CO₂» (1.4 Hipótese) — aplicado e aceito (2026-12-09)
- Parágrafo logo a seguir ao da hipótese (1.4): «o segundo fator de maior emissão de CO² e como o UHPC…» → «…de CO₂ e como o UHPC…». Era a única ocorrência de «CO²» no documento.
- Achado ao conferir as pendências #1922/#1936 (09/12); aplicado direto pela regra da Kiê de 07/12 (correções sobre o que já foi conversado são aceitas sem revisão dela, com backup antes). Sem comentário no Word.
- Na mesma conferência: a v21 não tem nenhuma alteração controlada aberta e nenhum dos 31 comentários antigos da v20; os 79 comentários são do Claude (D-xxx de 29/11 a 07/12). #1922 e #1936 marcadas como feitas em `TAREFAS_DISSERTACAO.md`.
- Backup `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-09_0955_antes_D055.docx` (md5 4b61d4be47d76f8c74859098f79306f2).

md5 da v21 ao fim da execução: 146c6129383af2ec6c5444ea6bb58867

## Execução agendada «texto-dissertao» — 2026-12-07 (segunda-feira)

Último commit processado: e922b04dcd480b2a0f27004b7fd0d17751fbb8ab

- **Primeira execução da tarefa.** Registo sem linha «Último commit processado» → base = histórico até 05/12; matriz `dissertacao/CONFORMIDADE_TEXTO_REPOSITORIO.md` criada (auditoria completa, 25 elementos).
- **Keep awake:** a ferramenta `request_keep_awake` não existe nesta sessão; seguiu-se sem ela.
- **Word:** fechado (sem `~$*.docx`, sem `WINWORD`).
- **Bloqueio do .docx — nada gravado:** a tarefa manda editar `DISSERTAÇÃO_KIÊ_v20.docx`, mas a D-044 (Kiê, 05/12) fez da **v21 do projeto na nuvem** a versão oficial e mandou editar lá. A v21 não está nesta máquina (procurei em Documents, Downloads, Desktop, OneDrive). Gravar na v20 local criaria duas versões divergentes; por isso as edições ficaram só propostas na matriz. A v20 local continua com md5 b7219aea… (05/12 09:12).
- **7.1 Registo E-005…E-015:** já estava no `origin/main` (commit a9ed533, #383); E-002…E-004 já marcados como resolvidos (#1100, #1105, #1126). Nada a refazer.
- **7.3 Supabase:** #0311, #1333 e #1583 já estavam concluídas (05/12). **#1401 marcada como concluída** (a citação JRC 2022 foi trocada por Andreasi Bassi et al., 2023, na D-037; entrada presente nas Referências). **#1331 e #1332 continuam abertas:** falta a direção do viés de relato nas Limitações (#1331) e o item da NBR 6118 + referências do EN 1992-1-1 e do ACI 318 (#1332) — ver matriz, linhas 3, 24 e 25.
- **7.4:** «Gráfico 5» já resolvido — §837 diz «O Gráfico 7» (texto simples, campo antigo apagado em alteração controlada). «Próximos Passos» já não existe (cronograma/Gantt apagados em revisões anteriores) → item obsoleto. RSL Viva (#0629) já está em 7.2 Trabalhos futuros (§1629, alteração controlada) — tarefa ainda aberta no Supabase, não marcada por não ter sido aplicada nesta execução. Referências em falta: USGS 2025, EN 1992-1-1, ACI 318, EN 206, EHE-08, NBR 8953, EN 15804 (SIDAC e NBR 15575-1 já entraram). Verificação de referências (#1122/#1123/#1301): **não começada** — próxima execução começa da 1.ª referência (ANDREASI BASSI…), lote de ~40.
- **7.5:** a metanálise está congelada (F65) e os resultados já entraram (D-001…D-027); restam #1358, #1239, #0442, #0443 abertas no Supabase. #0187 e #0594 já concluídas.
- **Mudou no repositório desde 05/12:** só a F77-a (e922b04): «reciclado» alargado no painel (cinza e escória contam); refazer a secção 9 dos congelados com a definição nova está **por decidir pela Kiê**. Não toca no texto atual.

### Relatório da execução de 2026-12-07
1. **Conformidade:** 13 conformes, 5 divergentes, 4 ausentes no texto, 0 sem respaldo, 3 em aberto (primeira matriz; sem execução anterior para comparar).
2. **Aplicado no texto:** nada (bloqueio v21).
3. **Supabase:** #1401 concluída.
4. **Commits:** este (matriz + registo).
5. **Repositório:** F77-a (e922b04).
6. **Possíveis problemas no repositório:** (a) B1–B4 e B7 ainda «[IMPLEMENTAÇÃO — por confirmar]» no DECISOES, embora o texto aprovado (D-007) as descreva; (b) `CRITERIOS_E_NUANCES_RSL.md` (Etapa 2) diz que «todas as unidades são aceites» e que «a conversão entre corpos de prova é feita», contra A9 e #1454 e o código; (c) `funcoes_modelo.R:62` calcula I² multinível sem decisão registada; (d) cabeçalho do DECISOES com `ultima_atualizacao: 2026-11-22`.
7. **Bloqueado:** toda edição no .docx (v21 fora da máquina).
8. **Perguntas abertas:** onde está a v21 / em que arquivo editar; F77-a reciclado; B1–B4; I² multinível; desfecho primário (A6 × F33) já decidido pela F57 (ci primário) — pergunta da tarefa obsoleta; SNIC já resolvido (só SNIC 2020 e SNIC 2019 nas Referências); versões antigas em ARQUIVOS ANTERIORES (nada apagado).

## Fecho do tópico «Metanálise» (2026-12-07)
- Estados da tabela «Pendentes do congelamento» actualizados: D-001, D-012, D-013 e D-018 já estavam aplicados na v21 (conferido no texto); D-004 superado pelas D-015/D-016/D-045.
- F75/F76 (painel do A4 por volume da obra e filtros): frase proposta passada à tarefa agendada de edições (`TAREFAS_DISSERTACAO.md`, secção 0), sem mudança de números.
- F58 (BAYKARA/RABIE) e os 24 pares «aguarda #1832»: encerrados sem alteração por causa do congelamento F65 (ver `metanalise/DECISOES_METANALISE.md`). #1454 fechado pelo texto aceito da v21.

## D-056 — Matrizes esparsas, versões do software e versão congelada (matriz #13, #22, #23) — aplicado e aceito (2026-12-10)
- 3.1.8 (modelo multinível): depois de «(estrutura aleatória ~ 1 | estudo/formulação)», «, ajustado com álgebra de matrizes esparsas (argumento sparse = TRUE), que reduz o tempo de cálculo sem alterar as estimativas». Fonte: F64 (`DECISOES_METANALISE.md`), `funcoes_modelo.R:48-59`.
- Análise estatística: «no ambiente R, versão 4.3.3 (R CORE TEAM, 2024), com o pacote metafor, versão 4.4-0 (Viechtbauer, 2010)» (sessionInfo em `metanalise/resultados/modelo_principal.txt:21,39`); depois de «na pasta metanalise»: «; a versão usada nesta dissertação está preservada na versão marcada metanalise-congelada-2026-11-28 do mesmo repositório. A preparação dos dados e as conversões foram feitas em scripts Python, na mesma pasta». DOI Zenodo (#1970) ainda não existe.

## D-057 — Frase do painel do A4 (F75/F76, TAREFAS_DISSERTACAO.md secção 0) — aplicado e aceito (2026-12-10)
- Fim do parágrafo «A contribuição do transporte até a obra foi calculada…»: a frase proposta no fecho do tópico Metanálise (07/12), sem mudança de números.

## D-058 — Extração por par (matriz #6) e sigla GRADE (S-17e) — aplicado e aceito (2026-12-10)
- 3.1.5: parágrafo novo depois da lista das nove variáveis (B a J), descrevendo a extração por par usada na metanálise (aba `dados_fck`: resistência e idade, corpo de prova, CO₂ publicado com unidade e local, conversão para kg/m³, com e sem créditos, A1–A4, vida útil e origem, dispersão, ligante; leitura integral em lotes de agentes de IA, trecho de origem registrado, auditoria dos casos incomuns). Comentário pergunta à Kiê se prefere reescrever o parágrafo das nove variáveis em vez de manter os dois.
- Lista de abreviaturas: «GRADE – [verificar definição]» → «GRADE – Grading of Recommendations Assessment, Development and Evaluation».

## D-059 — Referências das normas do Método (S-07) e página do USGS (#0439) — aplicado e aceito (2026-12-10)
- Citações acrescentadas: EN 1992-1-1 (CEN, 2004) e ACI 318 (ACI, 2019c) no limiar de 20 MPa; EN 206 (CEN, 2021) e EHE-08 (ESPAÑA, 2008) na hierarquia da idade; NBR 8953 (ABNT, 2015) nas famílias; EN 15804:2012+A2:2019 (CEN, 2019) na ACV paramétrica; (USGS, 2025) → (USGS, 2025, p. 99).
- Sete entradas novas nas Referências (ABNT NBR 8953:2015; ACI 318-19; ESPAÑA RD 1247/2008, BOE n. 203, p. 35176-35178; CEN EN 1992-1-1:2004, EN 15804:2012+A2:2019, EN 206:2013+A2:2021; USGS Mineral commodity summaries 2025, DOI 10.3133/mcs2025).
- Conferência: USGS no PDF oficial (p. 99, «between 330 million and 390 million tons») e DOI no Crossref; EN 206 e EN 15804 nos catálogos da NSAI/BSI/DIN; EHE-08 no BOE (revogada pelo Código Estructural, mas é a norma das classes HA-xx); NBR 8953:2015 (confirmada em 2025) em catálogo de normas; EN 1992-1-1:2004 (C12/15 a C90/105) em material do JRC — a edição de 2023 existe, mas a tabela de classes dela não foi conferida; ACI 318-19 (f′c mínimo 2.500 psi, Tabela 19.2.1.1) em fonte secundária — a ACI CODE-318-25 existe, valor não conferido nela. Nenhuma das normas tem PDF na pasta 01_REFERÊNCIAS nem no Drive (busca de 10/12): fica para a Kiê pela regra de 25/11 (S-07).

## D-060 — Verificação de referências, lote 1 (#1122/#1301) — aplicado e aceito (2026-12-10)
- Lote 1 = as 40 primeiras entradas a partir de ANDREASI BASSI (inclui as 4 novas da D-059 que caem nesse trecho), conferidas no Crossref, no doi.org e no arXiv.
- Corrigidas: BALDIVIEZO et al. (2026) — v. 27, n. 5, p. 7667-7679; BONI, SILVA e HELENE (2024) — revista «Concreto & Construções», ano LI, n. 114, DOI acrescentado; CHEN et al. (2025) — preprint do arXiv publicado na *Patterns*, v. 6, n. 6, 101260 (cita-se a versão publicada; citação no texto inalterada); DE SCHEPPER et al. (2014) — título «…completely recyclable concrete» e p. 6010-6027; DERSIMONIAN e LAIRD (1986) e EGGER et al. (1997) — DOI acrescentado.
- Conformes no Crossref: BURNHAM e ANDERSON (2004), CAO et al. (2020), CHEUNG (2014), CHIPPAGIRI et al. (2023), CORDOBA e IRASSAR (2023), DAMINELI et al. (2010), DI SUMMA et al. (2023), EKVALL e WEIDEMA (2004), BACKES et al. (2023). DOIs da Publications Office da UE resolvem (ANDREASI BASSI 2023, CRIPPA 2025, ILCD 2010). Normas, leis e documentos sem DOI conferidos só no formato.
- Achado para o próximo lote: «XI, F. et al.» está fora da ordem alfabética (entre VIECHTBAUER e VISINTIN).
- **Próximo lote começa em:** EUROPEAN UNION. Directive (EU) 2024/1275 (41.ª entrada a partir de ANDREASI BASSI).
- Scripts (guardados nos arquivos do projeto, `dissertacao/scripts_tarefa_agendada/`, porque o PR desta tarefa só pode levar o registro e a matriz): `aplicar_D056_D059.py` (20 comentários, ids 649–668) e `aplicar_D060_referencias_lote1.py` (7 comentários, ids 669–675); validador da skill docx sem erro; tabelas 28, imagens 31, campos SEQ 52 iguais; texto aceito = texto visível antes de aceitar. Aceitas logo a seguir (regra da Kiê de 07/12), comentários mantidos (106 no total).
- Backups: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-10_0652_antes_D056.docx` e `…_0654_antes_D060.docx`.

md5 da v21 ao fim da execução: 292e622693aaa89f06aa8c70a0fcaadf

## Execução agendada «Edições contínuas da dissertação» — 2026-12-10 (quinta-feira, primeira na nuvem)

Último commit processado: 5453d34b3ba96284deb9c9a9b9883c214fa90b96

- md5 da v21 no início = 146c6129… (igual ao fim da D-055): ninguém gravou a v21 desde 09/12. Nenhum .docx novo em `uploads/`. Arquivo íntegro (52 campos SEQ, ficha catalográfica, 79 comentários, nenhuma revisão aberta).
- Commits desde e922b04: F77-b e D-045 (#394, #395), D-046 a D-055 (#396–#399, #405), fecho do tópico Metanálise e F78 (#401–#403: QA da BAYKARA, números inalterados), forest por ligante no painel (#400) e figuras para slides (#404). Nenhum muda número da dissertação.

### Relatório da execução de 2026-12-10
1. **Conformidade (auditoria completa, agora na v21):** 25 conformes, 0 divergentes, 0 ausentes, 0 sem respaldo, 2 em aberto no repositório (#12 B1–B4/B7 «por confirmar»; #14 I² multinível sem decisão). Mudou desde 07/12: 9 elementos passaram a conformes (#3, #6, #11, #13, #18, #22, #23, #24, #25) e entraram #26 (painel do A4) e #27 (F78).
2. **Aplicado:** D-056 (3.1.8, modelo e Análise estatística), D-057 (3.2, transporte até a obra), D-058 (3.1.5 e Lista de Abreviaturas), D-059 (3.1.1, hierarquia da idade, famílias, 4.x ACV paramétrica, Etapa 3 e Referências), D-060 (Referências, lote 1).
3. **Em `TAREFAS_DISSERTACAO.md` como «aplicado, aguarda OK da Kiê»:** F75/F76, S-07, #1122/#1301 (lote 1), S-17 (item e), #0439 (só USGS).
4. **Commits e PR:** ver o PR desta execução (só este registro e a matriz).
5. **Repositório desde a última execução:** ver acima.
6. **Possíveis problemas no repositório:** os mesmos de 07/12 — (a) B1–B4, B5–B7 ainda «[IMPLEMENTAÇÃO — por confirmar]» no DECISOES; (b) `CRITERIOS_E_NUANCES_RSL.md` (Etapa 2) ainda fala em «todas as unidades aceites» e em conversão cubo/cilindro; (c) I² multinível em `funcoes_modelo.R` sem decisão registrada.
7. **Bloqueado:** D-043 (leva corrigida de figuras); #1970 (DOI Zenodo); PDFs das normas na pasta 01_REFERÊNCIAS (S-07, da Kiê); ficha catalográfica (#1944, gerador da PUC, da Kiê); S-16 (Apêndice III vazio) e S-17 b–d dependem de decisão da Kiê.
8. **Perguntas abertas:** (1) B1–B4 e B7 podem ser marcadas como fechadas no DECISOES, já que o texto aprovado as descreve?; (2) idem para o I² multinível; (3) Apêndice III (bibliometria) — preencher ou tirar? (S-16); (4) item 26 do PRISMA (conflito de interesses) e número de revisores (S-17 b–c); (5) manter o parágrafo das nove variáveis junto do novo (D-058) ou reescrever?; (6) PDFs das 6 normas da D-059 na pasta ou aceitar sem PDF?

## D-061 — Numeração das tabelas e ficha catalográfica (#1944) — aplicado e aceito (2026-12-12)
- **Numeração:** os 23 campos `SEQ Tabela` estão em todas as legendas e em sequência; as chamadas no texto (Tabela 12 a 23) já seguiam a numeração verdadeira. O erro era só o número **em cache** das legendas 13 a 22, que mostrava um a menos (duas «Tabela 12»). Corrigido o cache (o mesmo que o Word faz com F9). Figuras (16) e gráficos (13): legendas, campos e chamadas conferidos, sem erro. As antigas «duas Tabela 1» e «Tabela 7 em falta» (achados de 22/11) já não existem.
- **Listas de figuras, gráficos e tabelas:** continuam com o conteúdo antigo em cache (ordem e números de antes). São campos `TOC \c`; o `updateFields` (D-048) faz o Word propor a atualização ao abrir, e a Kiê escolhe «Atualizar o índice inteiro» em cada lista. Não foram reconstruídas aqui porque os números de página só o Word calcula.
- **Ficha catalográfica** (caixa de texto, versões DrawingML e VML): «Lima, Kiê T.» → «Lima, Kiê Tiburcio de»; título «A definir : A definir» → o da folha de rosto («Descarbonização da infraestrutura urbana : avaliação da eco-eficiência do UHPC via meta-análise e ACV paramétrica / Kiê Tiburcio de Lima»); 2025 → 2026 (duas vezes); «50 v.il.» → «139 f. : il.» (**estimativa** pelo PDF do LibreOffice; conferir o total no Word); «Orientador: . Coorientador: Prof. Dr. Ana…» → «Orientadora: Ana Elisabete Paganelli Guimarães de Ávila Jacintho.»; «Sistemas de infraestrutura Urbana» → «…Infraestrutura Urbana»; entradas secundárias sem o «I. , .» vazio e sem «Prof. Dr.» (I. Jacintho… II. PUC-Campinas… III. Título). Cutter L732d mantido (L732 + «d» de Descarbonização). A caixa principal da ficha foi aumentada (moldura 3,61 → 4,40 M EMU) porque o texto já estava cortado antes («Inclui bibliografia» não aparecia).
- **Folha de rosto:** «Orientadora: Prof. Dr. Ana» → «Orientadora: Profa. Dra. Ana».
- Script `dissertacao/scripts/aplicar_D061_numeracao_ficha.py <pasta> 139` (2 comentários do Claude, ids 676–677; revisões aceites logo a seguir pela regra de 07/12, comentários mantidos). Diff de texto: só as linhas acima. PDF do LibreOffice: 139 páginas, ficha inteira visível na p. 5.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-12_1950_antes_D061.docx` (md5 292e6226…). md5 da v21 depois: 371d0f9793b7ca05d38a5963284504a0.
- **Por decidir (Kiê):** o título usa «Eco-eficiência» e «Meta-análise», e o corpo usa «ecoeficiência» e «metanálise» (grafia do VOLP). A ficha repete o título da folha de rosto; se o título mudar, mudar nos três lugares (capa, folha de rosto, ficha). O checklist PRISMA-P 2015 do Apêndice I é uma tabela sem legenda «Tabela n».

## D-062 — Verificação de referências, lote 2 (#1122/#1301) — aplicado e aceito (2026-12-13)
- Lote 2 = as 40 entradas de EUROPEAN UNION (Diretiva 2024/1275) a JUENGER (2025), conferidas no Crossref e no doi.org.
- Corrigidas: FAN et al. (2025) — v. 343, 121029; FORSTER et al. (2021) — título sem vírgula antes de «and»; FURBERG, ARVIDSSON e MOLANDER (2021) — n. 3, p. 718-730 (era 718–735; ano 2021 mantido, como na citação); GALLI e SURANENI (2025) — n. 9, 310; GRANT e BOOTH (2009) e HIGGINS e THOMPSON (2002) — DOI acrescentado; IPCC (2023b) — «Chapter 11: Industry», Cambridge University Press, p. 1161-1244.
- Ordem alfabética: XI, F. (2016) saiu de entre VIECHTBAUER e VISINTIN e passou para antes de XI, Zhiheng (achado do lote 1).
- Só comentário (sem mudança): GUTIÉRREZ et al. (2017) — o primeiro autor no Crossref é «Sagastume Gutiérrez»; pela NBR 6023 a entrada seria SAGASTUME GUTIÉRREZ, com citação e ordem mudando juntas. Fica para a Kiê decidir.
- Conformes no Crossref: FELIX e POSSAN (2018), FERREIRA e PATINO (2015), FINNVEDEN et al. (2009), GLANZ et al. (2023), HABERT et al. (2012 e 2020), HAMAD et al. (2021), IGE et al. (2021), IPCC (2023a), JAYASINGHE et al. (2021), JOACHIM e OETTEL (2024). DOI do FHWA (2022a) resolve. HEATH e MANN (2012): o Crossref não dá páginas (S-02 continua com a Kiê). Relatórios, manuais e páginas da FHWA, fib, GCCA, SIDAC, Cochrane e ACI sem DOI conferidos só no formato.
- **Próximo lote começa em:** KABLE, A.; PICH, J.; MASLIN-PROTHERO, S. (2012).
- Script: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D062_referencias_lote2.py` (9 comentários, ids 678–686). Validador da skill docx sem erro; tabelas 28, imagens 31, campos SEQ 52 iguais; diff de texto só nas 8 entradas acima; PDF do LibreOffice com 139 páginas. Revisões aceitas logo a seguir (regra da Kiê de 07/12), comentários mantidos (117 no total).
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-13_0652_antes_D062.docx` (md5 371d0f97…).

md5 da v21 ao fim da execução: 12e4734b088a27f7e5ed24f3f1247a54

## Execução agendada «Edições contínuas da dissertação» — 2026-12-13 (domingo)

Último commit processado: b33ad417ce797d8490b3ba16563c0f065e2f3f8b

- md5 da v21 no início = 371d0f97… (igual ao fim da D-061): ninguém gravou a v21 desde 12/12. Nenhum .docx novo em `uploads/`. Arquivo íntegro (52 campos SEQ, ficha catalográfica, 108 comentários, nenhuma revisão aberta).
- Commits desde 5453d34: só #406 (registro da execução de 10/12) e #407 (D-061). Nenhum mexe em código, dados ou decisões da metanálise.

### Relatório da execução de 2026-12-13
1. **Conformidade (auditoria parcial; a completa de 10/12 tem 3 dias):** sem commits novos de metanálise, nada a reauditar. Continua 25 conformes, 0 divergentes, 0 ausentes, 0 sem respaldo, 2 em aberto (#12 B1–B4/B7; #14 I² multinível).
2. **Aplicado:** D-062 (Referências, lote 2, e ordem de XI, F.).
3. **Em `TAREFAS_DISSERTACAO.md` como «aplicado, aguarda OK da Kiê»:** #1122 e #1301 (lote 2).
4. **Commits e PR:** ver o PR desta execução (só este registro e a matriz).
5. **Repositório desde a última execução:** ver acima.
6. **Possíveis problemas no repositório:** os mesmos de 10/12 (B1–B7 «por confirmar» no DECISOES; Etapa 2 de `CRITERIOS_E_NUANCES_RSL.md` com «todas as unidades aceites» e conversão cubo/cilindro; I² multinível sem decisão).
7. **Bloqueado:** D-043 (leva corrigida de figuras); #1970 (DOI Zenodo); PDFs das normas (S-07); S-16 e S-17 b–d (decisão da Kiê); S-02 (PDF de Heath e Mann).
8. **Perguntas abertas:** (1) B1–B4 e B7 podem ser marcadas como fechadas no DECISOES?; (2) idem para o I² multinível; (3) Apêndice III — preencher ou tirar? (S-16); (4) item 26 do PRISMA e número de revisores (S-17 b–c); (5) parágrafo das nove variáveis (D-058); (6) PDFs das 6 normas da D-059; (7) Gutiérrez → Sagastume Gutiérrez?; (8) grafia do título (Eco-eficiência/Meta-análise × ecoeficiência/metanálise, D-061).

## D-063 — Gutiérrez → Sagastume Gutiérrez (#1301) — aplicado e aceito (2026-12-13)
- Decisão da Kiê (13/12/2026, resposta à pergunta da rodada das 6h53): pela NBR 6023, o sobrenome composto do primeiro autor entra inteiro (Crossref: «Alexis Sagastume Gutiérrez», 10.1016/j.jclepro.2017.09.007).
- Citação no texto (seção da unidade funcional): «(Gutiérrez et al., 2017; …)» → «(Sagastume Gutiérrez et al., 2017; …)». É a única citação dessa obra.
- Referências: «GUTIÉRREZ, A. et al.» → «SAGASTUME GUTIÉRREZ, A. et al.», movida para antes de SAMEER. O comentário da D-062 seguiu com a entrada.
- Script `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D063_sagastume.py` (2 comentários, ids 687–688). Validador sem erro; tabelas, imagens e SEQ iguais; diff de texto só nesses dois parágrafos. Revisões aceitas logo a seguir (regra de 07/12); 119 comentários.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-13_1057_antes_D063.docx` (md5 12e4734b…).

md5 da v21 ao fim da execução: 527b4886299bf791fc6b6a2e3d8dec40

## D-064 — Correções da banca: lacuna na Discussão e na Conclusão (#1110), Estrutura do Trabalho (#1941), banco de dados (#1928 b), citações × referências (#1123) — aplicado e aceito (2026-12-13)
- Pedido da Kiê (13/12/2026, via coordenador): conferir as correções da banca (#0678 e filhas) e aplicar direto na v21 o que faltava; também #1941 e #1928. Limites: o título não muda; a 5.2, as Tabelas 21/22 e o pilar dos 79 % ficam até a S-39; a teoria de ACV fica (S-38).
- Estado conferido no Supabase/TAREFAS: das 41 correções da banca, 36 já estavam fechadas (ago.–nov.). Abertas: #1092 e #1120 (traduções, a Kiê faz), #1110, #1122, #1123.
- **#1110:** parágrafo novo logo depois do título da DISCUSSÃO, que retoma a lacuna da seção 1.3 (falta de métrica única que integre resistência, durabilidade e emissões) e diz como o ci e o cit a respondem (1.498 pares de 398 estudos); parágrafo novo depois do 1.º parágrafo da CONCLUSÃO dizendo que a lacuna foi respondida para resistência e emissões e fica em parte aberta para a durabilidade (vida útil quase sempre premissa).
- **#1941 (S-38):** Estrutura do Trabalho reescrita para os capítulos finais: Cap. 3 com os fundamentos de ACV usados na harmonização (UF, fronteira, alocação); Cap. 5 com sensibilidade, moderadores (ligante, reciclado, região), cit e viés de publicação (comentário: a 5.2 fica até a S-39); Cap. 6 interpreta os resultados à luz da lacuna; Cap. 8 cita o artigo de metanálise em preparação; Publicações sem expectativa da qualificação. O corpo já não tinha «Próximos passos» nem Gantt; o sumário e as listas só mudam no Word («Atualizar índice inteiro», #1944).
- **#1928:** (a) a justificativa da metanálise já estava na 3.1.8; (c) data das buscas mantida em 15/04/2025 (Kiê, 22/11); (b) acrescentado ao parágrafo da Tabela 8 que os resultados do banco estão no Capítulo 5.
- **#1086 (resto):** «dos dois eixos» → «dos três eixos».
- **#1123:** conferência completa citações × referências: «(Kable, Pich e Maslin-Prothero, 2012» → «(Kable; Pich; Maslin-Prothero, 2012»; «RILEM (Toulouse, 2024)» → «RILEM, em Toulouse, em 2024»; entrada MME/CBCS com as siglas; WILLE et al. (2012, Materials and Structures) retirada por não ser citada. Remissões internas (seções 3.1.4–3.1.8, 5.1.1–5.1.2, capítulos) e letras de ano (ABNT, ACI, FHWA, FIB, IPCC) conferidas: coerentes.
- Script `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D064_banca.py` (comentários 688–701). Revisões aceitas (regra de 07/12), comentários mantidos.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-13_1730_antes_D064.docx` (md5 527b4886…).

## D-065 — Verificação de referências, lote 3 (#1122/#1301) — aplicado e aceito (2026-12-13)
- Entradas de KABLE ao fim conferidas no Crossref. Corrigidas: KITCHENHAM (relatório técnico EBSE-2007-01, Keele/Durham); LOPES («DOI:» antes do endereço); MARVILA, VIECHTBAUER, WANG D. e YU (DOI); NAKAGAWA, PANESAR e XI (número do fascículo); TERÁN-CUADRADO (título do Crossref, v. 133, p. 1979-1985; ano 2024 mantido, o fascículo saiu em 2026 — por confirmar pela Kiê); MORA passou para antes de MOUTIK. Só comentário: MARINKOVIĆ 2023 (paginação da versão antecipada, usada nas citações) e PNUMA/GlobalABC 2024 (título no Crossref começa por «2023»).
- Conformes sem mudança: KABLE, KALOTA, KANG, KHOZIN, KONSTANTOPOULOS, KRAVANJA, LARSEN, MARINKOVIĆ 2021, MOUTIK, PAGE, RAI, RIPPLE, SAGASTUME GUTIÉRREZ, SAMEER, SCRIVENER, SOHAIL, TAYEH, THE IMBIE TEAM, USGS, VAN ECK, VISINTIN, WANG R.
- Script `aplicar_D065_referencias_lote3.py` (comentários 702–714). Revisões aceitas.

## D-066 — Ordem alfabética do início das Referências (#1122/#1301) — aplicado e aceito (2026-12-13)
- Início da lista (ABBAS a ALSALMAN) conferido no Crossref: conforme. ANDREASI BASSI (DOI da EU Publications) não está no Crossref; o lote 1 já o tinha conferido em doi.org.
- ASSINK e ABCP (estavam entre ABDAL e AÏTCIN) → depois de ANDREASI BASSI; ABNT NBR ISO 14040 e 14044 (2009a/b) → fim das entradas da ABNT, depois da NBR 8953; ACI 318-19 → depois do ACI 130R-19.
- Script `aplicar_D066_ordem_referencias.py` (comentários 715–717). Revisões aceitas.
- Validação final (D-064 a D-066): tabelas 28, imagens 31, campos SEQ 52, 0 revisões abertas, 148 comentários com âncoras completas; diff de texto só nos trechos acima; python-docx abre; PDF do LibreOffice com 140 páginas (eram 139).
- Backup antes da D-066: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-13_1945_antes_D066.docx` (md5 5ae095db…).
- **Fica com a Kiê:** #1092/#1120 (traduções): Gráfico 3 (Groenlândia, IMBIE) tem rótulos em inglês; Figura 10 (nuvem de palavras do VOSviewer) tem os termos em inglês — sugestão: manter e dizer na Fonte que estão no idioma dos artigos. Sumário e listas: «Atualizar índice inteiro» no Word. A Figura 11 (fluxograma PRISMA) ainda é a da cascata antiga (#1336).

md5 da v21 ao fim da execução: 7d4fd685e473d67d5864e42e88f8e135

## D-067 — Ano do TERÁN-CUADRADO: 2026 (#1301) — aplicado e aceito (2026-12-13)
- Decisão da Kiê (13/12/2026, por voz): «Coloca o ano do fascículo.» O artigo saiu online em 2024 e o fascículo (Materials Today: Proceedings, v. 133, p. 1979-1985) é de 2026.
- 4 ocorrências mudaram de 2024 para 2026: a entrada nas Referências e as 3 citações (seção 3.1.x da unidade funcional «Terán-Cuadrado et al. (2026), em análise de colunas»; seção da UF na Metodologia «(Panesar et al., 2017; Terán-Cuadrado et al., 2026)»; Discussão «Terán-Cuadrado et al. (2026) mostraram»). O «2024» do DOI (matpr.2024.04.079) fica.
- Script `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D067_teran_2026.py` (comentários 718–721). Revisões aceitas; tabelas 28, imagens 31, SEQ 52, 0 revisões abertas, 152 comentários com âncoras completas; diff de texto só nesses 4 parágrafos.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-13_1950_antes_D067.docx` (md5 7d4fd685…).

md5 da v21 ao fim da execução: b362714129680aa11ae4732716220308

## D-068 — Apêndice III (Bibliometria) preenchido (S-16) — aplicado e aceito (2026-12-16)
- Decisão da Kiê (11/12/2026): «o Apêndice III fica e vai ser preenchido». O marcador «Descrever a bibliometria das referências explicar as diferenças dela para a RSL. INSERIR O GRÁFICO DA BIBLIOMETRIA AQUI.» foi lido como: indicadores bibliométricos dos 466 artigos incluídos e a diferença entre bibliometria e RSL (comentário no Word pede à Kiê que avise se a ideia era a bibliometria das referências da própria dissertação).
- Texto novo (6 parágrafos): bibliometria × RSL (e a análise exploratória de termos no VOSviewer, Figura 10, anterior à triagem); artigos por ano (2012–2025; 287 = 61,6% de 2022 em diante; 2025 só até 15/04); tipos de documento (361 artigos de periódico, 24 de congresso, 6 revisões, 23 teses/dissertações da BDTD, 52 sem tipo na base); 131 periódicos e anais, cinco com 188 artigos (40%); 59 países, cinco com 202 (43%), Brasil 36 dos quais 23 da BDTD; 560 citações entre incluídos, 188 citados, 122 isolados; mais citados no conjunto Celik et al. (2015) 32, Teh et al. (2017) 21, Marinković et al. (2017) 17; Crossref (444 com DOI, mediana 19): Maddalena, Roberts e Hamilton (2018) 515, Celik 429, Teh 350.
- **Tabela 24** (artigos por ano e acumulado), legenda com campo SEQ (copiada da Tabela 23). Não entrou gráfico novo: as figuras só podem vir da página (`metanalise/figuras_pagina/`) e as duas bibliométricas que ela exporta já são os Gráficos 12 e 13 (comentário no Word).
- Referências novas, conferidas no Crossref: CELIK et al. (2015), MADDALENA, ROBERTS e HAMILTON (2018), MARINKOVIĆ et al. (2017), TEH et al. (2017) — artigos do corpus (linhas 3055, 3372, 3363, 3360 de `articles_final.xlsx`).
- 7.2 Trabalhos futuros: «…e os grupos de pesquisa da área» + «; uma primeira descrição bibliométrica do conjunto está no Apêndice III».
- Fonte dos números: `articles_final.xlsx` (status Elegível), `lotes_paises/crossref.json` e `ligacoes_extra.csv`, regra de `metanalise-export-mapa.py` (commit e63b123).
- Scripts: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D068_apendice3.py` (comentários 722–729) e `aceitar_D068.py` (aceita só as revisões do Claude com a data da D-068). Validador da skill docx sem erro (antes e depois de aceitar); texto aceito = texto com revisões aceitas no pandoc; tabelas 28 → 29, SEQ 52 → 53, imagens iguais, 0 revisões abertas, 160 comentários com âncoras completas; python-docx abre; PDF do LibreOffice com 142 páginas (eram 140), Apêndice III nas p. 141–142.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-16_0745_antes_D068.docx` (md5 b3627141…).

md5 da v21 ao fim da execução: 41b467bfefa9efa40064cec38bff7494

## Execução agendada «Edições contínuas da dissertação» — 2026-12-16 (quarta-feira)

Último commit processado: e63b123afbfffb7704817cd0a3864f34d484fb89

- md5 da v21 no início = b3627141… (igual ao fim da D-067): ninguém gravou a v21 desde 13/12. Nenhum .docx novo em `uploads/`. Arquivo íntegro (52 campos SEQ, ficha catalográfica, 152 comentários, nenhuma revisão aberta).
- Commits desde b33ad41: só #408–#411 (registros das D-062 a D-067). Nenhum mexe em código, dados ou decisões da metanálise.
- Fato novo na lista de tarefas (13/12): a ACV própria saiu da dissertação (S-38) e a origem dos resultados da 5.2 está sob investigação (S-39). O plano ajustado da S-38 espera o sim da Kiê no tópico «Tirar a ACV da dissertação»; por isso esta execução não mexeu nas partes de ACV.

### Relatório da execução de 2026-12-16
1. **Conformidade (auditoria parcial; a completa de 10/12 tem 6 dias):** 26 conformes, 0 divergentes, 0 ausentes, 0 sem respaldo, 2 em aberto (#12 B1–B4/B7; #14 I² multinível). Novo: #28 (bibliometria, D-068).
2. **Aplicado:** D-068 (Apêndice III inteiro, Tabela 24, 4 referências, remissão na 7.2).
3. **Em `TAREFAS_DISSERTACAO.md` como «aplicado, aguarda OK da Kiê»:** S-16.
4. **Commits e PR:** ver o PR desta execução (só este registro e a matriz).
5. **Repositório desde a última execução:** só registros da dissertação.
6. **Possíveis problemas no repositório:** os mesmos de 10/12 (B1–B7 «por confirmar» no DECISOES; Etapa 2 de `CRITERIOS_E_NUANCES_RSL.md` com «todas as unidades aceites» e conversão cubo/cilindro; I² multinível sem decisão).
7. **Bloqueado:** S-38 (plano ajustado à espera do sim da Kiê) e S-39 (investigação ainda «a fazer», ninguém começou; a 5.2 fica no Word até ela); D-043 (leva corrigida de figuras); #1970 (DOI Zenodo, só no fim); PDFs das normas (S-07); S-17 b–d e S-12 (decisão da Kiê); S-02 (PDF de Heath e Mann). Nota: as listas de tabelas, figuras e gráficos continuam com o conteúdo antigo em cache (ex.: «Gráfico 9 – Cronograma Gantt»); só o Word as refaz («Atualizar o índice inteiro»).
8. **Perguntas abertas:** (1) o plano ajustado da S-38 pode ser aplicado já, deixando a 5.2 e o pilar de −79% para depois da S-39?; (2) B1–B4 e B7 podem ser marcadas como fechadas no DECISOES?; (3) idem para o I² multinível; (4) item 26 do PRISMA e número de revisores (S-17 b–c); (5) parágrafo das nove variáveis (D-058); (6) PDFs das 6 normas da D-059; (7) grafia do título (Eco-eficiência/Meta-análise × ecoeficiência/metanálise, D-061); (8) o Apêndice III deve tratar do corpus da RSL (como ficou) ou das referências da própria dissertação?

## D-069 — A ACV própria sai do texto como etapa executada (S-38) — aplicado e aceito (2026-12-16)
- Decisão da Kiê (13/12/2026): «a ACV não vai mais entrar na dissertação. Vai ser só a metanálise»; ajuste por voz no mesmo dia: o título não muda e todo o conteúdo teórico de ACV fica; só sai a ACV «como uma coisa que vai ser executada». Aplicação autorizada em 16/12/2026 («Pode sim», pelo Claude Duet), deixando a 5.2 e o −79% na Discussão e na Conclusão para depois da S-39.
- **Saiu:** Resumo e Abstract (a ACV paramétrica do pilar e o resultado de −79%); Hipótese («para elementos estruturais de mesma capacidade portante» e «na ACV paramétrica, pelo ci_t»); o parágrafo das «duas frentes» e a **Figura 7** (fluxograma das duas frentes); a seção «ACV aplicada a este trabalho» (objetivo e abordagem atribucional); o pilar de 7.250 kN como unidade funcional (com 50/100 anos e o cenário de 350 anos); a seção **Parametrização** inteira (Eq. 1–3, onze traços, **Tabela 11** dos fatores de emissão, premissas e sensibilidade); a seção do fator de emissão do **SIN**; as frases dos traços da ACV na 4.1 (C20/C50 de Sumitomo, Pimentel e Jacintho). Referências retiradas por ficarem sem citação: Ekvall e Weidema (2004), European Commission (2010, ILCD), Finnveden et al. (2009) e as duas do MCTI; sigla MCTI.
- **Reescrito (fica como teoria/descrição dos estudos):** abertura da Metodologia (uma frente: RSL com metanálise; a 3.2 apresenta os fundamentos de ACV usados para ler e harmonizar os estudos); introdução da 3.2; fim da Unidade Funcional (Larsen et al. sem a premissa própria de vida útil); Fronteira (fronteiras diferentes entre os estudos, harmonização pela EN 15804, ci_t com Marinković, Carević e Dragaš); Alocação (hierarquia da ISO 14044, Damineli et al., posição divergente; na metanálise as emissões das adições entram como publicadas); EN 15804 e EF 3.1 sem «adotou-se»; AICV descrita para os estudos da metanálise (ressalva dos métodos de caracterização anteriores ao EF 3.1).
- **Ficou como estava (até a S-39):** 5.2 «Avaliação de Ciclo de Vida Paramétrica» (só saíram as remissões «descrita na seção de Parametrização» e «(Tabela 11)»; comentário no Word), a menção ao pilar na 5.2 e as comparações com a ACV paramétrica na Discussão e na Conclusão (−79% incluído).
- **Renumeração:** Figuras 8–16 → 7–15 e Tabelas 12–24 → 11–23, nas legendas (cache dos campos SEQ) e nas chamadas do texto (25 chamadas). As listas e o sumário só o Word refaz («Atualizar o índice inteiro»; `updateFields` já ligado).
- Removidos 3 comentários antigos do Claude (D-051) que remetiam às seções 3.2.2/3.2.8 que mudaram ou saíram.
- Scripts: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D069_sem_acv.py` (+ `aplicar_D069_base.py`; 23 comentários novos) e `aceitar_D069.py` (aceita só as revisões do Claude com a data da D-069, linhas de tabela apagadas incluídas). Validador da skill docx sem erro (antes e depois de aceitar); 335 revisões aceitas, 0 abertas; tabelas 29 → 28; SEQ Figura 1–15 e Tabela 1–23 contínuos; 180 comentários, todos ancorados; python-docx abre; PDF do LibreOffice com 136 páginas (eram 142).
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-16_2330_antes_D069.docx` (md5 41b467bf…).

md5 da v21 ao fim da execução: c80f0f6c9fafbfe7fbf2b31a741b3c17

## Execução agendada «Edições contínuas da dissertação» — 2026-12-19 (sábado)

Último commit processado: 58b5ebac2708815bfa43f436cc6e6771618dd321

- md5 da v21 no início = c80f0f6c… (igual ao fim da D-069): ninguém gravou a v21 desde 16/12. Nenhum .docx novo em `uploads/`. Arquivo íntegro (SEQ Figura 15, Gráfico 13, Tabela 23; ficha catalográfica; 180 comentários; nenhuma revisão aberta).
- Commits desde e63b123: só #412 (D-068) e #413 (D-069), registros da dissertação. Nenhum mexe em código, dados ou decisões da metanálise.
- Primeira execução a partir de 19/12 sem `LEITURA_CRITICA_BANCA.md`: feita a leitura crítica da v21 inteira no papel de banca (item 0.1 do prompt; #2002). Auditoria completa (a última era de 10/12).

## D-070 — Leitura crítica no papel de banca (#2002) — aplicado e aceito (2026-12-19)
- **Correções no texto (alteração controlada do Claude, aceita pela regra de 07/12; um comentário por mudança):** Introdução sem a ACV própria («Os fundamentos de ACV usados para ler e harmonizar os estudos… são apresentados no Capítulo 3»); Síntese do Cap. 2 sem o futuro «será avaliado» e com ABCP no lugar de ABCIC (como na D-051); 3.1 e 3.1.1 com a numeração das duas listas corrigida (estavam 1, 4, 5, 6 e 1, 7, 8, 9, 10; mudança de `numId`, com comentário); 3.1 «evidência existente», «a auditoria e a replicabilidade»; 3.1.5 «Nesse período» e a frase da acurácia remetida à auditoria dos casos incomuns (não à 3.1.6); 3.1.6 «O estrato de sensibilidade» no lugar de «O terço de menor pontuação»; fontes «Elaborado pela autora» (2) e «Autoria própria»; concordâncias («requer», «dependem»), aspa solta, «as os recortes», redundância «por metro cúbico produzido»; Trabalhos futuros sem dois «Por fim»; abreviatura EDC = Every Day Counts.
- **Número corrigido:** Discussão (Confiabilidade) e 7.1 Limitações «vida útil foi premissa desta pesquisa em 81% dos pares» → «73% dos pares (808 de 1.113)». Fonte: `metanalise/dados_metanalise.csv` (b3e82cc), estrato principal sem desconto, `vida_fonte` norma_aplicacao 251 + norma_padrao 557. Os 81% (903 pares) são os pares com 50 anos, que incluem 128 declarados ou citados (119 + 9); o «903 (81%)» da 6.x fica.
- **Só comentários (decisão da Kiê ou falta de fonte):** S-39 (5.2, −79%, 1.º parágrafo da Conclusão e a frase da 3.1.8 sobre a ACV paramétrica); Figura 10 ainda com o PRISMA da cascata antiga (#1336); parágrafo da Hipótese sobre o transporte (sem fonte, contrariado pelo A4 de 5.1.2, sobra da ACV própria); Acordo de Paris «45% até 2030» (é do IPCC); citações por domínio de site; «Outra pesquisa recente mostrou… 30–45%» sem citação; «835 kg» (535 + 330 = 865, conferir Khozin et al., 2020); HRT na lista de abreviaturas.
- **Resumo para a Kiê:** `/mnt/project-files/dissertacao/LEITURA_CRITICA_BANCA.md` (o que mudou e por quê; o que depende dela, em ordem; perguntas prováveis da banca com respostas que o texto sustenta).
- Script: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D070_leitura_critica.py` (`NOACCEPT=1` para validar antes de aceitar; `docx_tracked_lib.py` copiado para a mesma pasta). Validador da skill docx sem erro com `--author Claude` (antes de aceitar) e depois; 40 revisões aceitas, 0 abertas; 28 tabelas; SEQ Figura 15, Gráfico 13, Tabela 23; 209 comentários (180 + 29), todos ancorados; diff do pandoc só nos parágrafos previstos; python-docx abre; PDF do LibreOffice com 136 páginas.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-19_0955_antes_D070.docx` (md5 c80f0f6c…).

### Relatório da execução de 2026-12-19
1. **Conformidade (auditoria completa):** 29 conformes, 0 divergentes, 0 ausentes, 1 sem respaldo (#31, 5.2 e −79%, S-39), 2 em aberto (#12 B1–B4/B7; #14 I² multinível). Novos: #30 (vida útil por premissa, corrigida na D-070), #31, #32 (Figura 10 PRISMA). Todos os números do texto conferidos com `RESULTADOS_CONGELADOS_2026-11-28.md`, secção 14 incluída: só o «81%» divergia.
2. **Aplicado:** D-070.
3. **Em `TAREFAS_DISSERTACAO.md`:** #2002 com a leitura crítica do Claude «aplicada, aguarda OK da Kiê».
4. **Commits e PR:** ver o PR desta execução (só este registro e a matriz).
5. **Repositório desde a última execução:** só registros da dissertação.
6. **Possíveis problemas no repositório:** os mesmos de 10/12 e 16/12 (B1–B7 «por confirmar» no DECISOES; Etapa 2 de `CRITERIOS_E_NUANCES_RSL.md`; I² multinível sem decisão). Novo: `metanalise/figuras_pagina/` não tem o fluxograma PRISMA das 4 etapas (só o funil de 5 níveis), por isso a Figura 10 não tem de onde ser trocada sem a #1336.
7. **Bloqueado:** S-39 (ninguém começou; a 5.2 fica até ela); #1336 (Figura 10); D-043 (leva corrigida de figuras); #1970 (Zenodo); S-07 (PDFs das normas); S-17 b–d e S-12 (decisão da Kiê); S-02; #1092/#1120 (traduções, a Kiê faz). As listas e o sumário continuam com o cache antigo; só o Word os refaz.
8. **Perguntas abertas (uma por vez, nesta ordem):** (1) a 5.2 e o −79% saem do texto (ou vão para apêndice como exemplo)?; (2) retirar o parágrafo da Hipótese sobre o transporte?; (3) Acordo de Paris e citações por site; (4) B1–B4/B7 e I² multinível podem ser fechadas no DECISOES?; (5) S-17 b–c; (6) parágrafo das nove variáveis (D-058); (7) PDFs das 6 normas (D-059); (8) grafia do título (D-061).

md5 da v21 ao fim da execução: 26f0cc590c2684741c65ac82bf938d43

## D-071 — Sai a seção 5.2 (ACV paramétrica) e o −79% do pilar (S-39) — aplicado e aceito (2026-12-19)
- Decisão da Kiê (19/12/2026, 13h45 UTC, pelo Claude Duet, transmitida pelo coordenador): «Pode tirar» — resposta à pergunta da D-070 (a 5.2 e o −79% saem?). O título fica, como ela já tinha decidido.
- **Saiu:** a seção 5.2 «Avaliação de Ciclo de Vida Paramétrica» inteira (texto, Tabelas 20 e 21 e fontes); na 3.1.8, a frase «Os resultados da metanálise servem ainda de referência para a ACV paramétrica…»; na Discussão, a comparação dos ci da ACV paramétrica (C20 11,07 → C65 7,67; UHPC 4,43–8,61), o «1,7 a 4,5 vezes o CC C20», as formulações proprietárias e o fator do cimento (0,906 × 0,872); na Conclusão, «e uma ACV paramétrica de traços…», o parágrafo da confirmação pela vida útil da ACV paramétrica e o pilar de 101,8 × 481,7 kg (−79%). Referências sem citação retiradas: ALSALMAN et al. (2025) e SUMITOMO, PIMENTEL e JACINTHO (2021).
- **Reescrito:** Discussão, «O segundo é que a vantagem não é automática»: apoio em Larsen et al. (2017, p. 1), já citado. Discussão, papel da vida útil: a comparação da ACV paramétrica foi trocada pela sensibilidade do ci_t da própria metanálise (0,113 só com vidas por modelo × 0,196 no principal, F72/F73, secções 12–13 dos congelados, já na 5.1.1), seguida do alerta de Marinković, Carević e Dragaš (2021). Conclusão: «Para isso, realizou uma revisão sistemática com metanálise…»; fica a frase «A compensação pela resistência foi demonstrada…».
- **Renumeração:** Tabelas 22 e 23 (apêndices) → 20 e 21, no cache dos campos SEQ e nas duas chamadas fixas. As listas e o sumário só o Word refaz.
- Comentários antigos do Claude removidos por perderem o objeto ou ficarem desatualizados: 625 e 626 (D-050, dentro da 5.2), 752 (D-069, 5.2), 691 (D-064, «a 5.2 continua até a S-39»), 731 (D-069, «fica até a S-39») e 780 (D-070, frase da 3.1.8). 10 comentários novos.
- A origem dos números da 5.2 não foi investigada: com a seção fora, a S-39 deixou de ser necessária.
- Script: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D071_sem_5_2.py` + `aceitar_D069.py <pasta> 2026-12-19T14:00:00Z`. Validador da skill docx sem erro (com `--author Claude` antes de aceitar; a única diferença não controlada é o número em cache das legendas das Tabelas 20 e 21) e depois; 229 revisões aceitas, 0 abertas; tabelas 28 → 26; SEQ Figura 15, Gráfico 13, Tabela 1–21 contínuos; 213 comentários, todos ancorados; nenhuma ocorrência de «paramétrica» fora do título; python-docx abre; PDF do LibreOffice com 133 páginas (eram 136).
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-19_1346_antes_D071.docx` (md5 26f0cc59…).

md5 da v21 ao fim da execução: 3066f53708df33ad95f073bb5f1fe858

## D-072 — NBR 15116:2021 permite uso estrutural do agregado reciclado — aplicado e aceito (2026-12-19)
- Decisão da Kiê (19/12/2026, pelo Claude Duet: «Pode»), a partir da leitura do Duet da ABNT NBR 15116:2021, 2.ª ed. (24/06/2021), seção 5.2, p. 9, no PDF da pasta Normas do Dropbox: com função estrutural, só a subclasse ARCO, com substituição limitada a 20% da massa de agregados totais e a concretos das classes de agressividade I e II da NBR 6118:2014; sem função estrutural, ARCO, ARCI e ARM até 100%. Ponto do caderno PUC de ago/2025 (PR #418).
- **Corrigido (três frases que descreviam a edição de 2004):** Estrutura do Trabalho, Capítulo 4 («perdas de resistência… que levam a ABNT NBR 15116:2021 a limitar seu uso estrutural»); seção do concreto reciclado, fim do parágrafo do marco regulatório («Em usos com função estrutural, a NBR 15116 admite apenas o agregado reciclado de concreto (ARCO), em substituição limitada a 20%… (ABNT, 2021, p. 9)»); parágrafo do balanço ambiental («limita o uso estrutural a 20% de agregado reciclado de concreto, e só nas classes de agressividade I e II (ABNT, 2021, p. 9)»).
- **Só comentários (falta a norma à vista):** os Tipos A, B e C da mesma seção parecem ser da edição de 2004 (a de 2021 usa ARCO, ARCI e ARM); o subtítulo da referência da NBR 15116 («utilização em pavimentação e preparo de concreto sem função estrutural») também é o de 2004 e falta «2. ed.» (NBR 6023). O PDF tem 6,1 MB e o conector do Dropbox lê até 5 MB; a Kiê pediu ao Duet uma tarefa para ter o PDF em texto.
- Script: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D072_nbr15116.py` (`NOACCEPT=1` para validar). Validador sem erro com `--author Claude` e depois; 6 revisões aceitas, 0 abertas; 26 tabelas; SEQ Tabela 1–21; 218 comentários, todos ancorados; python-docx abre.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_backup_2026-12-19_2226_antes_D072.docx` (md5 3066f537…).

md5 da v21 ao fim da execução: 9da933cfaa9901a827ae5b034645d43c

## D-073 — Sigla ARCO (NBR 15116:2021) na lista de siglas e no texto (19/12/2026)

- **Pedido:** Kiê, pelo coordenador (19/12/2026): conferir se a lista de siglas tem ARCO; se não, incluir; a primeira ocorrência no texto deve vir por extenso, «agregado reciclado de concreto (ARCO)»; ARCI e ARM só se o texto os usar.
- **Encontrado:** a lista tinha «ARC – Agregado Reciclado de Concreto», e o texto usava as duas siglas (ARCO uma vez, na frase da D-072; ARC duas vezes, no parágrafo seguinte e em Publicações). A primeira ocorrência (marco regulatório) já estava por extenso: «agregado reciclado de concreto (ARCO)». ARCI e ARM não aparecem no texto (só num comentário da D-072), por isso não entraram na lista.
- **Alterado (alterações controladas, aceitas):** lista de siglas «ARC –» → «ARCO –» (mesma posição alfabética, entre AICV e ASTM); «o agregado reciclado de concreto (ARC)» → «o ARCO» (sigla já definida no parágrafo anterior); Publicações «(ARC)» → «(ARCO)». Um comentário por mudança.
- Script: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D073_sigla_arco.py` (`NOACCEPT=1` para validar). Validador sem erro com `--author Claude` e depois; 6 revisões aceitas, 0 abertas; 221 comentários.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-19_2240_antes_D073.docx` (md5 9da933cf…).

md5 da v21 ao fim da execução: 6e612cabede2d3101c66d1fc32778079

## D-074 — NBR 15116:2021: subclasses ARCO/ARCI/ARM e referência (19/12/2026)

- **Pedido:** Kiê, pelo coordenador (19/12/2026): usar o texto da norma («/Normas/ABNT NBR 15116, 2021.md» no Dropbox, transcrito pelo Duet e conferido contra o PDF) para fechar os dois comentários da D-072.
- **Conferido no arquivo:** capa com «Segunda edição, 24.06.2021», 16 páginas, título «Agregados reciclados para uso em argamassas e concretos de cimento Portland — Requisitos e métodos de ensaios». Subclasses: ARCI (3.6), ARCO (3.7) e ARM (3.8), p. 2; usos na seção 5.2, p. 8–9.
- **Alterado (alterações controladas, aceitas):** os Tipos A, B e C (da edição de 2004) foram trocados pelas três subclasses definidas por extenso, com sigla, na primeira ocorrência (ABNT, 2021, p. 2). A frase seguinte passa a usar «o ARCO», e o uso não estrutural passa a citar as três subclasses (até 100% da massa de agregados naturais, p. 9). Na referência, o subtítulo de 2004 foi trocado pelo título de 2021 e foi acrescentado «2. ed.» (NBR 6023). Na lista de siglas entraram ARCI e ARM, em ordem alfabética, porque o texto passou a usá-las. Os dois comentários da D-072 ficaram marcados como resolvidos.
- **Observação:** a frase cita «ABNT NBR 6118:2014» porque é a edição datada pela NBR 15116; a lista de referências tem a NBR 6118 de 2023. Não foi alterado.
- Script: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D074_nbr15116_texto.py` (`NOACCEPT=1` para validar). Validador sem erro com `--author Claude` e depois; 12 revisões aceitas, 0 abertas; python-docx abre.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-19_2255_antes_D074.docx` (md5 6e612cab…).

md5 da v21 ao fim da execução: 590b6eba45cca33375b4529ca1cd5cb6

## D-075 — Nova base: versão da Kiê com comentários (21/12/2026)

- **Pedido:** Kiê, 21/12/2026: «Eu dei uma lida por cima, fiz algumas anotações em comentários, atualize o arquivo desse projeto.» Depois vem um sprint para resolver os comentários que dependem de decisão, pedidos pelo Duet.
- **Conferido antes de substituir:** o arquivo foi gravado no Word (não passou pelo Google Docs): 49 campos SEQ, 31 imagens, 6 caixas de texto e 0 revisões pendentes. A Kiê atualizou as listas (as listas de tabelas, gráficos e figuras e o sumário agora seguem a numeração real). Há 5 comentários novos dela (título desconfigurado em dois lugares, «Every Day Counts», «HRT – [verificar definição]» e PRISMA-P 2015). Ela apagou 8 comentários antigos do Claude (D-047, D-052, D-061, D-069 e D-070), e uma tabela de layout que só envolvia o parágrafo «O índice ci captura…» saiu, com o texto mantido.
- **Edições diretas dela que parecem acidentais (não alteradas, a confirmar no sprint):** referências cruzadas novas no meio de frases («classificado pela Tabela 1ABNT NBR 17246-1», «três faixas Tabela 3pela ABNT», «…auditar a decisão.Tabela 7»); dois links repetidos para github.com/kielima/emisses-cimento-edgar no início do 1.º parágrafo de «Concreto Convencional»; o link da notícia do MCTI sobre a NDC colado no início da referência BURNHAM e ANDERSON.
- Backup da versão anterior do projeto: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_0920_antes_da_versao_da_Kie.docx` (md5 590b6eba…).

md5 da v21 ao fim da execução: 9be25970259cd1685010051c8c5e39e9

## D-076 — Figura 10: fluxograma PRISMA 2020 das 4 etapas (sprint de 21/12/2026)

- **Pedido:** Kiê, 21/12/2026: sprint para resolver um a um os itens da seção 2 da `LEITURA_CRITICA_BANCA.md`, começando pelo item 2 (Figura 10 PRISMA, #1336).
- **Alterado (alteração controlada, aceita):** a imagem da Figura 10, que ainda era o fluxograma da cascata antiga (C1–C8), foi trocada por um fluxograma no modelo de Page et al. (2021, Figura 1), em português, com os números da seção 3.1.7 e de `00_REFERENCIAS/PRISMA/FLUXOGRAMA_PRISMA_2020_DOC.md`. Os números são 5.093 registros, 2.630 duplicatas, 2.463 triados, 272 excluídos na Etapa 1, 2.191 buscados, 6 não recuperados, 2.185 avaliados, 1.661 excluídos (1.303 e 340 na Etapa 2, 18 na Etapa 3), 524 aprovados, 58 revisões sem ACV própria e 466 incluídos (362 no estrato principal e 104 no de sensibilidade). Em seguida vêm 398 estudos e 1.498 pares na metanálise. A legenda, a fonte («Autoria própria, com base em Page et al. (2021)») e a chamada «Figura 10» no texto não mudaram. O comentário da D-070 sobre a figura ficou marcado como resolvido.
- Figura: `dissertacao/figuras/prisma_2020_4etapas.png` (2700 × 3120 px), gerada de `prisma_2020_4etapas.html` (Playwright, escala 3). As mesmas cópias estão na pasta do projeto `/mnt/project-files/dissertacao/figuras/`.
- Script: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D076_prisma.py` (`NOACCEPT=1` para validar). O validador não deu erro com `--author Claude` nem depois; 2 revisões aceitas, 0 abertas; python-docx abre; PDF do LibreOffice com 135 p. (figura na p. 67).
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_0940_antes_D076.docx` (md5 9be25970…).

md5 da v21 ao fim da execução: 2868d5f8c7f96090699671b333c0371e

## D-077 — Sai o parágrafo do transporte depois da Hipótese (sprint de 21/12/2026)

- **Pedido:** Kiê, 21/12/2026, pelo Duet: «Pode tirar» (item 3 da seção 2 da `LEITURA_CRITICA_BANCA.md`).
- **Alterado (alteração controlada, aceita):** saiu o parágrafo «Ao longo da sua vida útil, o transporte do concreto até a obra é o segundo fator de maior emissão de CO₂…». Ele não tinha fonte, vinha da ACV própria (S-38/D-069) e a Tabela 14 o contradiz: o A4 soma cerca de 2,5% ao ci a 100 km. O comentário da D-070 que estava nele foi movido para o fim do parágrafo da Hipótese e marcado como resolvido. Há um comentário novo explicando a retirada.
- Script: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D077_transporte.py` (`NOACCEPT=1` para validar). O validador não deu erro com `--author Claude` nem depois; 0 revisões abertas.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_0930_antes_D077.docx` (md5 2868d5f8…).

md5 da v21 ao fim da execução: 7b0a8de20d288967c878027675c8eb58

## D-078 — Acordo de Paris e corte do IPCC (sprint de 21/12/2026)

- **Pedido:** Kiê, 21/12/2026, pelo Duet: «Pode corrigir.» (item 4 da seção 2 da `LEITURA_CRITICA_BANCA.md`, opção «corrigir com IPCC e Decreto»).
- **Alterado (alterações controladas, aceitas):** na seção 1.1.1, «…Acordo de Paris (2015), que estabelece redução de 45% das emissões até 2030 e neutralidade de carbono até 2050» passou a: «…que fixa o objetivo de manter o aumento da temperatura média global bem abaixo de 2 °C em relação aos níveis pré-industriais e de buscar limitá-lo a 1,5 °C (Brasil, 2017). Para o limite de 1,5 °C, as emissões globais de GEE precisam cair 43% até 2030 em relação a 2019, e as de CO₂ precisam chegar a zero líquido no início da década de 2050 (IPCC, 2023c, p. 20-21).» Conferido no PDF do Resumo para Formuladores de Políticas do Relatório Síntese do AR6 (B.6.1, p. 20; Tabela SPM.1, p. 21: GEE 43 [34–60]% em 2030).
- **Referências novas:** BRASIL. Decreto nº 9.073, de 5 de junho de 2017 (DOU seção 1, p. 3, 6 jun. 2017, conferido na base da Câmara); IPCC. Summary for Policymakers. In: Climate Change 2023: Synthesis Report, 2023c, p. 1-34, DOI 10.59327/IPCC/AR6-9789291691647.001.
- Script: `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D078_paris.py` (`NOACCEPT=1` para validar). Validador sem erro com `--author Claude` e depois; 0 revisões abertas.
- Backup: `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_0945_antes_D078.docx` (md5 7b0a8de2…).

md5 da v21 ao fim da execução: 834178083a12010bda99b9cee9ba9c1a

## D-079 — Citações por domínio de site trocadas por fontes formais (21/12/2026)

- **Origem:** sprint dos comentários, item 5 da `LEITURA_CRITICA_BANCA.md` (comentário D-070 n.º 19). Kiê pelo Duet, 21/12: «Pode trocar».
- **1.1 (emergência climática), três parágrafos:**
  - (constrain-eu.org; unfccc.int) → IPCC (2023c, p. 20), SPM B.6, conferido no PDF. A frase repetia o 43% e o zero líquido da D-078; ficou só a exigência de reduções «rápidas, profundas e, na maioria dos casos, imediatas».
  - (unep.org) → PNUMA (2024), Emissions Gap Report 2024. O número foi corrigido de 2,6–2,8 °C para 2,6–3,1 °C neste século sem aumento de ambição nas novas NDCs.
  - (climateemergencydeclaration.org) → Aidt (2025). O texto passou de «mais de 2.366 governos locais» para «2.366 jurisdições e governos locais de 40 países».
  - (reuters.com) → ONU (2020), discurso de Guterres na Climate Ambition Summit, 12/12/2020.
  - Os 11.258 signatários de 153 países passam a ser citados como Ripple et al. (2020). O texto dizia «mais de 14.000 de 158 até 2022»; passou a «cerca de 14.000 de 158 em 2021 (Ripple et al., 2021)».
  - (news.oregonstate.edu) → Ripple et al. (2022), com «16 dos 35 sinais vitais».
- **Global Status Report 2024:** as 3 citações «PNUMA, 2024» passam a «PNUMA; GlobalABC, 2024», os dois autores institucionais da referência, para não se confundirem com o Emissions Gap Report.
- **Referências novas** (dados do Crossref ou da própria página):
  - AIDT 2025
  - ONU 2020
  - PNUMA 2024 (EGR, DOI 10.59117/20.500.11822/46404)
  - RIPPLE et al. 2020 (BioScience 70(1), DOI 10.1093/biosci/biz088)
  - RIPPLE et al. 2022 (BioScience 72(12), DOI 10.1093/biosci/biac083)
- O comentário D-070 n.º 19 foi marcado como resolvido.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D079_citacoes_site.py` (`NOACCEPT=1` para validar). O validador passou sem erro com `--author Claude` e depois de aceitar; ficaram 0 revisões abertas (40 aceites).
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1010_antes_D079.docx` (md5 83417808…).

md5 da v21 ao fim da execução: 85ff142204547a03d3c087134aa4149f

## D-080 — Sigla HRT retirada e 835 → 865 kg CO₂/t (21/12/2026)

- **Origem:** sprint dos comentários, item 6 da `LEITURA_CRITICA_BANCA.md`.
- **Lista de siglas:** saiu «HRT – [verificar definição]», a pedido da Kiê (comentário na v21: «Pode retirar.»). HRT só aparece dentro dos códigos dos relatórios da FHWA. O comentário D-070 n.º 5 e o dela (n.º 6) passaram para a sigla anterior e foram marcados como resolvidos.
- **1.2 (cimento):** «cerca de 835 kg de CO₂» passou a «cerca de 865 kg», a soma das parcelas da própria frase (535 + 330). O PDF de Khozin, Khokhryakov e Nizamov (2020) não está disponível para conferir. O comentário D-070 n.º 27 foi resolvido.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D080_hrt_865.py`. O validador passou sem erro com `--author Claude` e depois de aceitar; ficaram 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1025_antes_D080.docx` (md5 85ff1422…).

md5 da v21 ao fim da execução: 4daa32a7bd656d51610696d3a97ccdad

## D-081 — Uma única revisora humana, com agentes de IA (PRISMA 2020, itens 8, 9 e 11) (21/12/2026)

- **Origem:** Kiê pelo Duet, 21/12: «Foi só eu com IA.» (pergunta sobre quem conferiu a triagem). O pedido do coordenador foi declarar isso no Método e atualizar o checklist.
- **3.1.4 (triagem):** frase nova. A seleção teve uma única revisora humana, apoiada por agentes de IA (Claude). Os lotes foram auditados por amostragem, e os casos duvidosos foram decididos pela autora com o artigo completo. Não houve segundo revisor.
- **3.1.5 (extração):** uma única revisora humana, sem extração em dupla e sem contato sistemático com os autores.
- **3.1.6 (qualidade):** a pontuação QA–QG foi dada por agentes de IA, sob supervisão da autora, sem avaliação em dupla.
- **7.1 (limitações):** frase nova sobre a ausência de dupla checagem, com a rastreabilidade do local de origem de cada valor.
- **Apêndice I (checklist PRISMA 2020):**
  - O item 8 passou a «Sim».
  - O item 11 passou a «Sim».
  - O item 9 continua «Parcial», só porque o Apêndice II traz o prompt da triagem e não o da extração.
- **Item 26 (conflito de interesses):** continua à espera da resposta da Kiê.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D081_revisora_unica.py`. O validador passou sem erro com `--author Claude` e depois de aceitar; ficaram 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1040_antes_D081.docx` (md5 4daa32a7…).

md5 da v21 ao fim da execução: 4d8dcdc231372f492b446677e754971d

## D-082 — Fonte do «30–45%» do UHPC álcali-ativado (21/12/2026)

- **Origem:** sprint dos comentários, item 6 da `LEITURA_CRITICA_BANCA.md`; a frase não tinha citação.
- **Mudança:** «Outra pesquisa recente mostrou…» passou a «Glanz et al. (2023) mostraram…». O estudo (Frontiers in Built Environment, v. 9, 1196246) já estava nas Referências.
- **Números:** «cerca de 30-45%» passou a «32% a 45%» das emissões de CO₂. O trade-off ficou explícito: pegada de energia 44% a 83% maior, causada pelo ativador alcalino. Os dois valores foram conferidos no resumo do PDF.
- **Script:** `aplicar_D082_glanz.py`. O validador passou sem erro com `--author Claude` e depois de aceitar; ficaram 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1100_antes_D082.docx` (md5 4d8dcdc2…), comum à D-083.

## D-083 — Declaração de conflito de interesses (PRISMA 2020, item 26) (21/12/2026)

- **Origem:** Kiê pelo Duet, 21/12: «Pode», ao texto proposto.
- **3.1.1 (Protocolo):** parágrafo novo depois da disponibilidade dos registros: «Declaração de conflito de interesses: a autora é empregada da Sudeste Pré-Fabricados desde setembro de 2026. A empresa não financiou esta pesquisa nem participou do desenho, da análise ou da redação. A pesquisa contou com bolsa CAPES. Não há outros conflitos de interesse a declarar.»
- **Checklist PRISMA:** o item 26 passou a «Sim», com a seção 3.1.1.
- **Script:** `aplicar_D083_conflito.py`. O validador passou sem erro com `--author Claude` e depois de aceitar; ficaram 0 revisões abertas.

md5 da v21 ao fim da execução: 5c4ddaf448f5e46947b5e1751c4cc75e

## D-084 — Referência do artigo no 7th fib Congress (#1985) (21/12/2026)

- **Origem:** tarefa #1985, pedida pela Kiê pelo Duet (21/12). A busca no Gmail não achou nada; o PDF das pp. 3141–3150 dos anais está em `relatorio_2S2026/comprovantes/`.
- **Publicações:** citação «(Jacintho et al., 2026)» depois do título do artigo.
- **Referência nova:** JACINTHO, Ana Elisabete P. G. A.; LIMA, Kiê T.; SANTOS, Lucas G.; FORTI, Nádia C. S.; PIMENTEL, Lia L. Comparison of CO₂ emission of concretes with recycled aggregates and UHPC. In: FIB CONGRESS, 7., 2026, Lisboa. **Structural Concrete 2050: towards carbon neutrality, AI design, and robotic construction**. Proceedings of the 7th fib Congress. Edited by E. Júlio, P. Fernandes, J. Bogas, H. Costa and J. Gonilha. Lausanne: fib, 2026. p. 3141-3150. (fib Proceedings, n. 74).
- **Fontes dos dados:**
  - O PDF dá os autores, os editores (impressos na folha de rosto dos anais), as datas e as páginas.
  - A loja da fib dá a série «fib Proceedings No. 74» e a sede (Lausanne).
  - Os anais não têm ISBN nem DOI, por isso a referência não os traz.
- **Script:** `aplicar_D084_fib2026.py`. O validador passou sem erro com `--author Claude` e depois de aceitar; ficaram 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1120_antes_D084.docx` (md5 5c4ddaf4…).

md5 da v21 ao fim da execução: 9e5895e0918a1ad93f088beccec8e451

## D-085 — Título da capa e da folha de rosto sem quebras soltas (21/12/2026)

- **Origem:** dois comentários da Kiê na v21: «O titulo esta desconfigurado, corrija-o.» e «Aqui tambem está desconfiugurado.»
- **Mudança:** saíram 4 das 5 quebras de linha manuais que partiam o título em seis linhas. Ficou só a quebra depois de «Urbana:». O texto do título não mudou. Conferido no PDF renderizado (pp. 1 e 2). Os dois comentários dela foram marcados como resolvidos.
- **Script:** `aplicar_D085_titulo.py`.

## D-086 — Apêndice I só com o checklist PRISMA 2020 (21/12/2026)

- **Origem:** comentário da Kiê no Apêndice I: «Vamos manter aó a versao de 2020.»
- **Apêndice I:**
  - Saíram o parágrafo de crédito (Moher et al.) e a tabela PRISMA-P 2015, de 17 itens.
  - O título passou a «APÊNDICE I - checklist prisma 2020».
  - O checklist PRISMA 2020 (Tabela 20) fica igual.
- **3.1.1:** saiu a remissão ao «checklist PRISMA-P 2015 no Apêndice I».
- **Checklist PRISMA, item 24b:** saiu a mesma remissão.
- **Comentário:** o dela foi marcado como resolvido.
- **Script:** `aplicar_D086_apendice_prisma2020.py` (com `NOACCEPT=1`), depois `aceitar_D069.py <pasta> 2026-12-21T14:50:00Z`, que apaga as linhas de tabela.
- **Validação:** o validador passou sem erro nas duas edições, com `--author Claude` e depois de aceitar; ficaram 0 revisões abertas. O PDF renderizado tem 132 páginas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1150_antes_D085.docx` (md5 9e5895e0…).

md5 da v21 ao fim da execução: 0ae32410e62b582853960a18efdbbd09

## D-087 — Remissões soltas às Tabelas 1, 3 e 7 e links colados retirados (21/12/2026)

- **Origem:** sobras de edição na versão que a Kiê enviou (D-075). Kiê pelo Duet, 21/12: «Pode arrumar e tirar.»
- **Remissões:** saíram as referências cruzadas (campos REF) «Tabela 1», «Tabela 3» e «Tabela 7» que estavam no meio das frases (ex.: «pela Tabela 1ABNT NBR 17246-1»). As três frases já citavam a mesma tabela por extenso («reproduzidas na Tabela 1», «reproduzida na Tabela 3 desta dissertação», «protocolo (Tabela 7)»), por isso não foi preciso levá-las para o fim da frase.
- **Links:**
  - Saíram os 2 links do repositório do EDGAR colados antes de «O concreto convencional»; o link continua na fonte do gráfico.
  - Saiu o link da notícia do MCTI colado antes da referência BURNHAM.
- **Script:** `aplicar_D087_remissoes_links.py` (com `NOACCEPT=1`), depois `aceitar_D069.py <pasta> 2026-12-21T15:05:00Z`. Os 3 hyperlinks que ficaram vazios foram removidos.
- **Validação:** o validador passou sem erro com `--author Claude` e depois de aceitar; ficaram 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1210_antes_D087.docx` (md5 0ae32410…).

md5 da v21 ao fim da execução: f6d6774bcf4b04be4490ab0e081ec6fc

## D-088 — Remissão do prompt de extração corrigida (S-17 d, 21/12/2026)

- **Origem:** S-17 d, pedida pelo Duet a 21/12. A 3.1.5 dizia que a extração «aplicou um prompt estruturado (Apêndice II)», mas o Apêndice II traz o prompt da triagem no n8n.
- **Achado:** o prompt original da extração das nove variáveis (Claude Cowork) não está guardado no projeto. Não aparece no repositório, no Dropbox nem na pasta da dissertação. Os prompts das extrações por lotes da metanálise estão em `lotes_*/PROMPT.md`, neste repositório, que é público.
- **Mudanças:**
  - A remissão «(Apêndice II)» saiu da frase da extração.
  - No parágrafo da extração por pares entrou a frase «(as instruções de cada lote estão no repositório da pesquisa; Lima, 2026)».
  - No checklist PRISMA, item 9, saiu a observação sobre o Apêndice II. Entrou «As instruções das extrações por lotes estão no repositório (Lima, 2026).». O item continua «Parcial» por haver uma única revisora humana.
- Se a Kiê tiver o prompt do Cowork no computador dela, ele ainda pode entrar no Apêndice II.

## D-089 — Referência da ABNT NBR 6118:2014 (S-49, 21/12/2026)

- **Origem:** S-49. A frase da NBR 15116 na 3.2 cita «classes de agressividade I e II da ABNT NBR 6118:2014», mas as Referências só tinham a edição de 2023.
- **Conferido no texto da NBR 15116:2021** (Dropbox `/Normas/ABNT NBR 15116, 2021.md`):
  - A data vem da própria norma, em 5.2, p. 9: «limitada a 20 % da massa de agregados totais e a concretos das classes de agressividade I e II da ABNT NBR 6118:2014».
  - Pela seção 2 da norma, numa referência datada só vale a edição citada.
  - Por isso a frase fica como está e a edição de 2014 entra nas Referências, antes da de 2023: «ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS (ABNT). **NBR 6118**: projeto de estruturas de concreto: procedimento. Rio de Janeiro: ABNT, 2014.» Usou-se o mesmo formato da referência de 2023.
- **Em aberto:** o PDF da NBR 6118:2014 não foi obtido. A norma é paga e não está no Dropbox nem no Drive. Só falta isso para fechar a S-49 como está escrita.

### Script, validação e backup (D-088 e D-089)

- **Script:** `aplicar_D088_D089_prompt_nbr6118.py`. Aceitou as próprias revisões e deixou 3 comentários com a fonte, que ficam.
- **Validação:** o validador passou e ficaram 0 revisões abertas. O diff de texto mostra só as mudanças acima, com +1 parágrafo.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1630_antes_D088.docx` (md5 f6d6774b…).

md5 da v21 ao fim da execução: 3b45bc76ba704ec180d22753e6c92eba

## D-090 — Prompt de extração no Apêndice II (S-17 d, 21/12/2026)

- **Origem:** Kiê pelo Duet, 21/12: «trocar o prompt do Apêndice».
- **Decisão de aplicação:** o prompt do n8n continua no apêndice, porque a seção da triagem remete a ele («o fluxo e o prompt dessa versão constam do Apêndice II»). O prompt de extração entrou depois dele.
- **Mudanças:**
  - O título do apêndice passou a ser «APÊNDICE II - configuração da plataforma n8n e prompt de extração».
  - Entrou um parágrafo de introdução. Ele diz que o prompt original das nove variáveis (Cowork) não foi guardado e que os prompts por lote estão no repositório.
  - Entrou a transcrição de `lotes_sem_par/PROMPT.md`: a rodada de leitura integral de 27/09/2026, com 26 lotes. Saiu só a marcação Markdown.
  - Remissões ao exemplo do Apêndice II foram postas na 3.1.5 e no item 9 do checklist PRISMA.
- Cópia do prompt usado: `scripts_tarefa_agendada/PROMPT_lotes_sem_par.md` (pasta do projeto).

## D-091 — Gráfico 3 (IMBIE) e Figura 9 (VOSviewer) em português (#1092, #1120, 21/12/2026)

- **Origem:** as duas últimas correções da banca de qualificação. Kiê pelo Duet, 21/12: «Pede pro mestrado refazer as duas».
- **Gráfico 3:**
  - Foram traduzidos os rótulos: «Altimetria», «Balanço de massa superficial», «Taxa de variação (m/ano)», e a escala passou a usar vírgula decimal. Os mapas não mudaram.
  - A legenda original (The IMBIE Team, 2020, Figura 1) confirma as duas linhas: altimetria por radar (ERS, ENVISAT e CryoSat-2) e modelo de balanço de massa superficial HIRHAM5. A legenda foi conferida no manuscrito aceito (White Rose eprints 158669).
  - Correção no texto: «entre 2003 e 2019» passou a «entre 1992 e 2017, em períodos de cinco anos», que é o que o gráfico mostra.
  - A fonte passou a ser «The IMBIE Team (2020), com tradução nossa».
- **Figura 9:**
  - Os arquivos do VOSviewer desta busca não estão no projeto. A pasta `BUSCA 01` tem outro mapa, de 32 termos. Por isso os 84 rótulos foram traduzidos e redesenhados sobre o mesmo mapa: o texto em inglês foi apagado por inpainting e os rótulos esmaecidos foram cobertos por um fundo branco translúcido.
  - Um rótulo esmaecido ilegível também no original ficou como estava.
  - A fonte passou a ser «…com os termos traduzidos para o português pela autora».
- **Imagens:** `figuras_traduzidas/Grafico3_IMBIE_pt.png` e `figuras_traduzidas/Figura9_VOSviewer_pt.png`. Scripts: `grafico3_traduz.py` e `figura9_traduz_rotulos.py` (pasta do projeto).

### Script, validação e backup (D-090 e D-091)

- **Script:** `aplicar_D090_D091_apendice_figuras.py`. As imagens foram trocadas em `word/media/image3.png` e `image15.png`.
- **Validação:** o validador passou com 0 revisões abertas, +33 parágrafos e 134 páginas no PDF renderizado. As duas figuras foram conferidas no render (p. 22 e 54).
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1730_antes_D090.docx` (md5 3b45bc76…).

md5 da v21 ao fim da execução: c84f4691ea1d32a59c3d249fca8929a8

## D-092 — Pergunta do PICOC × recorte da hipótese, no fim da 3.1.1 (item 12 da leitura crítica, 21/12/2026)

- **Pedido:** a Kiê aprovou pelo Duet («Pode escrever essa frase.», 21/12, 10h29). A banca pode apontar que a PICOC (materiais estruturais sustentáveis, ACV) é mais ampla que a hipótese (UHPC contra concreto convencional e HPC).
- **Conferência antes de escrever:** a revisão **não foi registrada** em base de protocolos (a 3.1.1 já declara «não foi registrada previamente… PROSPERO ou OSF»). Por isso a frase fala na pergunta que orientou as buscas de 15/04/2025, e não em «protocolo registrado em abril de 2025», como estava na sugestão.
- **Texto inserido** (parágrafo novo depois da fonte da Tabela 6, PICOC): «A pergunta do PICOC e da Tabela 7 é ampla: trata dos materiais estruturais sustentáveis e do seu impacto avaliado por ACV, e foi ela que orientou as buscas de 15 de abril de 2025. A hipótese desta pesquisa (seção 1.4) é um recorte dessa pergunta: compara o UHPC com o concreto convencional e com o HPC, porque a resistência à compressão é o dado comum a todos os estudos incluídos e permite classificar cada par de resistência e emissão numa dessas três classes. A pergunta do protocolo não foi alterada, e os demais materiais sustentáveis entram na metanálise pelos moderadores de tipo de ligante e de presença de resíduo, descritos adiante.»
- **Fonte:** classes de resistência = F66; moderadores = F67/F77-b (`metanalise/DECISOES_METANALISE.md`).
- **Script:** `aplicar_D092_picoc_hipotese.py`. Revisões do Claude aceitas; comentário de fonte mantido.
- **Validação:** validador sem erros, 0 revisões abertas, +1 parágrafo, diff de texto só com o parágrafo novo.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1830_antes_D092.docx` (md5 c84f4691…).

md5 da v21 ao fim da execução: c83cb69860e1cb8719522be98e014f99

## D-093 — Corte 4,0/7 mantido; frase na 3.1.6 sobre o 7.º item (item 5 da leitura crítica, 21/12/2026)

- **Pedido:** a Kiê perguntou se o corte 4,0 devia mudar com o 7.º item. Depois da análise, respondeu pelo Duet: «Pode deixar a opção 1, pode manter 4.» (21/12, 10h32).
- **Análise:** a regra é o terço inferior, fixada a 24/08/2026 (CRITERIOS_E_NUANCES_RSL.md; D-008). Com 6 itens o corte caía em 4,0/6, e com 7 itens continua em 4,0/7, porque 382 dos 466 estudos têm QG = 0; só 4 estudos mudaram de estrato. Opções consideradas: 5,0/7 (proporção 4/6) põe 252 estudos (54%) na sensibilidade; 3,5/7 põe 65; um terço da escala (2,33) põe 13; o 4,0 só nos 6 itens originais põe 107. Nenhum número congelado muda.
- **Texto acrescentado** no fim do 2.º parágrafo dos estratos da 3.1.6: «A regra dos terços foi fixada em agosto de 2026 na escala de seis itens, em que o corte também caía em 4,0; a inclusão do sétimo item (QG, intervalo de confiança), em setembro de 2026, alterou o estrato de apenas quatro estudos.»
- **Script:** `aplicar_D093_corte_qualidade.py`. Revisão do Claude aceita; comentário de fonte mantido.
- **Validação:** validador sem erros, 0 revisões abertas, diff de texto só no parágrafo alterado.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1845_antes_D093.docx` (md5 c83cb698…).

md5 da v21 ao fim da execução: 68aa0c5cf857bbef3169b5df37e16e07

## D-094 — Quem conferiu o quê na seleção e na extração, na 3.1.5 (item 10 da leitura crítica, 21/12/2026)

- **Pedido:** a Kiê aprovou pelo Duet («Pode escrever sim, mas também a gente precisa fazer algumas conferências à mão», 21/12, 10h35).
- **Achado:** a resposta preparada dizia que toda decisão incomum foi conferida por leitura humana. Pelo registro, a auditoria sistemática foi da sessão do Claude; a autora decidiu os casos que as regras não resolviam.
- **Texto acrescentado** no fim do parágrafo da extração na 3.1.5: «A autora decidiu pessoalmente os casos que as regras de cada etapa não resolviam, assim como as decisões metodológicas da metanálise, e todas essas decisões estão registradas no repositório (Lima, 2026). A conferência sistemática foi feita pelos agentes: o título, o primeiro autor e o DOI de todos os arquivos PDF ligados ao banco de dados foram conferidos com os registros, e 655 pares com emissões por módulo da EN 15804 foram conferidos contra os PDFs, com 498 confirmados, 95 corrigidos e 62 retirados. Para estimar a confiabilidade do trabalho dos agentes, a autora reconferiu manualmente uma amostra aleatória estratificada por etapa: [RESULTADO DA AUDITORIA MANUAL, A PREENCHER].»
- ⚠️ **O trecho entre colchetes é provisório.** Sai quando a auditoria manual da Kiê terminar; a v21 não pode ser depositada com ele.
- **Fontes:** VERIFICACAO_TITULO_AUTOR_DOI.csv; F39 de metanalise/DECISOES_METANALISE.md.
- **Script:** aplicar_D094_quem_conferiu.py. Validação sem erros, 0 revisões abertas.
- **Backup:** versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1900_antes_D094.docx (md5 68aa0c5c…).

md5 da v21 ao fim da execução: 42d8cda9aa1d18502bb20d8f667f75cc

## D-095 — Comentários resolvidos apagados da v21, com o texto guardado no repositório (21/12/2026)

- **Pedido:** a Kiê, pelo Duet, primeiro resolveu os dois comentários do EDC («Pode resolver»; a sigla fica, porque aparece na 2.6) e os comentários do Claude que só registravam motivo ou estavam superados («Pode resolver»). Depois perguntou «Você não consegue apagar os comentários resolvidos?» e aprovou «Pode apagar assim»: guardar o texto e só depois apagar.
- **Exportação:** `dissertacao/COMENTARIOS_APAGADOS_v21_2026-12-21.csv`, com 267 comentários (262 do Claude e 5 da Kiê, todos já resolvidos). Colunas: id, autor, data, registro (D-xxx/F-xx), trecho anotado e texto. A contagem foi conferida e nenhum texto está vazio.
- **Apagados no Word:** os 267 comentários e os 801 marcadores (início, fim e referência) em document.xml, comments.xml, commentsExtended.xml, commentsIds.xml e commentsExtensible.xml. O texto da dissertação não mudou (diff vazio). O validador passou.
- **Ficam 9 comentários abertos, em 3 assuntos que dependem da Kiê:** 7 normas sem PDF na pasta (ids 118, 119, 120, 159, 160, 165 e 202), o «cerca de 865 kg» de Khozin et al. (392) e o trecho provisório da auditoria manual (430, D-094).
- **Backups:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1915_antes_resolver_EDC.docx`, `…_1920_antes_resolver_257.docx` e `…_1925_antes_apagar_comentarios.docx`.

md5 da v21 ao fim da execução: f6185505d2b0d719ef3b80a7937eee1f

## D-096 — Por que o objetivo do crédito de carbono ficou de fora, na Conclusão (item 11 da leitura crítica, 21/12/2026)

- **Pedido:** a Kiê aprovou pelo Duet («Pode pôr», 21/12, 10h42).
- **Texto acrescentado** depois de «…que se limitou às emissões de CO₂eq.»: «Esse objetivo exigiria a aplicação a um caso concreto, com custos e uma linha de base de emissões definidos, e o escopo final da pesquisa ficou restrito à metanálise das emissões publicadas nos estudos incluídos.»
- **Fonte:** decisão da Kiê de 13/12/2026 (S-38, escopo só metanálise). A resposta para a defesa está no item 11 de LEITURA_CRITICA_BANCA.md.
- **Script:** `aplicar_D096_credito_carbono.py`. Validação sem erros, 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1930_antes_D096.docx` (md5 f6185505…).

md5 da v21 ao fim da execução: bd57d172b059d2818eea78d03418ea70

## D-097 — Khozin et al. (2020): 865 kg de CO₂ por tonelada de clínquer, na 2.1 (item 6 da leitura crítica, 21/12/2026)

- **Pedido:** a Kiê aprovou pelo Duet («Pode aplicar», 21/12, 11h05).
- **Troca:** as duas frases «Na prática, para cada tonelada de cimento… 0,12-0,17 tCO₂ (Khozin; Khokhryakov; Nizamov, 2020)…» passaram a «Na produção do clínquer, principal componente do cimento Portland, a descarbonatação do calcário libera pelo menos 535 kg de CO₂ por tonelada, e a queima de combustíveis fósseis, cerca de 330 kg, o que soma cerca de 865 kg de CO₂ por tonelada de clínquer (Khozin; Khokhryakov; Nizamov, 2020, p. 2), sem considerar a reabsorção posterior por carbonatação.»
- **Fonte:** PDF do artigo, p. 2: «no less than 535 kg CO2 per 1 ton of clinker», «about 330 kg», e o total impresso como 835 kg, embora as parcelas somem 865. A unidade é a tonelada de clínquer; só o resumo fala em cimento. A estimativa de 0,12–0,17 t por tonelada de concreto não está no artigo e saiu. O comentário de fonte registra isso.
- **Comentário apagado:** o 392 (D-080), que pedia a conferência no PDF; texto guardado em `COMENTARIOS_APAGADOS_v21_2026-12-21.csv`.
- **Script:** `aplicar_D097_khozin_clinquer.py`. Validação sem erros, 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1945_antes_D097.docx` (md5 bd57d172…).

md5 da v21 ao fim da execução: e1146ecfc4112191dd3c7915c2c0296a

## D-098 — Origem dos 8% e diferença para os 2,75%, na 2.1 (item 13 da leitura crítica, 21/12/2026)

- **Pedido:** a Kiê aprovou pelo Duet («Pode aplicar», 21/12, 11h19).
- **Mudanças:** (1) a 1.ª frase da 2.1 passa a citar «(Olivier et al., 2016, p. 64-65)» no lugar de «(Scrivener et al., 2018)»; (2) «60% da calcinação (CO₂ de processo)» passa a «60% da descarbonatação do calcário (calcinação), o CO₂ de processo»; (3) entra um parágrafo novo depois de «(Crippa et al., 2025).» explicando que os 2,75% (só calcinação, sobre todos os GEE, EDGAR 2025) e os 8% (calcinação ≈ 4,0% do CO₂ fóssil de 2015 × 2, EDGAR 4.3.2) medem coisas diferentes, e que a base atual dá 7,54% (50/50) e cerca de 6,3% (60/40); (4) referência nova de Olivier et al. (2016).
- **Fontes conferidas nos PDFs:** Olivier et al. (2016), p. 12 (36,2 Gt), 64 (4,0%) e 65 («approximately the same level… roughly 8%»); Lehne e Preston (2018), p. 1, nota 13; Marceau, Nisbet e VanGeem (2006, PCA SN2095b.02), p. i (553 kg, 60%; 365 kg, 39%) e Tab. 24a, p. 26 (927 kg/t). A divisão do ABCP Roadmap 2025 não foi encontrada. Números do EDGAR 2025 em github.com/kielima/emisses-cimento-edgar, pasta `reproducao_8pct` (PRs #1 e #2 desse repositório).
- **Script:** `aplicar_D098_origem_8pct.py`. Validação sem erros, 0 revisões abertas. Item 13 marcado na LEITURA_CRITICA_BANCA.md.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_2000_antes_D098.docx` (md5 e1146ecf…).

## D-099 — Normas sem PDF: saem EN 1992-1-1, ACI 318-19 e EN 206; EHE-08 conferida (S-07, 21/12/2026)

- **Pedido:** a Kiê aprovou pelo Duet («Pode seguir assim», 21/12, 11h20), pela regra de 25/11 (nenhuma citação sem PDF na pasta).
- **3.1.1 (limiar de 20 MPa):** sai a comparação com o Eurocódigo 2 (C12/15) e o ACI 318 (17 MPa) e a frase do C16/20; fica «A adoção desse limite assegura que todo material incluído seja estrutural segundo a norma brasileira de projeto. Em contrapartida, os concretos de classe inferior a C20 ficam fora do corpus.»
- **Hierarquia da idade do ensaio:** os exemplos ficam só com a NBR 6118; a notação passa a «como as notações Cxx/yy e HA-xx, esta definida pela EHE-08 (ESPAÑA, 2008, p. 51)».
- **Referências:** saem ACI 318-19, EN 1992-1-1 e EN 206. A da EHE-08 ganha o Suplemento do BOE n. 203 (p. 1-304) com o link, porque o texto da instrução (art. 39.2, p. 51: «resistencia característica especificada del hormigón a compresión a 28 días») está no suplemento, não nas p. 35176–35178. PDFs em `/mnt/project-files/dissertacao/referencias_normas/`.
- **Comentários apagados:** 118, 119, 120, 159 e 160; texto guardado em `COMENTARIOS_APAGADOS_v21_2026-12-21.csv`. Ficam abertos o 165 (NBR 8953) e o 202 (EN 15804) até a Kiê mandar os PDFs pela PUC.
- **Script:** `aplicar_D099_normas_sem_pdf.py`. Validação sem erros, 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_2015_antes_D099.docx` (md5 4fba350a…).

md5 da v21 ao fim da execução: 6efbe82070c43e2c49a8a43b49947388

## D-100 — NBR 8953:2015 conferida no PDF; fecha o comentário 165 (S-07, 21/12/2026)

- **Pedido:** aviso do Duet de que a Kiê pôs a norma no Dropbox (`/Normas/NBR 8953 - 2015 - Concreto para fins estruturais.pdf`), com o pedido de conferir o trecho e fechar o comentário.
- **Conferência:** seção 4.1 e Tabela 1, p. 2: Grupo I = C20 a C50 (20 a 50 MPa), Grupo II = C55 a C100; seção 4.2: abaixo de C20 o concreto não é estrutural. Confere com o texto.
- **Mudanças:** «Grupo I da ABNT NBR 8953 (ABNT, 2015).» passa a «(ABNT, 2015, p. 2).»; na 2.x, «(ABNT NBR 8953:2015)» passa a «(ABNT, 2015, p. 2)» (formato autor-data).
- **Comentário apagado:** 165; texto guardado em `COMENTARIOS_APAGADOS_v21_2026-12-21.csv`. Cópia do PDF em `/mnt/project-files/dissertacao/referencias_normas/`. Fica aberto o 202 (EN 15804).
- **Script:** `aplicar_D100_nbr8953.py`. Validação sem erros, 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_2030_antes_D100.docx` (md5 6efbe820…).

md5 da v21 ao fim da execução: a1b3cacdd1ec52d59ad831dfd517c1bf

## D-101 — Auditoria manual enxuta: amostra sorteada e planilha cega (21/12/2026)

- **Pedido:** a Kiê pelo Duet («A versão enxuta.»), para dar uma porcentagem de confiabilidade às decisões tomadas com IA.
- **Amostra (semente 20261221, 95 itens):** Etapa 1, 30 (15 aceitos, 15 rejeitados em E1_moldavel/E1_construcao); Etapa 2, 20 (10 aceitos, 10 rejeitados); 30 pares fck × CO₂ de 30 estudos distintos do `dados_metanalise.csv` (24 do estrato principal, 6 de sensibilidade); 15 estudos Elegíveis com QA–QG.
- **Arquivos:** planilha cega `/mnt/project-files/dissertacao/auditoria_manual/AUDITORIA_MANUAL_cega_2026-12-21.xlsx` (3 sessões, só colunas amarelas para preencher); gabarito da IA em `gabarito_ia_nao_abrir/` (fora do repositório, para não ficar visível; o script refaz a amostra, conferido por md5 82b16784…). Script `dissertacao/auditoria_manual/sortear_amostra.py`.
- **Regras fixas:** a Kiê responde sem ver as respostas da IA; estrato com limite inferior de Wilson (95%) abaixo de 90% recebe mais 20 itens; erros são reportados e só se corrigem os dados congelados com nova decisão dela; o resultado vai para a 3.1.5 (comentário 430) como tabela e para a 7.1 numa frase.
- **Estado:** à espera das respostas da Kiê. Nada mudou na v21.

## D-102 — EN 15804:2012+A2:2019 conferida no PDF; fecha o comentário 202 (S-07, 21/12/2026)

- **Pedido:** aviso do Duet de que a Kiê pôs a norma no Dropbox (`/Normas/EN-15804-A2.pdf`, edição dinamarquesa DS/EN 15804:2012+A2:2019, texto do CEN, PDF escaneado lido por OCR).
- **Conferência:** seções 6.2.2 e 6.2.3, p. 17: A1 extração e processamento, A2 transporte até o fabricante, A3 fabricação, A4 transporte até a obra; A1 a A3 podem ser declarados como A1-3. Tabela 3, p. 36: 13 indicadores centrais, com GWP-total, fossil, biogenic e luluc. A referência (EN 15804:2012+A2:2019, CEN, 2019) bate com a edição.
- **Mudanças:** «módulos A1, A2, A3 e A4 da EN 15804» ganha «(CEN, 2019, p. 17)»; a frase dos 13 indicadores e da separação do GWP ganha «CEN, 2019, Tabela 3, p. 36» antes das duas fontes secundárias. O número 7 da versão +A1 continua só nas fontes secundárias.
- **Comentário apagado:** 202; texto guardado em `COMENTARIOS_APAGADOS_v21_2026-12-21.csv`. Cópia do PDF em `/mnt/project-files/dissertacao/referencias_normas/`.
- **Script:** `aplicar_D102_en15804.py`. Validação sem erros, 0 revisões abertas.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_2045_antes_D102.docx` (md5 a1b3cacd…).

md5 da v21 ao fim da execução: cf470d9ddd8bd0702bcaf337ef81c2c6

## D-103 — Auditoria manual dividida em 34 blocos pequenos (21/12/2026)

- **Pedido:** Kiê pelo Duet, 21/12: «Parece muito trabalhoso, eu tenho TDAH, quebre isso em tarefa menores e mais alcançáveis com objetivos que pareçam mais realistas pra mim executar manualmente.»
- **O que mudou:** a planilha cega da D-101 virou 34 arquivos em `/mnt/project-files/dissertacao/auditoria_manual/blocos/`, cada um com uma meta de uma linha («Bloco n de 34: …») e de 7 a 14 min: Etapa 1 em 6 blocos de 5 resumos; Etapa 2 em 10 blocos de 2 PDFs; pares em 10 blocos de 3; qualidade em 7 blocos de 2 e 1 de 1. Datas sugeridas de 22/12 a 13/01 (sem 24, 25 e 31/12 nem 01/01), em caixinhas na S-52 do TAREFAS_DISSERTACAO.md.
- **Não mudou:** a amostra, a semente 20261221, as regras da D-101 e o gabarito.
- **Script:** `dissertacao/auditoria_manual/dividir_blocos.py`.

## D-104 — Sumário e listas de figuras, gráficos e tabelas atualizados (S-01/#1944, 21/12/2026)

- **Pedido:** a Kiê pelo Duet (21/12): «Você não consegue fazer isso?», sobre atualizar o sumário e as três listas, que antes só o Word refazia.
- **Como:** o LibreOffice (headless) abriu a v21 e atualizou os 4 índices. As fontes Liberation têm a mesma métrica de Arial e Times New Roman. O resultado de cada campo TOC foi refeito no XML original, no formato do Word: hyperlink e PAGEREF para o marcador _Toc do título ou da legenda. Foram criados 7 marcadores _Toc novos, para as legendas e os títulos que ainda não tinham. Nada fora dos 4 campos mudou: o diff de texto só toca as listas e o sumário, e a validação passou sem erros.
- **Antes e depois:** as entradas antigas eram de versões anteriores (Figura 11 no lugar da Figura 1, por exemplo), com página «1» em tudo, e a lista de gráficos tinha 9 itens. Agora são 15 figuras, 13 gráficos, 21 tabelas e 61 entradas no sumário, com as páginas da paginação calculada (135 páginas).
- **Limite:** o Word pode paginar com uma página de diferença do LibreOffice. A atualização dos campos ao abrir (`updateFields`, D-048) continua ligada; responder Sim no Word corrige isso. Esse passo está na «Conferência final» do TAREFAS_DISSERTACAO.md.
- **Script:** `dissertacao/scripts/atualizar_listas_D104.py`.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-21_1250_antes_D104.docx` (md5 cf470d9d…).

md5 da v21 ao fim da execução: 70ccb28d5b554b11e876c597f4490363

## Execução agendada «Edições contínuas da dissertação» — 2026-12-22 (terça-feira)

Último commit processado: 7528ec3ab43529e71aaf26a017af6d49fc015dd1

- md5 da v21 no início = 70ccb28d… (igual ao fim da D-104): ninguém gravou a v21 desde 21/12. Nenhum .docx novo em `uploads/`, nenhuma revisão aberta, nenhum PR aberto.
- Auditoria completa não devida (a última é de 19/12); foram revistas só as linhas afetadas da matriz. A leitura crítica no papel de banca não foi repetida. O texto foi lido inteiro à procura de erros de língua e de citação.

### D-105 — Citações conferidas no PDF e revisão de língua (22/12/2026)

**Conferido no PDF da fonte (conteúdo):**

| Seção | Antes | Depois | Fonte |
|---|---|---|---|
| 3.1.8 | 75% dos estudos «adotam unidade funcional volumétrica ou mássica (tipicamente 1 m³ ou 1 kg de concreto)» | usam como unidade funcional um fluxo de referência (volume, área ou massa), p. 5; a variação é um desafio à comparabilidade, p. 6 | Backes et al., 2023. A unidade mais comum na fonte é 1 m² (36,1%), por isso «1 m³ ou 1 kg» não tinha apoio |
| 3.2, Unidade Funcional | citação direta que não seguia o original e sem página | citação corrigida, p. 1, tradução nossa | Backes et al., 2023 (#0439) |
| Discussão | «C65/70» | «C60/75» | Terán-Cuadrado et al., 2026: Tabela 1, Figuras 3 e 4 e conclusão; «C 65/70» só aparece no resumo do artigo. Agora igual à 3.1.8 |
| 6.5 | carbonatação compensa 43% das «emissões de produção do cimento» | 43% das «emissões de processo do cimento no período, sem contar a queima de combustíveis» | Xi et al., 2016, p. 1. Agora igual à 1.1.2 |

**Língua (sem mudar sentido nem números):** concordância («países que tiveram», «que o definem sejam atingidas», «foram encontradas», «foram identificadas»), grafia («Constituintes», «publica», «pós-fissuração», «monitora», «início à era»), «onde» → «em que», «desta/deste» para a própria pesquisa, vírgulas (inclusive as que sobravam junto do símbolo ci_t), frases emendadas por vírgula e conectivos da 7.2. «A força do UHPC» → «A resistência do UHPC».

- 27 comentários novos no Word, um por mudança, com a fonte. Alterações aceitas (regra da Kiê de 07/12); os comentários ficam.
- **Verificação:** validador da skill docx sem erros na versão controlada (autor Claude) e na versão aceita; diff de texto só com as mudanças previstas; 49 legendas SEQ, 24 tabelas e 31 desenhos, iguais antes e depois; comentários 15 → 42; 0 revisões abertas; 135 páginas no LibreOffice, como antes.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D105.py`.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-22_0655_antes_D105.docx` (md5 70ccb28d…).

### Relatório da execução

1. **Conformidade:** 30 conformes, 0 divergentes, 0 ausentes, 0 sem respaldo, 3 em aberto no repositório (#12, #14 e o novo #33). Desde 19/12 foram atualizadas as linhas #3, #5, #6, #25 e #32.
2. **Aplicado:** D-105 (tabela acima), tarefa #0439.
3. **Tarefas marcadas:** #0439, «aplicado, aguarda OK da Kiê»; nota de estado na S-02.
4. **Commits e PR:** este registro e a matriz, no PR desta execução.
5. **Mudou no repositório desde 58b5eba:** só registros da dissertação (#414 a #454), `CADERNO_PUC_2025-08.md`, `ORIENTACAO_ANA_2025-08-11.md` e `CLAUDE.md`. Nada em `metanalise/`, nas planilhas, nos lotes ou em `00_REFERENCIAS/`.
6. **Possíveis problemas no repositório:** B1–B4 seguem «por confirmar» no `DECISOES_METANALISE.md` e B7 também está sem fecho, embora o código e o texto aprovado (D-007) já os usem; o I² multinível do código não tem decisão registrada.
7. **Bloqueado:** marcador «[RESULTADO DA AUDITORIA MANUAL, A PREENCHER]» na 3.1.5, até a Kiê terminar os 34 blocos (S-52); página de Heath e Mann (2012), S-02: a definição bate com o resumo do artigo, mas o PDF não abriu na Wiley nem no OSTI.
8. **Perguntas abertas:** (a) registrar B1–B4 e B7 como fechadas no DECISOES, como estão no código e no texto; (b) registrar a fórmula do I² multinível e citá-la no Método; (c) S-12, ordem da 5.1.3 e medida de importância principal; (d) D-058, reescrever ou não o parágrafo das nove variáveis; (e) edições de 21/12 que parecem acidentais (D-075), se ainda houver alguma por confirmar; (f) PDF de Heath e Mann (2012); (g) OKs pendentes da lista de tarefas.

md5 da v21 ao fim da execução: d545f8f734cb139f780b90610b0ebb60

### D-106 — Página de Heath e Mann (2012) conferida no PDF (24/12/2026)

- **Origem:** S-02 / D-042. Não há versão aberta legítima (Unpaywall `is_oa: false`; OSTI 1041356 só com a ficha; NREL e DOE sem PDF, procurado a 09/12). A Kiê baixou pela CAPES e pôs no Drive, `04_DISSERTAÇÃO/01_REFERÊNCIAS/Heath e Mann (2012) - Background and Reflections on the LCA Harmonization Project.pdf` (id `1h1-2HVeENXwgyoNNH54pZ390HauICI23`, sha256 `57de551e…a640a`, 4 páginas, S8–S11).
- **Conferência:** a frase da v21 (Método, secção «Harmonização e normalização dos dados e medida de efeito»: «a harmonização é uma abordagem metanalítica que trata a inconsistência de métodos e premissas entre as estimativas publicadas») traduz a p. S10: «Harmonization is a meta-analytical approach that addresses inconsistency in methods and assumptions of previously published life cycle impact estimates.» A outra passagem que define o termo, na p. S9 («a meta-analytical procedure called "harmonization" that adjusted the previously published estimates…»), descreve o procedimento do projeto, não a definição usada.
- **Mudança:** «(Heath; Mann, 2012)» → «(Heath; Mann, 2012, p. S10)», em alteração controlada (autor Claude) com 1 comentário com a citação original; aceita (regra da Kiê de 07/12), o comentário fica. A referência (v. 16, n. S1, p. S8-S11, DOI) já estava certa.
- **Verificação:** validador da skill docx sem erros; diff de texto só nesta citação; 1.870 parágrafos, 24 tabelas e 31 desenhos, iguais antes e depois; 0 revisões abertas.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D106.py`.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-24_1100_antes_D106.docx` (md5 d545f8f7…); v21 depois: md5 2e1d4a3d….
- **Tarefas:** S-02 e D-042 «aplicado, aguarda OK da Kiê» (falta só carregar em F9, S-01).

### D-107 — Números da F79 (Colangelo separado) na v21 (24/12/2026)

- **Origem:** S-24 / F79. Colangelo et al. (2020) passou de 1 para 8 pares. A Kiê autorizou a troca a 24/12: «Pode trocar nos 3» (dissertação, página e slide 32a).
- **O resultado principal não muda** (10,54 [9,87–11,20]; 1.113 pares, 302 estudos).

| Onde | Antes | Depois |
|---|---|---|
| Resumo; Abstract; Método (fluxograma PRISMA); 5.1; Discussão (abertura); Conclusão (1.º parágrafo e contribuições) | 1.498 pares | 1.505 pares |
| Método, idade do ensaio | 1.498 observações; 317 sem idade | 1.505; 324 sem idade |
| Método, Gráfico 8 | 999 pares publicados em kg/m³ | 1.006 (imagem nova de `metanalise/figuras_pagina/unidades_co2.png`) |
| 5.1, resultado principal | 1.158 pares do principal; 45 só com desconto | 1.165; 52 |
| Tabela 13, «Emissões com descontos de créditos» | 1.158 / 311; 10,38 [9,71–11,05] | 1.165 / 311; 10,40 [9,73–11,06] |
| Texto após a Tabela 13; Discussão (créditos) | 10,38 | 10,40 |

- 16 comentários novos no Word, com a fonte. Alterações aceites (regra da Kiê de 07/12); os comentários ficam.
- **Verificação:** validador da skill docx sem erros na versão controlada e na aceita; diff de texto só nestes 12 parágrafos; parágrafos, 24 tabelas, 31 desenhos e 49 legendas SEQ iguais; 43 comentários anteriores preservados (43 → 59); 0 revisões abertas; 135 páginas no LibreOffice, como antes.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D107.py`.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-24_1803_antes_D107.docx` (md5 2e1d4a3d…); v21 depois: md5 9966bbce….

md5 da v21 depois da D-107: 9966bbce419eb042f04c12a802d1699e

## Execução agendada «Edições contínuas da dissertação» — 2026-12-25 (sexta-feira)

Último commit processado: cf9ec10557903fd98a716939b4e3fa35b0953710

- md5 da v21 no início = 9966bbce… (igual ao fim da D-107): ninguém mais gravou a v21. Nenhum .docx novo em `uploads/`, nenhuma revisão aberta, nenhum PR aberto.
- Auditoria completa não devida (a última é de 19/12, há 6 dias; a próxima execução já a faz). Foram revistas as linhas da matriz afetadas pela F79 e pelas D-106 e D-107.

### D-108 — Versão dos dados citada na 3.1.8 (25/12/2026)

| Onde | Antes | Depois | Motivo |
|---|---|---|---|
| 3.1.8, disponibilidade dos scripts | «a versão usada nesta dissertação está preservada na versão marcada metanalise-congelada-2026-11-28 do mesmo repositório» | «a versão usada nesta dissertação é a de 24 de dezembro de 2026 (commit bddd1e6 do mesmo repositório)» | A marca de 28/11 não contém o que o texto usa: tem 1.498 pares (o texto usa 1.505, F79) e não tem os scripts nem os resultados de família, ligante e reciclado, região, viés e vida útil revista (F66 a F77-b). O commit `bddd1e6` (PR #457) contém tudo |
| Referências, LIMA (2026) | Acesso em: 22 nov. 2026 | Acesso em: 25 dez. 2026 | Os 1.505 pares só estão no repositório desde 24/12; link conferido (HTTP 200) |
| Estrutura do Trabalho; 5.1.3; legenda do Gráfico 11; Discussão; Conclusão; checklist PRISMA (itens 10a e 12) | «cit» sem subscrito | ci_t com o t subscrito | 7 lugares que tinham ficado diferentes do resto do texto |

- 9 comentários novos no Word, com a fonte. Alterações aceitas (regra da Kiê de 07/12); os comentários ficam.
- **Verificação:** validador da skill docx sem erros na versão controlada (autor Claude) e na aceita; diff de texto só nestes 9 parágrafos; 1.939 parágrafos, 24 tabelas, 31 desenhos e 49 legendas SEQ, iguais; comentários 59 → 68; 0 revisões abertas; 135 páginas no LibreOffice, como antes.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D108.py`.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-25_0655_antes_D108.docx` (md5 9966bbce…).

### Relatório da execução

1. **Conformidade:** 30 conformes, 0 divergentes, 0 ausentes, 0 sem respaldo, 3 em aberto no repositório (#12, #14 e #33). A linha #23 estava divergente (desde a F66, e não só desde a F79; as auditorias anteriores não o viram) e ficou conforme com a D-108. Linhas atualizadas: #9, #16, #20, #21 e #23.
2. **Aplicado:** D-108. Conferidos sem mudança: os números da F79 na v21 (1.505, 398, 1.165/311, 340/87, 52, 324 sem idade, 10,40 [9,73–11,06]) batem com `dados_metanalise.csv` e `resumo_modelos.csv`; nenhuma sobra de 1.498, 1.158, 10,38 ou 317; todas as citações diretas longas do corpo do texto têm página.
3. **Tarefas:** nota de estado na #1970 (trocar o commit pela marca final ou pelo DOI).
4. **Commits e PR:** este registro e a matriz, no PR desta execução.
5. **Mudou no repositório desde 7528ec3:** #455 (D-105), #456 (D-106), #457 (F79: Colangelo em 8 pares) e #458 (D-107).
6. **Possíveis problemas no repositório:** a marca `metanalise-congelada-2026-11-28` não reproduz os resultados finais; convém criar uma marca nova quando texto e metanálise estiverem fechados (junto com a #1970). B1 a B4 seguem «por confirmar» no `DECISOES_METANALISE.md` e B7 não tem fecho; o I² multinível do código não tem decisão registrada.
7. **Bloqueado:** marcador «[RESULTADO DA AUDITORIA MANUAL, A PREENCHER]» na 3.1.5, até a Kiê terminar os 34 blocos (S-52); os arquivos dos blocos continuam como em 21/12.
8. **Perguntas abertas:** (a) registrar B1 a B4 (e B7) como confirmadas no DECISOES, já feita em 22/12 e sem resposta; (b) registrar a fórmula do I² multinível e citá-la no Método; (c) D-058, reescrever ou não o parágrafo das nove variáveis; (d) edições de 21/12 que parecem acidentais (D-075), se ainda houver alguma; (e) OKs pendentes da lista de tarefas. Fechadas desde 22/12: S-12 e Heath e Mann (S-02).

md5 da v21 ao fim da execução: 58b35bc71af30e76152a1603fe7f87fa

### D-109 — Definições da auditoria manual iguais às da v21 (25/12/2026)

- **Autorização:** Kiê, 25/12/2026 («Pode corrigir as definições de "moldável" e "construção" na planilha da auditoria manual e nos blocos da Etapa 1, para ficarem iguais às da v21»).
- **Motivo:** o resumo escrito em 21/12 (D-101 e D-103) não seguia o critério da Etapa 1 (`CRITERIOS_E_NUANCES_RSL.md:340-418`) nem o da v21.
- **Texto novo:** «Moldável: Rejeitado só se o produto final for de catálogo, com forma e dimensões fixas (tijolo, bloco de alvenaria, paver, telha). Nos outros casos, inclusive sem material definido, Aceito. Construção: Aceito se tiver relação com a construção civil, mesmo sem função estrutural.»
- **Onde:** planilha cega (aba LEIA PRIMEIRO, A11), blocos 1 a 6 (A2) e os dois scripts que os geram. Em cada arquivo só essa célula mudou; amostra e respostas intactas. A v21 não mudou.

### D-110 — Auditoria manual: bloco 1 respondido e cálculo de concordância (26/12/2026)

- **Bloco 1:** respostas da Kiê (dadas ao Claude Duet, sem ver as da IA) transcritas para `BLOCO_01_de_34.xlsx`, conferidas por releitura. O gabarito não foi aberto.
- **Regra da Kiê (26/12):** «não deve ser avaliado se foi rejeitado no C1». Com «moldável» Rejeitado, «construção» em branco é «não avaliada», e não erro.
- **Script novo:** `dissertacao/auditoria_manual/calcular_concordancia.py` (não havia nenhum). Aplica essa regra às Etapas 1 e 2 e só abre o gabarito com os 34 blocos completos. Testado com dados fictícios.
- **[CONFIRMADA — Kiê, 26/12/2026, 14h49: «Pular o CO₂»]:** na Etapa 2, resistência Rejeitado deixa o CO₂ em branco, como não avaliado, e nunca como erro (D-111).
- **[IMPLEMENTAÇÃO — por confirmar]:** a mesma sequência vale para quando a IA rejeitou no primeiro critério; «dúvida» vale Aceito na Etapa 1 e fica fora da conta na Etapa 2.
- **Em aberto:** limite de Wilson (95 itens ou mais 20 por grupo) e as regras de comparação dos pares fck × CO₂ e dos itens de qualidade.

### D-111 — Auditoria manual: CO₂ não avaliado se a resistência for rejeitada (26/12/2026)

- **Decisão da Kiê (26/12, 14h49):** «Pular o CO₂». Na Etapa 2, resistência Rejeitado deixa o CO₂ em branco, como não avaliado. O cálculo de concordância já fazia isso (D-110).
- **Instrução acrescentada:** «Se a resistência for Rejeitado, deixe o CO₂ em branco (não avaliado).» na planilha cega (aba LEIA PRIMEIRO), nos blocos 7 a 16 (A2) e nos dois scripts que os geram. Em cada arquivo só essa célula mudou; nenhuma resposta foi tocada.
- **Bloco 2:** respostas da Kiê transcritas em 26/12 e conferidas por releitura.
- **Em aberto:** o tratamento de «dúvida», a perguntar à Kiê antes de abrir o gabarito.

### D-112 — Auditoria manual: «dúvida» na Etapa 2 (26/12/2026) — APLICADA

- **[DECISÃO DA KIÊ, 26/12/2026, 17h28: «Pode aplicar»]**, repassada pelo coordenador. Ela aprovou a partir de um resumo, não do texto completo. Fora do resumo ficaram três pontos, já usados na triagem: classe de projeto conta como resistência; o CO₂ pode ser calculado com números do próprio artigo; conferir texto, tabelas e figuras.
- **Origem:** a Kiê perguntou «Mas pq marcar como dúvida?» (26/12, 17h01, relatado pelo coordenador). Leitura: a Etapa 2 não usa «dúvida»; se o artigo não deixar claro o par fck e CO₂ da mesma mistura, a resposta é Rejeitado, com o motivo na nota. A Etapa 1 não muda.
- **Confere com o protocolo:** as decisões finais da Etapa 2 no banco são só Aceito, Rejeitado ou não avaliado, e valor sem atribuição clara à mistura é Rejeitado (`lotes_etapa2/PROMPT_E2.md`, regras de 21/09 e 02/10/2026).
- **Onde o texto resumido diverge do protocolo:** não cita o mínimo de 20 MPa; «o próprio artigo traz» parece excluir a resistência de outra fonte da mesma mistura (26/09) e o fator de CO₂ genérico com a fonte citada (F30); não diz o que fazer com o CO₂ do edifício sem volume de concreto (F18) nem com valores só em porcentagem (regra 7).
- **Onde havia «dúvida» na Etapa 2:** aba LEIA PRIMEIRO (A4, frase geral) e lista de opções da planilha; lista de opções dos blocos 7 a 16; `sortear_amostra.py`, `dividir_blocos.py` e `calcular_concordancia.py`.
- **Texto dos blocos 7 a 16 e da planilha:** «Resistência: Aceito se o artigo traz a resistência à compressão (medida ou classe de projeto) do material que estuda e pelo menos uma mistura chega a 20 MPa. CO₂: Aceito se o artigo traz a emissão em kg de CO₂ ligada à mesma mistura ou sistema, ou os números para calculá-la (por exemplo, o total e o volume de concreto). Só porcentagem, ou só o total do edifício sem o volume de concreto = Rejeitado. Valor de outra fonte vale se for da mesma mistura, ou do fator usado para ela, com a fonte citada. Confira texto, tabelas e figuras. Se mesmo assim o artigo não deixar claro, Rejeitado, com o motivo na nota. Se a resistência for Rejeitado, deixe o CO₂ em branco (não avaliado).»
- **Script:** `dissertacao/auditoria_manual/aplicar_D112_etapa2.py`. Aplicado em 26/12 à planilha, aos blocos 7 a 16 e aos três scripts. Conferido célula a célula: mudaram só as instruções e a lista de opções da Etapa 2; nenhuma resposta. Versões anteriores em `versoes_anteriores_D112/`, na pasta da auditoria. O gabarito não foi aberto.

### D-113 — Figura 10 com 1.505 pares e detalhes de referências (S-54) (28/12/2026)

- **Pedido:** coordenador, 28/12/2026, a partir de um erro achado no tópico dos slides. Base: regra da Kiê de 24/12 («Todo erro encontrado será corrigido») e tarefa S-54.

| Onde | Antes | Depois | Motivo |
|---|---|---|---|
| Figura 10 (PRISMA), última caixa | n = 398; 1.498 pares | n = 398; 1.505 pares | F79; a D-107 trocou o texto, mas não a imagem. Os 398 estudos conferem com o texto e a F79. Só esses dígitos mudaram na imagem |
| 5 citações de «Punhagui; Massucato, 2024» (IBRACON, síntese das entidades e quadro comparativo) | Punhagui; Massucato, 2024 | Belizario-Silva, 2024 | Mesma obra e mesmo ISBN; a folha de rosto dá Fernanda Belizario Silva como autora e os outros dois como editores |
| Referência BELIZARIO-SILVA (2024) | sem link | com «CT-101», link e acesso em 28 dez. 2026 | Recebeu o link da referência repetida, que saiu (PUNHAGUI; MASSUCATO) |
| Referência FHWA (2022b) | link com erro 500 | https://rosap.ntl.bts.gov/view/dot/64959 | **Título mantido:** a capa diz «Service Life Design Reference Guide», mas a folha de documentação técnica do próprio relatório diz «Reference Guide for Service Life Design of Bridges» |
| FURBERG et al., referência e citação | 2021 | 2022 | O fascículo v. 26, n. 3 é de junho de 2022 (Crossref); 2021 é a data on-line. Mesmo critério de TERÁN-CUADRADO (D-067) |
| Referência ONU (2020) | Secretary-General’s remarks at the Climate Ambition Summit | Transcript of the Secretary-General’s press conference following Climate Ambition Summit | É o título da página do link; o conteúdo sustenta a frase citada |

- 11 comentários novos no Word, com a fonte. Alterações aceitas (regra da Kiê de 07/12); os comentários ficam.
- **Outras figuras:** as 31 imagens foram vistas uma a uma; nenhuma outra traz 1.498. **Por decidir:** o Gráfico 8 soma 1.506 em kg CO₂eq/m³ (1.006 + 500), um a mais que os 1.505. O gráfico da página conta também as linhas fora do limite de 20 MPa (F47); não foi mexido.
- **Verificação:** validador da skill docx sem erros na versão controlada (autor Claude) e na aceita; diff só nestes parágrafos; 1.939 → 1.938 parágrafos (a referência repetida); 24 tabelas e 31 desenhos, iguais; comentários 68 → 79; 0 revisões abertas; 135 páginas no LibreOffice, como antes; Figura 10 vista na p. 66 do PDF.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D113.py`. Figura: `dissertacao/figuras/prisma_2020_4etapas.html` e `.png`, com cópia na pasta do projeto.
- **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-28_0300_antes_D113.docx` (md5 58b35bc7…).

md5 da v21 ao fim da execução: f0161e348e3c074e5ea1ae64e94a8bf0

### D-114 — Gráfico 8 sem a mistura abaixo de 20 MPa (28/12/2026)

- **Pedido:** coordenador, 28/12/2026; fecha o ponto «Por decidir» da D-113. Base: regra da Kiê de 24/12 («Todo erro encontrado será corrigido»). Correção da contagem na página: PR #468, F47 (complemento) em `metanalise/DECISOES_METANALISE.md`.
- **Mudança:** só a imagem do Gráfico 8 (`metanalise/figuras_pagina/unidades_co2.png`): pares publicados em kg/m³ 1.006 → 1.005; com os 500 convertidos, 1.505, igual ao texto. A diferença era a mistura de 16 MPa da SANDANAYAKE (3419).
- **Texto, legenda e tabelas:** nenhum cita 1.006 nem 1.506; nada a mudar. O comentário da D-107 no Word («999 → 1.006») ficou, como histórico, ao lado do novo.
- **Verificação:** validador da skill docx sem erros; texto igual, parágrafo a parágrafo (1.938); 24 tabelas e 31 desenhos; comentários 79 → 80; 0 revisões abertas; 135 páginas no LibreOffice; Gráfico 8 visto na p. 68 do PDF.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D114.py`. **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-28_0310_antes_D114.docx` (md5 f0161e34…).

md5 da v21 ao fim da execução: c2826cf152c1b043ba3ffd2eeaec7914

### D-115 — Limite inferior do fck no método: 20 MPa (28/12/2026)

- **Origem:** achado ao conferir o texto à volta do Gráfico 8 (D-114). Base: regra da Kiê de 24/12 («Todo erro encontrado será corrigido»).
- **Mudança (método, parágrafo antes do Gráfico 8):** «limites de plausibilidade de 1 a 300 MPa para o fck» → «limites de 20 MPa (limiar da Etapa 2) a 300 MPa para o fck». O limite de CO₂ não muda.
- **Fonte:** `metanalise-export.py` (`FCK_MIN, FCK_MAX = 20, 300`) e F47; em `metanalise/dados_metanalise.csv`, os 1.505 pares vão de 20,0 a 211,8 MPa. O texto já dizia, na definição da Etapa 2, que misturas abaixo de 20 MPa ficam fora. Nenhum resultado muda.
- **Verificação:** validador da skill docx sem erros na versão controlada (autor Claude) e na aceita; só esse parágrafo mudou; comentários 80 → 81; 0 revisões abertas; 135 páginas.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D115.py`. **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-28_0320_antes_D115.docx` (md5 c2826cf1…).

md5 da v21 ao fim da execução: d68fcb3adab8369d2f6d058d267bb0b9

## Execução agendada «Edições contínuas da dissertação» — 2026-12-28 (segunda-feira)

Último commit processado: adf4bef50b3402a0aced9c634af2fbc241919211

- md5 da v21 no início = d68fcb3a… (igual ao fim da D-115): ninguém mais gravou a v21. Nenhum .docx novo em `uploads/`, nenhuma revisão aberta, nenhum PR aberto.
- Auditoria completa feita (a anterior era de 19/12): v21 lida por inteiro e comparada com `RESULTADOS_CONGELADOS_2026-11-28.md` (secções 13 e 14), F79, `dados_metanalise.csv` e `FUNIL_PRISMA.csv`. A comparação foi por leitura; por script, só as contagens da vida útil.

### D-116 — Correções da auditoria completa (28/12/2026)

| Onde | Antes | Depois | Fonte |
|---|---|---|---|
| Discussão, «O papel da vida útil» | «A escolha de 100 anos para o UHPC fica entre o consenso das normas e as projeções da literatura.» | «As normas e as projeções da literatura apontam vidas úteis muito diferentes.» | A escolha de 100 anos era da ACV paramétrica retirada (D-069, D-071). Na metanálise, 15 dos 19 pares de UHPC têm 50 anos (`dados_metanalise.csv`; F33, F73) |
| Discussão, «Fronteira do sistema, transporte e créditos» | A2 incluído × demais: «10,72 contra 10,54» | «10,72 contra 10,22» | 10,54 é o ci de todos os pares; o dos demais é 10,22 [9,35–11,09], 465 pares / 128 estudos (`RESULTADOS_CONGELADOS_2026-11-28.md:125`). O p (0,482) não muda |
| 3.1.1, viés de relato | «os 1.643 registros excluídos exclusivamente por ausência de dado» | «os 1.643 registros excluídos na Etapa 2, por falta de dado extraível ou por resistência inferior a 20 MPa,» | `FUNIL_PRISMA.csv`, linha e2x: os 1.303 excluídos pela resistência incluem os de fck < 20 MPa |
| 7.1 Limitações, viés de relato | «os 1.643 registros excluídos por ausência de dado podem diferir» | «entre os 1.643 registros excluídos nessa etapa, os que não publicaram os dados podem diferir» | a mesma |
| 7.1 Limitações, buscas | — | frase nova: «As buscas também foram limitadas a artigos em acesso aberto, e estudos publicados só por assinatura podem ter ficado de fora.» | o filtro está descrito na 3.1.3 e faltava nas limitações |
| Lista de Equações | páginas digitadas à mão: 45, 46, 48 e 48 | campos ligados às equações: 68, 70, 71 e 71 | páginas conferidas no PDF do LibreOffice; o Word as recalcula com o sumário |

- Nenhum resultado muda. 6 comentários novos no Word, com a fonte. Alterações aceitas (regra da Kiê de 07/12); os comentários ficam.
- **Verificação:** validador da skill docx sem erros na versão controlada (autor Claude) e na aceita; diff de texto só nos 9 parágrafos editados; 1.938 parágrafos, 24 tabelas, 31 desenhos e 49 legendas SEQ, iguais; comentários 81 → 87; 0 revisões abertas; 135 páginas, como antes. O arquivo foi gravado duas vezes: a primeira gravação quebrava a linha da Equação 1 e foi substituída.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D116.py`. **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-28_0654_antes_D116.docx` (md5 d68fcb3a…).

### D-117 — Cálculo do I² total no Método (28/12/2026)

- **Quem escolheu:** o Claude (coordenador do projeto), e não a Kiê. O texto só descreve um cálculo já feito, não muda resultado e pode ser desfeito.
- **Onde ficou:** seção 3.2, «Avaliação da heterogeneidade», segundo parágrafo (p. 74 no LibreOffice), novo:

> O I² total apresentado nos resultados considera os dois componentes da estrutura multinível. Ele foi calculado dividindo a soma de τ²₁ e τ²₂ pela variação total, que reúne esses dois componentes e a variância amostral típica dos pares. Cheung (2014, p. 215) define uma parcela de I² para cada nível, com esse mesmo denominador, e o I² total é a soma das duas parcelas. A variância amostral típica foi calculada pela fórmula de Higgins e Thompson (2002, p. 1546).

- **Código:** `metanalise/funcoes_modelo.R`, `i2_multinivel` (linhas 62 a 68): 100 × Σσ² ÷ [Σσ² + (k − p) ÷ tr(P)]. No modelo sem moderadores, (k − p) ÷ tr(P) é igual à equação 9 de Higgins e Thompson.
- **Fontes abertas:** Cheung (2014, p. 215, equações 11 e 12) e Higgins e Thompson (2002, p. 1546, equação 9), nos PDFs do Drive; página do metafor sobre I² multinível (https://www.metafor-project.org/doku.php/tips:i2_multilevel_multivariate), com a mesma fórmula do código. Nakagawa e Santos (2012), citado no comentário do código, não foi aberto e por isso não entrou no texto. Nenhuma referência nova: as duas já estavam na lista.
- **Conferência do valor:** recalculado em Python com `dados_metanalise.csv` (1.113 pares) e os τ² do modelo (23,1719 e 3,8843): variância típica 0,0128 e I² 99,95%, como no texto (85,60% entre artigos e 14,35% entre formulações; as parcelas não entraram no texto).
- **Verificação:** validador sem erros na versão controlada (autor Claude) e na aceita; a única diferença de texto é o parágrafo novo; 1.939 parágrafos, 24 tabelas, 31 desenhos, 49 SEQ, 88 comentários, 0 revisões abertas, 135 páginas.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D117.py`. **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2026-12-28_0659_antes_D117.docx` (md5 e1358597…).

### Relatório da execução

1. **Conformidade:** 32 conformes, 0 divergentes, 0 ausentes, 0 sem respaldo, 1 em aberto no repositório (#33). A #14 ficou conforme com a D-117. As linhas #11, #16, #20 e #24 tinham trechos divergentes e ficaram conformes com a D-116.
2. **Aplicado:** D-116 e D-117.
3. **Tarefas:** nenhuma marcada; as correções vieram da auditoria, e não da lista.
4. **Commits e PR:** este registro e a matriz, no PR #471 (D-116) e no PR seguinte (D-117).
5. **Mudou no repositório desde cf9ec10:** #459 a #470 (D-108 a D-115; B1 a B4 confirmadas pela Kiê; auditoria manual; gráfico de unidades com 1.005 pares nativos). Nenhum resultado do modelo mudou.
6. **Possíveis problemas no repositório:** a fórmula do I² multinível está registrada aqui (D-117), mas não no `DECISOES_METANALISE.md`, que esta tarefa não altera; B7 não tem fecho; `FUNIL_PRISMA.csv` não separa, nos 1.303, os que saíram por fck < 20 MPa.
7. **Bloqueado:** marcador «[RESULTADO DA AUDITORIA MANUAL, A PREENCHER]» na 3.1.5, até a Kiê terminar os 34 blocos (S-52); DOI ou marca final (#1970).
8. **Perguntas abertas:** (a) fechada pela D-117, por escolha do Claude, que a Kiê pode rever; (b) fecho da B7; (c) D-058, reescrever ou não o parágrafo das nove variáveis; (d) edições de 21/12 que parecem acidentais (D-075), se ainda houver alguma; (e) OKs pendentes da lista de tarefas. Detalhe menor, não corrigido: dois textos alternativos de figura com caracteres corrompidos («DescriÃ§Ã£o gerada automaticamente»), invisíveis na página.

md5 da v21 ao fim da execução: 63fc12a80990ac8bf52a1101dfd8e652

## Execução agendada «Edições contínuas da dissertação» — 2027-01-01 (sexta-feira)

Último commit processado: 409e0b3170ef22ddee945f3ecdfe817a32dac7b9

- md5 da v21 no início = 63fc12a8… (igual ao fim da D-117): ninguém mais gravou a v21. Nenhum .docx novo em `uploads/`, nenhuma revisão aberta, nenhum PR aberto.
- A execução de 31/12 não editou nada (limite de uso) e parou ao ver esta em curso.
- Auditoria completa não devida: a última é de 28/12 (4 dias). Desde `adf4bef` só entraram os registros D-116 e D-117; nenhum elemento da matriz foi afetado.

### D-118 — Fondation Louis Vuitton (S-58), pontes de Bourg-lès-Valence e relação a/ag do UHPC (01/01/2027)

- **Origem:** S-58. Ao abrir Tayeh et al. (2023) para conferi-la, as outras citações a essa fonte e os parágrafos vizinhos mostraram mais dois erros. Base: regra da Kiê de 24/12 («Todo erro encontrado será corrigido»).

| Onde | Antes | Depois | Fonte |
|---|---|---|---|
| Parágrafo da Figura 2 | «utiliza 1.900 painéis brancos de UHPFRC para criar uma estrutura leve…» (Tayeh et al., 2023) | envoltória opaca revestida por 19.000 painéis, todos diferentes entre si (Aubry et al., 2013, p. 37); o motivo da escolha e os 45 m ficam com Tayeh et al. (2023, p. 22) | Aubry et al. (2013, p. 37), artigo dos projetistas. Tayeh et al. (p. 22) escrevem «1900» citando o próprio Aubry: o erro está em Tayeh |
| Legenda e lista: Figura 2 | «Foundation» | «Fondation» | nome próprio |
| Histórico do UHPC | «duas passarelas na rodovia Bourg-lès-Valence», sem fonte | «duas pontes em Bourg-lès-Valence, no contorno viário de Valence», (Hajar et al., 2004) | Hajar et al. (2004, seção 2.3): «first road UHPC bridges», no «Valence bypass» |
| Traço do UHPC | a/ag «(~0,18)» | «inferior a 0,25 (Kravanja et al., 2024, p. 1)» | 0,18 não aparece como relação a/ag em Kravanja et al. (texto do PDF pesquisado); a p. 1 traz a definição da FHWA, < 0,25, e a p. 5, água/cimento de 0,20 a 0,25 |
| Consistência do UHPC | a/ag «(~0,18)», sem fonte | «(inferior a 0,25)» | a mesma |
| Comparação HPC × UHPC | a/ag «em torno de 0,20 (Tayeh et al., 2023)» | «inferior a 0,25 (Kravanja et al., 2024, p. 1)» | Tayeh et al. não dão número para o UHPC, só «very low w/c ratio» |
| Referências | — | AUBRY, Simon et al. (2013), nova, entre AFNOR e BACKES | PDF aberto, p. 37–48: https://afgc.asso.fr/app/uploads/2014/01/pp-37-48-Aubry.pdf |

- Fora do controle de alterações: o nome na lista de figuras (texto em cache do campo) e três textos alternativos de figura com caracteres corrompidos (pendência menor de 28/12).
- Nenhum resultado da metanálise muda. 7 comentários novos no Word, com a fonte. Alterações aceitas (regra da Kiê de 07/12).
- **Verificação:** validador da skill docx sem erros de esquema na versão aceita; na controlada (autor Claude), o único texto sem marca é o da lista de figuras, citado acima. Diff de texto só nos pontos da tabela; parágrafos 1.939 → 1.940 (a referência nova); 24 tabelas, 31 desenhos e 49 SEQ, iguais; comentários 88 → 95; 0 revisões abertas; 135 páginas no LibreOffice, como antes; p. 27, 28 e 111 vistas em imagem.
- **Script:** `/mnt/project-files/dissertacao/scripts_tarefa_agendada/aplicar_D118.py`. **Backup:** `versoes_anteriores/DISSERTAÇÃO_KIÊ_v21_2027-01-01_1207_antes_D118.docx` (md5 63fc12a8…).

### Relatório da execução

1. **Conformidade:** sem mudança desde 28/12: 32 conformes, 1 em aberto no repositório (#33).
2. **Aplicado:** D-118 (S-58 e os dois erros vizinhos).
3. **Tarefas:** S-58 marcada «aplicado na v21, aguarda OK da Kiê».
4. **Commits e PR:** este registro e a matriz, num PR só.
5. **Mudou no repositório desde adf4bef:** #471 e #472, só registros da dissertação.
6. **Possíveis problemas no repositório:** os mesmos de 28/12 (fórmula do I² fora do `DECISOES_METANALISE.md`; B7 sem fecho; `FUNIL_PRISMA.csv` não separa fck < 20 MPa).
7. **Bloqueado:** resultado da auditoria manual na 3.1.5 (S-52, blocos da Kiê); DOI ou marca final (#1970); PDFs da S-55.
8. **Perguntas abertas:** B7; D-058 (parágrafo das nove variáveis); edições de 21/12 que parecem acidentais (D-075), se ainda houver; OKs pendentes da lista de tarefas.

md5 da v21 ao fim da execução: 3df1f1e7243eca575ea5c30f65dea9de
