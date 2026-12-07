# ================================================================
# F63 (#1808 parte painel) — grelha do modelo com A4 para o controlo
# interactivo do painel kielima.com/metanalise.
# Decisão da Kiê (2026-11-27): A4 entra na dissertação como tabela
# (sensibilidade_a4.R) e no site como controlo interactivo distância × modo.
#
# Mesmas regras da F59 (sensibilidade_a4.R): estrato principal, CO2 sem
# desconto (F9), A4 somado só ao grupo `sim` (F38) — os «prováveis» numa
# opção à parte (D1, F59); factor SIDAC ×1 / ×1,5 / ×2,5 (D1).
# Diferença: aqui o modo é escolhido pelo leitor (o mesmo para todos os
# pares somados), em vez do modo padrão do tipo transportado.
#   A4 [kg CO2-eq/m3] = factor × coef_<modo> [kg CO2-eq/(m3·km)] × km
# (coef_<modo> = factor SIDAC × massa volúmica, do motor_a4.py).
#
# Entrada: dados_metanalise.csv + transporte_a4_motor.csv (por obs_id).
# Saída: resultados/a4_site.json (curva do modelo em km-equivalentes)  →  inserir_a4_site.py
# Uso: Rscript metanalise/exportar_a4_site.R  (da raiz do repositório)
# ================================================================
suppressPackageStartupMessages({ library(metafor); library(dplyr); library(parallel) })
source("metanalise/funcoes_modelo.R")

d <- read.csv("metanalise/dados_metanalise.csv", stringsAsFactors = FALSE)
m4 <- read.csv("metanalise/transporte_a4_motor.csv", stringsAsFactors = FALSE)
modos <- c("betoneira", "truck_3e", "carreta_4e", "carreta_5e")
cols <- paste0("coef_", modos, "_kg_m3_km")
m4 <- m4[, c("obs_id", "a4_grupo", cols)]
d <- left_join(d, m4, by = "obs_id")
stopifnot(!any(is.na(d$a4_grupo)))
d <- prepara_base(d)
princ <- subset(d, estrato == "principal" & sem_bruto == 0)

# ----------------------------------------------------------------
# F75 (Kiê, 2026-12-01): superfície volume total da obra × distância.
# O A4 que se soma a cada par é  factor × coef_<modo> × km × L,  com
#   coef_<modo> = factor SIDAC do modo × massa volúmica do par  (motor_a4.py)
#   L = (viagens × carga por viagem) / volume da obra  (≥ 1; ×2 se contar a volta)
# Como coef_truck/carreta = 0,7 ou 0,6 × coef_betoneira em todos os pares, o A4 de
# qualquer combinação é o da betoneira ×1 a uma distância equivalente
#   e = factor × (SIDAC_modo / 0,10) × km × L   [km-equivalentes de betoneira ×1].
# Por isso basta UM ajuste do modelo por km-equivalente: e = 0, 1, …, E_MAX
# (cobre 300 km, factor ×2,5, a volta e o pior L com volume ≥ 10 m³). O painel
# lê o μ de cada (volume, distância, veículo, factor) nesta curva, interpolando
# linearmente entre dois km-equivalentes inteiros (diferença entre vizinhos ≈ 0,003).
# Substitui a grelha de 7.224 ajustes da F63 (que é o caso L = 1 desta curva).
# ----------------------------------------------------------------
E_MAX <- 2300
# F76 (Kiê, 2026-12-01): filtros do painel por família de resistência (F66/F67:
# Convencional / HPC / UHPC), reciclado (incluir / excluir) e ligantes alternativos
# (álcali-ativado + CSA/magnésio/gesso…, campo ligante da F67; incluir / excluir).
# 4 × 2 × 2 = 16 cenários, cada um com a sua curva. Para caber no tempo da rodada,
# a curva tem um ajuste por km-equivalente inteiro de 0 a 300 (= cada km real em
# betoneira ×1, carga cheia) e de 10 em 10 acima disso; conferido na curva inteira
# da F75 (um ajuste por inteiro até 2.300): o erro da interpolação de 10 em 10 acima
# de 300 é ≤ 0,00012 (abaixo do arredondamento a 4 casas).
E_GRID <- c(0:300, seq(310, E_MAX, by = 10))
MIN_ESTUDOS <- 3
grupos <- list(sim = "sim", sim_provavel = c("sim", "provavel"))

f67 <- read.csv("metanalise/f67_campos_composicao.csv", stringsAsFactors = FALSE)[, c("obs_id", "familia_res", "ligante", "reciclado_amplo")]
princ <- left_join(princ, f67, by = "obs_id")
stopifnot(!any(is.na(princ$familia_res)))
princ$alt <- princ$ligante %in% c("alcali_ativado", "alternativo")
princ$rec <- princ$reciclado_amplo == "sim"  # F77-b: reciclado amplo (qualquer resíduo no traço)

ajusta_rapido <- function(dd) {
  dd$vi <- monta_vi(dd, NULL)
  rma.mv(yi, vi, random = ~ 1 | estudo / obs_id, data = dd, method = "REML", sparse = TRUE)
}

dd0 <- princ; dd0$yi <- dd0$ci
m0 <- ajusta_rapido(dd0)
m0d <- ajusta(dd0)  # conferência com o ajuste denso do resto do projecto
stopifnot(abs(m0$b[1] - m0d$b[1]) < 1e-6, abs(m0$ci.lb[1] - m0d$ci.lb[1]) < 1e-6)

cens <- expand.grid(fam = c("todas", "Convencional", "HPC", "UHPC"), rec = c(1, 0), alt = c(1, 0),
                    stringsAsFactors = FALSE)
cens$chave <- paste(cens$fam, cens$rec, cens$alt, sep = "|")
sub_cen <- function(c) {
  s <- princ
  if (c$fam != "todas") s <- s[s$familia_res == c$fam, ]
  if (c$rec == 0) s <- s[!s$rec, ]
  if (c$alt == 0) s <- s[!s$alt, ]
  s
}
validos <- sapply(seq_len(nrow(cens)), function(i) length(unique(sub_cen(cens[i, ])$estudo)) >= MIN_ESTUDOS)

# um trabalho por (cenário, grupo): ajustes sequenciais ao longo de e, cada um a partir
# das variâncias do anterior (mesmo óptimo REML, ~20 % mais rápido)
jobs <- expand.grid(c = which(validos), g = names(grupos), stringsAsFactors = FALSE)
corre <- function(j) {
  s <- sub_cen(cens[jobs$c[j], ]); soma <- s$a4_grupo %in% grupos[[jobs$g[j]]]
  cb <- s$coef_betoneira_kg_m3_km; cb[is.na(cb)] <- 0
  init <- NULL; out <- matrix(NA_real_, length(E_GRID), 3)
  for (k in seq_along(E_GRID)) {
    s$yi <- ifelse(soma, (s$co2_kg_m3 + cb * E_GRID[k]) / s$fck, s$ci)
    s$vi <- monta_vi(s, NULL)
    m <- rma.mv(yi, vi, random = ~ 1 | estudo / obs_id, data = s, method = "REML", sparse = TRUE,
                control = if (is.null(init)) list() else list(sigma2.init = init))
    init <- m$sigma2
    out[k, ] <- c(m$b[1], m$ci.lb[1], m$ci.ub[1])
  }
  out
}
res <- mclapply(seq_len(nrow(jobs)), corre, mc.cores = max(1, detectCores()), mc.preschedule = FALSE)

cenarios <- list()
for (i in seq_len(nrow(cens))) {
  s <- sub_cen(cens[i, ])
  if (!validos[i]) {
    cenarios[[cens$chave[i]]] <- list(k = nrow(s), estudos = length(unique(s$estudo)), curva = NULL)
    next
  }
  curva <- list()
  for (gr in names(grupos)) {
    o <- res[[which(jobs$c == i & jobs$g == gr)]]
    curva[[gr]] <- lapply(1:3, function(j) round(o[, j], 4))
  }
  cenarios[[cens$chave[i]]] <- list(k = nrow(s), estudos = length(unique(s$estudo)),
    n_sim = sum(s$a4_grupo == "sim"), n_provavel = sum(s$a4_grupo == "provavel"),
    referencia = round(sapply(curva$sim, `[`, 1), 3), curva = curva)
}
base <- cenarios[["todas|1|1"]]
stopifnot(abs(base$referencia[1] - m0$b[1]) < 1e-3)
sidac <- jsonlite::fromJSON("metanalise/transporte_a4_sidac.json")
out <- list(
  gerado = format(Sys.Date()),
  base = "estrato principal, CO2 sem desconto (F9); A4 só no grupo sim (F38) ou sim+provavel (opção à parte); curva do modelo por km-equivalente de betoneira x1 (F75), por família/reciclado/ligante (F76)",
  k = base$k, estudos = base$estudos, n_sim = base$n_sim, n_provavel = base$n_provavel,
  referencia = base$referencia, e_max = E_MAX, km_max = 300, factores = c(1, 1.5, 2.5),
  min_estudos = MIN_ESTUDOS, e_grid = E_GRID,
  massa_premissa_kg_m3 = sidac$massa_premissa_kg_m3,
  modos = lapply(sidac$modos, function(m) list(co2_kg_tkm = m$co2_kg_tkm,
    capacidade_t = m$capacidade_t, capacidade_m3 = if (is.null(m$capacidade_m3)) NA else m$capacidade_m3)),
  cenarios = cenarios)
dir.create("metanalise/resultados", showWarnings = FALSE)
writeLines(jsonlite::toJSON(out, auto_unbox = TRUE, digits = NA, na = "null", null = "null"),
           "metanalise/resultados/a4_site.json")
message("cenários: ", sum(validos), " de ", nrow(cens), "; ajustes: ", nrow(jobs) * length(E_GRID))
