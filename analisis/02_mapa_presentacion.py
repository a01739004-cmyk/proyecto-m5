"""Exporta las estaciones de Puebla (estado) y los pares de vecinas de la capital para el mapa
interactivo de la presentación.

Uso: python analisis/02_mapa_presentacion.py
Salida: sitio/presentacion/estaciones.js
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
VECINAS_KM = 2  # mismo umbral que la spec y analisis/01_analisis.py


def distancia_km(lat1, lon1, lat2, lon2):
    """Distancia en línea recta (haversine) en km; igual que en 01_analisis.py."""
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    return 6371 * 2 * np.arcsin(np.sqrt(a))


est = pd.read_csv(RAIZ / "datos/estaciones_puebla.csv").dropna(subset=["latitud", "longitud"])
con_diesel = set(pd.read_csv(RAIZ / "datos_diesel/precios_diarios_puebla_diesel.csv", usecols=["permiso"]).permiso)

puntos = [
    {"lat": round(r.latitud, 5), "lon": round(r.longitud, 5), "mun": r.municipio,
     "op": r.razon_social, "diesel": r.permiso in con_diesel, "capital": r.municipio == "Puebla"}
    for r in est.itertuples()
]

# Pares de vecinas (≤ 2 km) dentro de Puebla capital
cap = est[est.municipio == "Puebla"]
lat, lon = cap.latitud.values, cap.longitud.values
lineas = []
for i in range(len(cap)):
    d = distancia_km(lat[i], lon[i], lat, lon)
    for j in np.where((d <= VECINAS_KM) & (np.arange(len(cap)) > i))[0]:
        lineas.append([[round(lat[i], 5), round(lon[i], 5)], [round(lat[j], 5), round(lon[j], 5)]])

salida = RAIZ / "sitio/presentacion/estaciones.js"
salida.write_text("const ESTACIONES = " + json.dumps(puntos, ensure_ascii=False) + ";\n"
                  "const PARES_VECINAS = " + json.dumps(lineas) + ";\n", encoding="utf-8")
print(f"{len(puntos)} estaciones con coordenadas, {int(cap.shape[0])} en la capital, {len(lineas)} pares de vecinas")
