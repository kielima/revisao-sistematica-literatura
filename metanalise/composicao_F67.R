# ================================================================
# F67 (Kiê, 2026-11-28) — família (resistência) + ligante + reciclado
# Acrescenta análise; NÃO altera os números congelados da F65.
# Entrada: metanalise/f67_campos_composicao.csv (campos_composicao_F67.py)
# Desfechos: ci (kg CO2-eq/(m3.MPa)) e CO2 por m3 (kg CO2-eq/m3).
# Regras fixadas ANTES da rodada (F67):
#  - modelo aditivo ~ familia_res + ligante + reciclado (ref: Convencional, portland, nao);
#  - importância relativa = pseudo-R² (redução da soma das variâncias aleatórias face ao
#    modelo nulo); parte exclusiva de cada campo = R² completo − R² sem esse campo;
#    parte partilhada = R² completo − soma das exclusivas;
#  - ranking só de combinações com >= 10 pares de >= 3 estudos;
#  - sensibilidade: o mesmo modelo sem os pares com CO2 que inclui armadura.
# Correr da raiz do repo: Rscript metanalise/composicao_F67.R
# ================================================================
suppressPackageStartupMessages({library(metafor); library(dplyr)})
source("metanalise/funcoes_modelo.R")
out <- "metanalise/resultados"
d <- read.csv("metanalise/dados_metanalise.csv", encoding = "UTF-8", stringsAsFactors = FALSE)
cmp <- read.csv("metanalise/f67_campos_composicao.csv", stringsAsFactors = FALSE)
d <- merge(d, cmp[, c("obs_id", "familia_res", "ligante", "reciclado", "inclui_armadura")], by = "obs_id")
d$estudo <- factor(d$estudo); d$obs_id <- factor(d$obs_id)
d <- prepara_base(d)
princ <- subset(d, estrato == "principal" & sem_bruto == 0)
princ$familia_res <- factor(princ$familia_res, levels = c("Convencional", "HPC", "UHPC"))
princ$ligante <- factor(princ$ligante, levels = c("portland", "portland_adicoes", "alcali_ativado", "alternativo"))
princ$reciclado <- factor(princ$reciclado, levels = c("nao", "sim"))
stopifnot(nrow(princ) == 1113)

# vi por desfecho: ci usa monta_vi (A3/A4); CO2/m3 usa só a dispersão publicada do CO2
# (relvar = cv_co2^2/n) e, sem ela, a mesma regra híbrida por classe (A3) aplicada ao CO2.
vi_para <- function(dd, y) {
  dd$yi <- dd[[y]]
  if (y == "ci") return(monta_vi(dd))
  rel <- ifelse(is.na(dd$cv_co2), NA_real_, dd$cv_co2^2 / n_or_1(dd$ic_co2_n))
  pmax(ifelse(!is.na(rel), dd$yi^2 * rel, vi_hibrido(dd)), VI_MIN)
}
fit <- function(dd, y, mods = NULL, method = "REML") {
  dd$yy <- dd[[y]]; dd$vv <- vi_para(dd, y)
  if (is.null(mods)) return(rma.mv(yy, vv, random = ~ 1 | estudo / obs_id, data = dd, method = method, sparse = TRUE))
  rma.mv(yy, vv, mods = as.formula(paste("~", mods)), random = ~ 1 | estudo / obs_id,
         data = dd, method = method, sparse = TRUE)
}
r2 <- function(m, m0) max(0, 1 - sum(m$sigma2) / sum(m0$sigma2))
# R² marginal (Nakagawa; Schielzeth, 2013): variância dos valores previstos pelos efeitos fixos
# sobre (essa variância + soma das variâncias aleatórias + variância amostral típica de
# Higgins e Thompson). Acrescentado a 28/11 (Kiê: «Confirmo»), fica entre 0 e 1.
r2m <- function(m) {
  f <- as.vector(model.matrix(m) %*% m$b); vf <- var(f)
  w <- 1 / m$vi; k <- length(w); s2 <- (k - 1) * sum(w) / (sum(w)^2 - sum(w^2))
  vf / (vf + sum(m$sigma2) + s2)
}

campos <- c("familia_res", "ligante", "reciclado")
imp <- list(); coef <- list(); rank <- list()
for (cen in c("todos", "sem_armadura")) {
  base <- if (cen == "todos") princ else subset(princ, inclui_armadura == "nao")
  for (y in c("ci", "co2_kg_m3")) {
    m0 <- fit(base, y)
    mf <- fit(base, y, paste(campos, collapse = " + "))
    R2f <- r2(mf, m0)
    excl <- sapply(campos, function(cp) R2f - r2(fit(base, y, paste(setdiff(campos, cp), collapse = " + ")), m0))
    # acrescentado na mesma rodada (28/11): teste de razão de verosimilhança com ajuste ML,
    # porque o pseudo-R² saiu negativo/nulo no CO2 por m3 (componentes de variância que sobem
    # ao juntar moderadores) e deixou de ser interpretável. As duas medidas ficam no ficheiro.
    mfML <- fit(base, y, paste(campos, collapse = " + "), method = "ML")
    R2mf <- r2m(mf)
    for (cp in campos) {
      j <- grep(paste0("^", cp), rownames(mf$b))
      a <- anova(mf, btt = j)
      mrML <- fit(base, y, paste(setdiff(campos, cp), collapse = " + "), method = "ML")
      lr <- anova(mfML, mrML)
      mr <- fit(base, y, paste(setdiff(campos, cp), collapse = " + "))
      ms <- fit(base, y, cp)
      imp[[length(imp) + 1]] <- data.frame(cenario = cen, desfecho = y, campo = cp, k = mf$k,
        R2_completo = R2f, R2_exclusivo = excl[[cp]], R2_partilhado = R2f - sum(excl),
        QM = a$QM, gl = length(j), p = a$QMp,
        dAIC_ao_retirar = AIC(mrML) - AIC(mfML), LRT = lr$LRT, p_LRT = lr$pval,
        R2m_completo = R2mf, R2m_exclusivo = R2mf - r2m(mr), R2m_so_este_campo = r2m(ms))
    }
    for (i in seq_len(nrow(mf$b))) coef[[length(coef) + 1]] <- data.frame(cenario = cen, desfecho = y,
      termo = rownames(mf$b)[i], est = mf$b[i, 1], ic95_inf = mf$ci.lb[i], ic95_sup = mf$ci.ub[i], p = mf$pval[i], k = mf$k)
    # combinações elegíveis (>= 10 pares de >= 3 estudos)
    base$combo <- paste(base$familia_res, base$ligante, base$reciclado, sep = " | ")
    cel <- base |> group_by(combo) |> summarise(k = n(), estudos = n_distinct(estudo), .groups = "drop")
    ok <- cel$combo[cel$k >= 10 & cel$estudos >= 3]
    bb <- subset(base, combo %in% ok); bb$combo <- factor(bb$combo)
    mc <- fit(bb, y, "combo - 1")
    for (i in seq_len(nrow(mc$b))) {
      nm <- sub("^combo", "", rownames(mc$b)[i])
      rank[[length(rank) + 1]] <- data.frame(cenario = cen, desfecho = y, combinacao = nm,
        k = cel$k[cel$combo == nm], estudos = cel$estudos[cel$combo == nm],
        est = mc$b[i, 1], ic95_inf = mc$ci.lb[i], ic95_sup = mc$ci.ub[i])
    }
    for (nm in setdiff(cel$combo, ok)) rank[[length(rank) + 1]] <- data.frame(cenario = cen, desfecho = y,
      combinacao = nm, k = cel$k[cel$combo == nm], estudos = cel$estudos[cel$combo == nm],
      est = NA, ic95_inf = NA, ic95_sup = NA)
  }
}
write.csv(do.call(rbind, imp), file.path(out, "f67_importancia_relativa.csv"), row.names = FALSE)
write.csv(do.call(rbind, coef), file.path(out, "f67_coeficientes.csv"), row.names = FALSE)
write.csv(do.call(rbind, rank), file.path(out, "f67_combinacoes.csv"), row.names = FALSE)
cat("ok\n")
