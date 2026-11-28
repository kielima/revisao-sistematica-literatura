# ================================================================
# F66 (Kiê, 2026-11-28) — metarregressão com família + resistência
# Acrescenta análise; NÃO altera os números congelados da F65.
# Decisão completa: metanalise/DECISOES_METANALISE.md, secção F66.
#
# (1) principal da F66: comparação directa das classes de resistência
#     Convencional (fck <= 50), HPC (50 < fck <= 100), UHPC (fck > 100),
#     atribuídas só pelo fck do par, para ci e ci_t.
# (2) complementar: comparação na mesma resistência, família + fck.
#     Formato principal fixado ANTES da rodada (ci > 0): curva de potência,
#     log(ci) ~ família + log(fck), vi_log = vi / ci^2 (método delta).
#     Sensibilidade: reta (ci ~ família + fck) e curva log (ci ~ família + log fck).
#
# Correr da raiz do repo, depois de preparar_dados.py:
#   Rscript metanalise/metarregressao_resistencia_F66.R
# ================================================================
suppressPackageStartupMessages({library(metafor); library(dplyr)})
source("metanalise/funcoes_modelo.R")
out_dir <- "metanalise/resultados"
d <- read.csv("metanalise/dados_metanalise.csv", encoding = "UTF-8", stringsAsFactors = FALSE)
d$estudo <- factor(d$estudo); d$obs_id <- factor(d$obs_id); d$yi <- d$ci
d <- prepara_base(d)
princ <- subset(d, estrato == "principal" & sem_bruto == 0)   # A7 + F9

m0 <- ajusta(princ)                                            # conferência com a F65
cat(sprintf("Conferencia F65: %.2f [%.2f-%.2f] k=%d (esperado 10,54 [9,87-11,20] k=1113)\n",
            m0$b[1], m0$ci.lb, m0$ci.ub, m0$k))

# ---------------- (1) classes de resistência ----------------
princ$classe_res <- factor(ifelse(princ$fck <= 50, "Convencional",
                           ifelse(princ$fck <= 100, "HPC", "UHPC")),
                           levels = c("Convencional", "HPC", "UHPC"))
out <- list()
for (y in c("ci", "ci_t")) {
  dd <- princ; dd$yi <- dd[[y]]
  ms <- ajusta(dd, yi = y, mods = "classe_res - 1")
  mc <- ajusta(dd, yi = y, mods = "classe_res")
  dh <- dd; dh$classe_res <- relevel(dh$classe_res, ref = "HPC")
  mh <- ajusta(dh, yi = y, mods = "classe_res")
  for (i in 1:3) {
    lv <- levels(dd$classe_res)[i]
    out[[length(out) + 1]] <- data.frame(desfecho = y, termo = paste("media", lv),
      k = sum(dd$classe_res == lv), estudos = length(unique(dd$estudo[dd$classe_res == lv])),
      est = ms$b[i], ic95_inf = ms$ci.lb[i], ic95_sup = ms$ci.ub[i], p = ms$pval[i])
  }
  for (i in 2:3) out[[length(out) + 1]] <- data.frame(desfecho = y,
      termo = paste(levels(dd$classe_res)[i], "- Convencional"), k = mc$k,
      estudos = length(unique(dd$estudo)), est = mc$b[i], ic95_inf = mc$ci.lb[i],
      ic95_sup = mc$ci.ub[i], p = mc$pval[i])
  j <- which(rownames(mh$b) == "classe_resUHPC")
  out[[length(out) + 1]] <- data.frame(desfecho = y, termo = "UHPC - HPC", k = mh$k,
      estudos = length(unique(dd$estudo)), est = mh$b[j], ic95_inf = mh$ci.lb[j],
      ic95_sup = mh$ci.ub[j], p = mh$pval[j])
  out[[length(out) + 1]] <- data.frame(desfecho = y, termo = "QM classe_res", k = mc$k,
      estudos = length(unique(dd$estudo)), est = mc$QM, ic95_inf = NA, ic95_sup = NA, p = mc$QMp)
}
write.csv(do.call(rbind, out), file.path(out_dir, "f66_classes_resistencia.csv"), row.names = FALSE)

# ---------------- (2) mesma resistência ----------------
princ$familia <- relevel(factor(princ$familia), ref = "opc")
dC <- princ
dC$vi_ci <- monta_vi(dC)
dC$lci <- log(dC$ci); dC$vlog <- dC$vi_ci / dC$ci^2; dC$lfck <- log(dC$fck)
mC <- rma.mv(lci, vlog, mods = ~ familia + lfck, random = ~ 1 | estudo / obs_id,
             data = dC, method = "REML", sparse = TRUE)
mA <- ajusta(princ, mods = "familia + fck")
dB <- princ; dB$lfck <- log(dB$fck); mB <- ajusta(dB, mods = "familia + lfck")
o2 <- list()
for (nm in c("potencia_principal", "reta_sensibilidade", "curva_log_sensibilidade")) {
  m <- switch(nm, potencia_principal = mC, reta_sensibilidade = mA, curva_log_sensibilidade = mB)
  for (i in seq_len(nrow(m$b))) o2[[length(o2) + 1]] <- data.frame(modelo = nm,
      escala = ifelse(nm == "potencia_principal", "log(ci)", "ci"), termo = rownames(m$b)[i],
      k = m$k, est = m$b[i, 1], ic95_inf = m$ci.lb[i], ic95_sup = m$ci.ub[i], p = m$pval[i])
}
r2 <- do.call(rbind, o2)
u <- r2$modelo == "potencia_principal" & r2$termo == "familiauhpc"
r2$pct <- NA; r2$pct_inf <- NA; r2$pct_sup <- NA
pot <- r2$modelo == "potencia_principal" & grepl("^familia", r2$termo)
r2$pct[pot] <- 100 * (exp(r2$est[pot]) - 1)
r2$pct_inf[pot] <- 100 * (exp(r2$ic95_inf[pot]) - 1)
r2$pct_sup[pot] <- 100 * (exp(r2$ic95_sup[pot]) - 1)
write.csv(r2, file.path(out_dir, "f66_mesma_resistencia.csv"), row.names = FALSE)
cat(sprintf("UHPC vs opc, mesma fck (potencia): %+.1f%% [%+.1f%%; %+.1f%%] p=%.3f\n",
            r2$pct[u], r2$pct_inf[u], r2$pct_sup[u], r2$p[u]))
