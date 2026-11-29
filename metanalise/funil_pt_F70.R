# Funil do estrato principal com rótulos em português, para a dissertação (5.1.4).
# Mesmo modelo e mesmo gráfico da figura funil_principal.png do v5; só muda o texto.
suppressPackageStartupMessages({library(metafor); library(dplyr)})
source("metanalise/funcoes_modelo.R")
d <- read.csv("metanalise/dados_metanalise.csv", encoding = "UTF-8", stringsAsFactors = FALSE)
d$estudo <- factor(d$estudo); d$obs_id <- factor(d$obs_id); d$yi <- d$ci
d <- prepara_base(d)
princ <- subset(d, estrato == "principal" & sem_bruto == 0)
m <- ajusta(princ)
cat(sprintf("Conferencia: %.2f [%.2f-%.2f] k=%d\n", m$b[1], m$ci.lb, m$ci.ub, m$k))
options(OutDec = ",")
png("metanalise/resultados/figuras/funil_principal_pt.png", width = 1600, height = 1200, res = 200, type = "cairo")
funnel(m, xlab = expression("ci (kg CO"[2]*"eq/(m"^3*"·MPa))"), ylab = "Erro-padr\u00e3o")
dev.off()
