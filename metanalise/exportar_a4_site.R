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
grupos <- list(sim = "sim", sim_provavel = c("sim", "provavel"))

ajusta_rapido <- function(dd) {
  dd$vi <- monta_vi(dd, NULL)
  rma.mv(yi, vi, random = ~ 1 | estudo / obs_id, data = dd, method = "REML", sparse = TRUE)
}

dd0 <- princ; dd0$yi <- dd0$ci
m0 <- ajusta_rapido(dd0)
m0d <- ajusta(dd0)  # conferência com o ajuste denso do resto do projecto
stopifnot(abs(m0$b[1] - m0d$b[1]) < 1e-6, abs(m0$ci.lb[1] - m0d$ci.lb[1]) < 1e-6)
ref <- c(mu = as.numeric(m0$b[1]), lb = m0$ci.lb[1], ub = m0$ci.ub[1])

coef_b <- princ$coef_betoneira_kg_m3_km; coef_b[is.na(coef_b)] <- 0
grid <- expand.grid(e = seq_len(E_MAX), grupos = names(grupos), stringsAsFactors = FALSE)
fit <- function(i) {
  g <- grid[i, ]
  dd <- princ
  soma <- dd$a4_grupo %in% grupos[[g$grupos]]
  dd$yi <- ifelse(soma, (dd$co2_kg_m3 + coef_b * g$e) / dd$fck, dd$ci)
  m <- ajusta_rapido(dd)
  c(mu = as.numeric(m$b[1]), lb = m$ci.lb[1], ub = m$ci.ub[1])
}
r <- do.call(rbind, mclapply(seq_len(nrow(grid)), fit, mc.cores = max(1, detectCores())))
grid <- cbind(grid, r)

curva <- list()
for (gr in names(grupos)) {
  s <- grid[grid$grupos == gr, ]; s <- s[order(s$e), ]
  curva[[gr]] <- list(round(c(ref[1], s$mu), 4), round(c(ref[2], s$lb), 4), round(c(ref[3], s$ub), 4))
}
sidac <- jsonlite::fromJSON("metanalise/transporte_a4_sidac.json")
out <- list(
  gerado = format(Sys.Date()),
  base = "estrato principal, CO2 sem desconto (F9); A4 só no grupo sim (F38) ou sim+provavel (opção à parte); um ajuste por km-equivalente de betoneira x1 (F75)",
  k = m0$k, estudos = length(unique(princ$estudo)),
  n_sim = sum(princ$a4_grupo == "sim"), n_provavel = sum(princ$a4_grupo == "provavel"),
  referencia = round(ref, 3), e_max = E_MAX, km_max = 300, factores = c(1, 1.5, 2.5),
  massa_premissa_kg_m3 = sidac$massa_premissa_kg_m3,
  modos = lapply(sidac$modos, function(m) list(co2_kg_tkm = m$co2_kg_tkm,
    capacidade_t = m$capacidade_t, capacidade_m3 = if (is.null(m$capacidade_m3)) NA else m$capacidade_m3)),
  curva = curva)
dir.create("metanalise/resultados", showWarnings = FALSE)
writeLines(jsonlite::toJSON(out, auto_unbox = TRUE, digits = NA, na = "null"),
           "metanalise/resultados/a4_site.json")
message("ajustes: ", nrow(grid))
