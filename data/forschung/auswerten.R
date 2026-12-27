# Vorlage: Reihe laden, Trend rechnen, Bild speichern. Daten: alpenexperte.de, CC BY 4.0.
# Kommt ohne Zusatzpakete aus.
basis <- "https://alpenexperte.de/data/reihen/"   # oder der Ordner aus dem ZIP, zum Beispiel "daten/"
reihe <- "regenanteil-winter"; zeit <- "winter"; wert <- "regenanteil_dez_maerz_prozent"

d <- read.csv(paste0(basis, reihe, ".csv"), fileEncoding = "UTF-8")
d <- d[!is.na(d[[wert]]), ]
d$jahr <- as.integer(substr(as.character(d[[zeit]]), 1, 4))   # "1956/57" -> 1956

# Theil-Sen: Median aller Steigungen zwischen je zwei Jahren. Kendall: Ist der Trend mehr als Zufall?
paare <- combn(nrow(d), 2)
steigung <- median((d[[wert]][paare[2, ]] - d[[wert]][paare[1, ]]) / (d$jahr[paare[2, ]] - d$jahr[paare[1, ]]))
test <- suppressWarnings(cor.test(d$jahr, d[[wert]], method = "kendall"))
cat(sprintf("%s: n = %d, %+.2f je Jahrzehnt, p = %.4f\n", reihe, nrow(d), steigung * 10, test$p.value))
# Achtung: Der p-Wert setzt voraus, dass die Jahre voneinander unabhaengig sind.

png(paste0(reihe, ".png"), width = 1600, height = 900, res = 200)
plot(d$jahr, d[[wert]], pch = 19, xlab = "Jahr", ylab = wert)
abline(a = median(d[[wert]] - steigung * d$jahr), b = steigung)
invisible(dev.off())
