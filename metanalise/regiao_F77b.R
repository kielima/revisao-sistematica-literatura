# F77-b (Kie 07/12/2026): mesma analise da F69 com reciclado = definicao ampla (reciclado_amplo).
# ================================================================
# F69 (Kiê, 2026-11-28) — análise por região geográfica
# Região = continente do país do autor de correspondência (F15), aproximação da matriz
# energética local (não é o local de produção do concreto). Acrescenta análise; NÃO altera
# os números congelados da F65. Correr da raiz do repo:
#   python3 metanalise/regiao_F69.py && Rscript metanalise/regiao_F69.R
# ================================================================
suppressPackageStartupMessages({library(metafor); library(dplyr)})
source("metanalise/funcoes_modelo.R")
out_dir <- "metanalise/resultados"
d <- read.csv("metanalise/dados_metanalise.csv", encoding = "UTF-8", stringsAsFactors = FALSE)
rg <- read.csv("metanalise/f69_regiao.csv", stringsAsFactors = FALSE)
cmp <- read.csv("metanalise/f67_campos_composicao.csv", stringsAsFactors = FALSE)
d <- merge(d, rg[, c("estudo", "continente")], by = "estudo")
d <- merge(d, cmp[, c("obs_id", "familia_res", "ligante", "reciclado_amplo")], by = "obs_id")
names(d)[names(d) == "reciclado_amplo"] <- "reciclado"
d$estudo <- factor(d$estudo); d$obs_id <- factor(d$obs_id); d$yi <- d$ci
d <- prepara_base(d)
princ <- subset(d, estrato == "principal" & sem_bruto == 0)
stopifnot(nrow(princ) == 1113)
m0 <- ajusta(princ)
cat(sprintf("Conferencia F65: %.2f [%.2f-%.2f] k=%d\n", m0$b[1], m0$ci.lb, m0$ci.ub, m0$k))
ordem <- names(sort(table(princ$continente), decreasing = TRUE))
princ$continente <- factor(princ$continente, levels = ordem)
princ$familia_res <- factor(princ$familia_res, levels = c("Convencional", "HPC", "UHPC"))
princ$ligante <- factor(princ$ligante, levels = c("portland", "portland_adicoes", "alcali_ativado", "alternativo"))
princ$reciclado <- factor(princ$reciclado, levels = c("nao", "sim"))
out <- list()
for (y in c("ci", "ci_t")) {
  dd <- princ; dd$yi <- dd[[y]]
  ms <- ajusta(dd, yi = y, mods = "continente - 1")
  mc <- ajusta(dd, yi = y, mods = "continente")
  ma <- ajusta(dd, yi = y, mods = "continente + familia_res + ligante + reciclado")
  ja <- grep("^continente", rownames(ma$b))
  qa <- anova(ma, btt = ja)
  for (i in seq_along(levels(dd$continente))) {
    lv <- levels(dd$continente)[i]
    out[[length(out) + 1]] <- data.frame(desfecho = y, termo = paste("media", lv),
      k = sum(dd$continente == lv), estudos = length(unique(dd$estudo[dd$continente == lv])),
      est = ms$b[i], ic95_inf = ms$ci.lb[i], ic95_sup = ms$ci.ub[i], p = ms$pval[i])
  }
  out[[length(out) + 1]] <- data.frame(desfecho = y, termo = "QM continente (sozinho)", k = mc$k,
    estudos = length(unique(dd$estudo)), est = mc$QM, ic95_inf = mc$QMdf[1], ic95_sup = NA, p = mc$QMp)
  out[[length(out) + 1]] <- data.frame(desfecho = y, termo = "QM continente (com familia+ligante+reciclado)",
    k = ma$k, estudos = length(unique(dd$estudo)), est = qa$QM, ic95_inf = qa$QMdf[1], ic95_sup = NA, p = qa$QMp)
  for (j in ja) out[[length(out) + 1]] <- data.frame(desfecho = y,
    termo = paste("ajustado", rownames(ma$b)[j], "vs", levels(dd$continente)[1]), k = ma$k,
    estudos = length(unique(dd$estudo)), est = ma$b[j], ic95_inf = ma$ci.lb[j], ic95_sup = ma$ci.ub[j], p = ma$pval[j])
}
res <- do.call(rbind, out)
write.csv(res, file.path(out_dir, "f77b_regiao_continente.csv"), row.names = FALSE)
print(res, digits = 4)
