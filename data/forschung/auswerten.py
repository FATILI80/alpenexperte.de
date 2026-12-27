#!/usr/bin/env python3
"""Vorlage: Reihe laden, Trend rechnen, Bild speichern. Daten: alpenexperte.de, CC BY 4.0.
Braucht: pip install pandas scipy matplotlib"""
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

BASIS = "https://alpenexperte.de/data/reihen/"      # oder der Ordner aus dem ZIP, zum Beispiel "daten/"
REIHE, ZEIT, WERT = "regenanteil-winter", "winter", "regenanteil_dez_maerz_prozent"

d = pd.read_csv(f"{BASIS}{REIHE}.csv").dropna(subset=[WERT])
d["jahr"] = d[ZEIT].astype(str).str[:4].astype(int)  # "1956/57" -> 1956

# Theil-Sen: robuste Steigung mit 95-%-Bereich. Kendall: Ist der Trend mehr als Zufall?
s = stats.theilslopes(d[WERT], d["jahr"], 0.95)
tau, p = stats.kendalltau(d["jahr"], d[WERT])
print(f"{REIHE}: n = {len(d)}, {s[0]*10:+.2f} je Jahrzehnt (95 %: {s[2]*10:+.2f} bis {s[3]*10:+.2f}), p = {p:.4f}")
# Achtung: Der p-Wert setzt voraus, dass die Jahre voneinander unabhängig sind.

plt.plot(d["jahr"], d[WERT], "o")
plt.plot(d["jahr"], s[1] + s[0] * d["jahr"])
plt.xlabel("Jahr"); plt.ylabel(WERT)
plt.figtext(0.01, 0.01, "Daten: alpenexperte.de, CC BY 4.0, und Ursprungsquelle", fontsize=7)
plt.savefig(f"{REIHE}.png", dpi=200)
