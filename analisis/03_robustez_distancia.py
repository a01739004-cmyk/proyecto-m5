"""Prueba de robustez: sincronía de vecinas con umbrales de 500 m, 1 km y 2 km contra lejanas (> 5 km).

No está en la spec original; es una prueba extra que se pidió para la defensa.
Usa los pares que calcula analisis/01_analisis.py (correr ese primero).

Uso: python analisis/03_robustez_distancia.py
Salida: analisis/resultados/robustez_distancia.csv
"""

from pathlib import Path

import pandas as pd

RES = Path(__file__).resolve().parent / "resultados"
UMBRALES_KM = [0.5, 1, 2]

pares = pd.read_csv(RES / "sincronia_pares.csv")
pares = pares[pares.periodo == "completo"]
filas = []
for producto, g in pares.groupby("producto"):
    lejanas = g[g.tipo == "Lejanas"]
    for umbral in UMBRALES_KM:
        vecinas = g[g.distancia_km <= umbral]
        filas.append({"producto": producto, "umbral_km": umbral,
                      "pares_vecinas": len(vecinas), "sincronia_vecinas": vecinas.sincronia.mean(),
                      "pares_lejanas": len(lejanas), "sincronia_lejanas": lejanas.sincronia.mean(),
                      "diferencia_puntos": 100 * (vecinas.sincronia.mean() - lejanas.sincronia.mean())})

tabla = pd.DataFrame(filas)
tabla.to_csv(RES / "robustez_distancia.csv", index=False)
print(tabla.round(3).to_string(index=False))
