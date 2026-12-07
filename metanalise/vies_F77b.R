# F77-b (Kie 07/12/2026): mesma analise da F71 com reciclado = definicao ampla (reciclado_amplo).
# ================================================================
# F71 (Kiê, 2026-11-29) — avaliação do viés de publicação válida para estes dados.
# (A) Egger multinível só nos pares com dispersão publicada pelos autores, na escala log(ci):
#     yi = log(ci), vi = variância relativa publicada (método delta), moderador = erro-padrão.
#     Na escala do ci o erro-padrão é ci x CV e cresce com o ci por construção; no log ele é o CV.
#     (Egger et al., 1997, usaram a escala logarítmica.) Nível de significância 0,10 (Método).
# (B) Literatura publicada x cinzenta: moderador periódico vs tese/dissertação/congresso no ci,
#     sozinho e ajustado por família + ligante + reciclado + continente.
# Não altera os números congelados (F65). Correr da raiz do repo:
#   python3 metanalise/regiao_F69.py && python3 metanalise/vies_F71.py && Rscript metanalise/vies_F71.R
# ================================================================
suppressPackageStartupMessages({library(metafor); library(dplyr)})
source("metanalise/funcoes_modelo.R")
out_dir <- "metanalise/resultados"
d <- read.csv("metanalise/dados_metanalise.csv", encoding = "UTF-8", stringsAsFactors = FALSE)
tp <- read.csv("metanalise/f71_tipo_publicacao.csv", stringsAsFactors = FALSE)
rg <- read.csv("metanalise/f69_regiao.csv", stringsAsFactors = FALSE)
cmp <- read.csv("metanalise/f67_campos_composicao.csv", stringsAsFactors = FALSE)
d <- merge(d, tp[, c("estudo", "tipo_pub", "detalhe")], by = "estudo")
d <- merge(d, rg[, c("estudo", "continente")], by = "estudo")
d <- merge(d, cmp[, c("obs_id", "familia_res", "ligante", "reciclado_amplo")], by = "obs_id")
names(d)[names(d) == "reciclado_amplo"] <- "reciclado"
d$estudo <- factor(d$estudo); d$obs_id <- factor(d$obs_id); d$yi <- d$ci
d <- prepara_base(d)
princ <- subset(d, estrato == "principal" & sem_bruto == 0)
stopifnot(nrow(princ) == 1113)
out <- list()
add <- function(...) out[[length(out) + 1]] <<- data.frame(...)

# ---------- (A) Egger em log(ci), só dispersão publicada ----------
a <- subset(princ, !is.na(relvar_pub) & ci > 0)
a$yl <- log(a$ci); a$vl <- pmax(a$relvar_pub, VI_MIN); a$sel <- sqrt(a$vl)
ma0 <- rma.mv(yl, vl, random = ~ 1 | estudo / obs_id, data = a, method = "REML", sparse = TRUE)
ma <- rma.mv(yl, vl, mods = ~ sel, random = ~ 1 | estudo / obs_id, data = a, method = "REML", sparse = TRUE)
add(analise = "A Egger log(ci), dispersao publicada", termo = "media log(ci) -> ci", k = ma0$k,
    estudos = length(unique(a$estudo)), est = exp(ma0$b[1]), ic95_inf = exp(ma0$ci.lb), ic95_sup = exp(ma0$ci.ub), p = ma0$pval)
add(analise = "A Egger log(ci), dispersao publicada", termo = "declive (erro-padrao)", k = ma$k,
    estudos = length(unique(a$estudo)), est = ma$b[2], ic95_inf = ma$ci.lb[2], ic95_sup = ma$ci.ub[2], p = ma$pval[2])
add(analise = "A Egger log(ci), dispersao publicada", termo = "intercepto", k = ma$k,
    estudos = length(unique(a$estudo)), est = ma$b[1], ic95_inf = ma$ci.lb[1], ic95_sup = ma$ci.ub[1], p = ma$pval[1])
add(analise = "A Egger log(ci), dispersao publicada", termo = "faixa do erro-padrao (min/max)", k = ma$k,
    estudos = length(unique(a$estudo)), est = NA, ic95_inf = min(a$sel), ic95_sup = max(a$sel), p = NA)
png(file.path(out_dir, "figuras", "funil_dispersao_publicada_log.png"), width = 1600, height = 1200, res = 200, type = "cairo")
options(OutDec = ",")
funnel(ma0, xlab = "log(ci)", ylab = "Erro-padrão")
dev.off(); options(OutDec = ".")

# ---------- (B) periódico x cinzenta ----------
princ$tipo_pub <- factor(princ$tipo_pub, levels = c("periodico", "cinzenta"))
princ$familia_res <- factor(princ$familia_res, levels = c("Convencional", "HPC", "UHPC"))
princ$ligante <- factor(princ$ligante, levels = c("portland", "portland_adicoes", "alcali_ativado", "alternativo"))
princ$reciclado <- factor(princ$reciclado, levels = c("nao", "sim"))
princ$continente <- factor(princ$continente)
ms <- ajusta(princ, mods = "tipo_pub - 1")
mc <- ajusta(princ, mods = "tipo_pub")
mj <- ajusta(princ, mods = "tipo_pub + familia_res + ligante + reciclado + continente")
for (i in 1:2) { lv <- levels(princ$tipo_pub)[i]
  add(analise = "B periodico x cinzenta", termo = paste("media", lv), k = sum(princ$tipo_pub == lv),
      estudos = length(unique(princ$estudo[princ$tipo_pub == lv])), est = ms$b[i], ic95_inf = ms$ci.lb[i], ic95_sup = ms$ci.ub[i], p = ms$pval[i]) }
add(analise = "B periodico x cinzenta", termo = "cinzenta - periodico (sozinho)", k = mc$k, estudos = length(unique(princ$estudo)),
    est = mc$b[2], ic95_inf = mc$ci.lb[2], ic95_sup = mc$ci.ub[2], p = mc$pval[2])
j <- which(rownames(mj$b) == "tipo_pubcinzenta")
add(analise = "B periodico x cinzenta", termo = "cinzenta - periodico (ajustado familia+ligante+reciclado+continente)", k = mj$k,
    estudos = length(unique(princ$estudo)), est = mj$b[j], ic95_inf = mj$ci.lb[j], ic95_sup = mj$ci.ub[j], p = mj$pval[j])
for (det in c("tese_dissertacao", "congresso")) add(analise = "B periodico x cinzenta", termo = paste("contagem", det),
    k = sum(princ$detalhe == det), estudos = length(unique(princ$estudo[princ$detalhe == det])), est = NA, ic95_inf = NA, ic95_sup = NA, p = NA)
res <- do.call(rbind, out)
write.csv(res, file.path(out_dir, "f77b_vies_publicacao.csv"), row.names = FALSE)
print(res, digits = 4)
