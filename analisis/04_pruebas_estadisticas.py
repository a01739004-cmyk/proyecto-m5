"""¿Las diferencias pueden ser azar? Prueba de permutación (sincronía) y bootstrap (asimetría).

Responde a la revisión cruzada de la spec: "no se sabe si la diferencia es real o es azar".
Usa las salidas de analisis/01_analisis.py (correr ese primero).

Uso: python analisis/04_pruebas_estadisticas.py
Salidas: analisis/resultados/prueba_permutacion_sincronia.csv y analisis/resultados/bootstrap_asimetria.csv
"""

from pathlib import Path

import numpy as np
import pandas as pd

RES = Path(__file__).resolve().parent / "resultados"
SEMILLA = 20261205
REPETICIONES = 10_000
SEMANA = 2  # la métrica de la spec: traslado a las 2 semanas

rng = np.random.default_rng(SEMILLA)

# --- Sincronía: prueba de permutación ---
# H0: la etiqueta vecina/lejana no tiene relación con la sincronía. Se revuelven las etiquetas entre
# pares y se cuenta qué tan seguido la diferencia revuelta es igual o mayor que la observada (una cola).
pares = pd.read_csv(RES / "sincronia_pares.csv").dropna(subset=["sincronia"])
filas = []
for (producto, periodo), g in pares.groupby(["producto", "periodo"]):
    s = g.sincronia.to_numpy()
    vecina = (g.tipo == "Vecinas").to_numpy()
    observada = s[vecina].mean() - s[~vecina].mean()
    revueltas = np.empty(REPETICIONES)
    for r in range(REPETICIONES):
        v = rng.permutation(vecina)
        revueltas[r] = s[v].mean() - s[~v].mean()
    filas.append({"producto": producto, "periodo": periodo, "pares_vecinas": int(vecina.sum()),
                  "pares_lejanas": int((~vecina).sum()), "diferencia_puntos": 100 * observada,
                  "p_valor": (np.sum(revueltas >= observada) + 1) / (REPETICIONES + 1)})
perm = pd.DataFrame(filas)
perm.to_csv(RES / "prueba_permutacion_sincronia.csv", index=False)
print(perm.round(4).to_string(index=False))

# --- Asimetría: bootstrap de eventos ---
# Se remuestrean con reemplazo los choques de subida y de bajada y se recalcula
# (traslado medio tras subidas) − (traslado medio tras bajadas) a la semana 2. IC de 95 % por percentiles.
eventos = pd.read_csv(RES / "asimetria_eventos.csv")
eventos = eventos[eventos.semana == SEMANA]
filas = []
for producto, g in eventos.groupby("producto"):
    sub = g[g.tipo == "Subida"].traslado.to_numpy()
    baj = g[g.tipo == "Bajada"].traslado.to_numpy()
    difs = np.array([rng.choice(sub, sub.size).mean() - rng.choice(baj, baj.size).mean()
                     for _ in range(REPETICIONES)])
    filas.append({"producto": producto, "semana": SEMANA, "subidas": sub.size, "bajadas": baj.size,
                  "diferencia_puntos": 100 * (sub.mean() - baj.mean()),
                  "ic95_inf_puntos": 100 * np.percentile(difs, 2.5),
                  "ic95_sup_puntos": 100 * np.percentile(difs, 97.5)})
boot = pd.DataFrame(filas)
boot.to_csv(RES / "bootstrap_asimetria.csv", index=False)
print(boot.round(1).to_string(index=False))
