# ================================================================
# F77-b (Kiê, 2026-12-07: «Adota a nova. Escória de alto forno e cinza entra como reciclado»)
# = composicao_F67.R com reciclado = reciclado_amplo (F77-a: qualquer resíduo no traço, incl.
# cinza, escória e sílica a substituir cimento). Saídas f77b_*.csv; os f67_* ficam como histórico.
# Entrada: metanalise/f67_campos_composicao.csv (campos_composicao_F67.py)
# Desfechos: ci (kg CO2-eq/(m3.MPa)) e CO2 por m3 (kg CO2-eq/m3).
# Regras fixadas ANTES da rodada (F67):
#  - modelo aditivo ~ familia_res + ligante + reciclado (ref: Convencional, portland, nao);
#  - importância relativa: ΔAIC ao retirar cada campo (ajuste ML) e R² marginal (adaptado de
#    Nakagawa; Schielzeth, 2013). O pseudo-R² (redução das variâncias aleatórias) foi retirado
#    pela F68 por não ser interpretável neste modelo (saía nulo/negativo);
#  - ranking só de combinações com >= 10 pares de >= 3 estudos;
#  - sensibilidade: o mesmo modelo sem os pares com CO2 que inclui armadura.
# Correr da raiz do repo: Rscript metanalise/composicao_F67.R
# ================================================================
suppressPackageStartupMessages({library(metafor); library(dplyr)})
source("metanalise/funcoes_modelo.R")
out <- "metanalise/resultados"
d <- read.csv("metanalise/dados_metanalise.csv", encoding = "UTF-8", stringsAsFactors = FALSE)
cmp <- read.csv("metanalise/f67_campos_composicao.csv", stringsAsFactors = FALSE)
d <- merge(d, cmp[, c("obs_id", "familia_res", "ligante", "reciclado_amplo", "inclui_armadura")], by = "obs_id")
d$estudo <- factor(d$estudo); d$obs_id <- factor(d$obs_id)
names(d)[names(d) == "reciclado_amplo"] <- "reciclado"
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
# R² marginal ADAPTADO de Nakagawa e Schielzeth (2013): variância dos valores previstos pelos
# efeitos fixos sobre (essa variância + soma das variâncias aleatórias + variância amostral
# típica de Higgins e Thompson). Somar a variância amostral é a adaptação para metanálise (não
# está no artigo original). A parte «exclusiva» é a diferença entre dois modelos ajustados à
# parte, não uma partição: pode dar ligeiramente negativa.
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
    mf <- fit(base, y, paste(campos, collapse = " + "))
    # teste de razão de verosimilhança e ΔAIC com ajuste ML (modelos encaixados, mesmos dados)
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
# ---------------- F68: «mesma resistência» com os campos novos ----------------
# Pergunta: na mesma resistência, o ligante ou o reciclado reduzem o ci? Formato do fck fixado
# antes da rodada da F66 (ci > 0): curva de potência log(ci) ~ ligante + reciclado + log(fck),
# vi_log = vi / ci^2 (método delta); reta e curva log como sensibilidade. A família não entra:
# ela é a própria resistência (F66/F67).
ms_out <- list()
dP <- princ; dP$vi_ci <- vi_para(dP, "ci"); dP$lci <- log(dP$ci); dP$vlog <- dP$vi_ci / dP$ci^2
dP$lfck <- log(dP$fck)
mP <- rma.mv(lci, vlog, mods = ~ ligante + reciclado + lfck, random = ~ 1 | estudo / obs_id,
             data = dP, method = "REML", sparse = TRUE)
mR <- fit(princ, "ci", "ligante + reciclado + fck")
dL <- princ; dL$lfck <- log(dL$fck); mL <- fit(dL, "ci", "ligante + reciclado + lfck")
for (nm in c("potencia_principal", "reta_sensibilidade", "curva_log_sensibilidade")) {
  m <- switch(nm, potencia_principal = mP, reta_sensibilidade = mR, curva_log_sensibilidade = mL)
  for (i in seq_len(nrow(m$b))) {
    e <- m$b[i, 1]; lo <- m$ci.lb[i]; hi <- m$ci.ub[i]
    ms_out[[length(ms_out) + 1]] <- data.frame(modelo = nm,
      escala = ifelse(nm == "potencia_principal", "log(ci)", "ci"), termo = rownames(m$b)[i],
      k = m$k, est = e, ic95_inf = lo, ic95_sup = hi, p = m$pval[i],
      pct = ifelse(nm == "potencia_principal" & !grepl("intrcpt|lfck", rownames(m$b)[i]), 100 * (exp(e) - 1), NA),
      pct_inf = ifelse(nm == "potencia_principal" & !grepl("intrcpt|lfck", rownames(m$b)[i]), 100 * (exp(lo) - 1), NA),
      pct_sup = ifelse(nm == "potencia_principal" & !grepl("intrcpt|lfck", rownames(m$b)[i]), 100 * (exp(hi) - 1), NA))
  }
}
write.csv(do.call(rbind, ms_out), file.path(out, "f77b_mesma_resistencia.csv"), row.names = FALSE)

write.csv(do.call(rbind, imp), file.path(out, "f77b_importancia_relativa.csv"), row.names = FALSE)
write.csv(do.call(rbind, coef), file.path(out, "f77b_coeficientes.csv"), row.names = FALSE)
write.csv(do.call(rbind, rank), file.path(out, "f77b_combinacoes.csv"), row.names = FALSE)
cat("ok\n")
