# ================================================================
# F72 (Kiê, 2026-11-29) — sensibilidades do ci_t prometidas no Método
# (vida média por família, só modelos, só normas; F33).
# Acrescenta análise; NÃO altera os números congelados da F65.
#   Rscript metanalise/sensibilidade_cit_F72.R   (da raiz do repo)
# Saída: metanalise/resultados/f72_sensibilidade_cit.csv
# ================================================================
suppressPackageStartupMessages({library(metafor); library(dplyr)})
source("metanalise/funcoes_modelo.R")
d <- read.csv("metanalise/dados_metanalise.csv", encoding = "UTF-8", stringsAsFactors = FALSE)
d$estudo <- factor(d$estudo); d$obs_id <- factor(d$obs_id)
d <- prepara_base(d)
princ <- subset(d, estrato == "principal" & sem_bruto == 0)   # A7 + F9
princ$classe_res <- factor(ifelse(princ$fck <= 50, "Convencional",
                           ifelse(princ$fck <= 100, "HPC", "UHPC")),
                           levels = c("Convencional", "HPC", "UHPC"))
cen <- c(cit = "vida_util", citf = "vida_fam", citm = "vida_fam_modelo", citn = "vida_fam_norma")
rot <- c(cit = "hierarquia (principal)", citf = "vida media por familia (valores dos estudos)",
         citm = "so vidas de modelos de durabilidade dos estudos", citn = "so vidas de norma")
out <- list()
for (k in names(cen)) {
  v <- princ[[cen[[k]]]]
  dd <- princ; dd$yi <- ifelse(!is.na(v) & v > 0, dd$ci / v, NA); dd <- droplevels(subset(dd, !is.na(yi)))
  m <- ajusta(dd); p <- predict(m)
  out[[length(out)+1]] <- data.frame(cenario = k, descricao = rot[[k]], termo = "global", k = m$k,
    estudos = length(unique(dd$estudo)), vida_media = mean(dd[[cen[[k]]]]), est = m$b[1],
    ic95_inf = m$ci.lb, ic95_sup = m$ci.ub, p = NA, i2 = i2_multinivel(m))
  ms <- ajusta(dd, mods = "classe_res - 1"); mc <- ajusta(dd, mods = "classe_res")
  dh <- dd; dh$classe_res <- relevel(dh$classe_res, ref = "HPC"); mh <- ajusta(dh, mods = "classe_res")
  for (i in 1:3) { lv <- levels(dd$classe_res)[i]; s <- dd$classe_res == lv
    out[[length(out)+1]] <- data.frame(cenario = k, descricao = rot[[k]], termo = paste("media", lv),
      k = sum(s), estudos = length(unique(dd$estudo[s])), vida_media = mean(dd[[cen[[k]]]][s]),
      est = ms$b[i], ic95_inf = ms$ci.lb[i], ic95_sup = ms$ci.ub[i], p = ms$pval[i], i2 = NA) }
  for (i in 2:3) out[[length(out)+1]] <- data.frame(cenario = k, descricao = rot[[k]],
      termo = paste(levels(dd$classe_res)[i], "- Convencional"), k = mc$k, estudos = length(unique(dd$estudo)),
      vida_media = NA, est = mc$b[i], ic95_inf = mc$ci.lb[i], ic95_sup = mc$ci.ub[i], p = mc$pval[i], i2 = NA)
  j <- which(rownames(mh$b) == "classe_resUHPC")
  out[[length(out)+1]] <- data.frame(cenario = k, descricao = rot[[k]], termo = "UHPC - HPC", k = mh$k,
      estudos = length(unique(dd$estudo)), vida_media = NA, est = mh$b[j], ic95_inf = mh$ci.lb[j],
      ic95_sup = mh$ci.ub[j], p = mh$pval[j], i2 = NA)
  message(k, " ok")
}
r <- do.call(rbind, out)
write.csv(r, "metanalise/resultados/f72_sensibilidade_cit.csv", row.names = FALSE)
print(r, digits = 4)
