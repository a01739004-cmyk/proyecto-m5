"""Sincronía entre vecinas y asimetría ante la terminal, diésel y premium (según la spec y datos/ADENDA.md).

Uso: python analisis/01_analisis.py
Salidas: analisis/resultados/*.csv y sitio/figuras/*.png
"""

import warnings
from pathlib import Path

# Un par sin cambios en un periodo da sincronía vacía (NaN); es esperado y se excluye del promedio
warnings.filterwarnings("ignore", message="Mean of empty slice")

import matplotlib.pyplot as plt

plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#667085",
                     "axes.labelcolor": "#334155", "xtick.color": "#334155", "ytick.color": "#334155",
                     "text.color": "#0B1F33", "font.size": 11})
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
RES = RAIZ / "analisis" / "resultados"
FIG = RAIZ / "sitio" / "figuras"
RES.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

UMBRAL_CAMBIO = 0.10  # pesos: cambio diario mínimo
UMBRAL_TAR = 0.20  # pesos: choque semanal mínimo en la terminal
VECINAS_KM, LEJANAS_KM = 2, 5
MUNICIPIO = "Puebla"
# Reglas de datos/ADENDA.md (30 nov; si contradice a datos/README.md, vale la adenda)
CORTE = pd.Timestamp("2025-03-01")  # acuerdo de la regular a < 24 pesos y terminal casi fija desde aquí
MAX_DIAS_HUECO = 2  # un cambio cuenta solo si la observación anterior es de hace 2 días o menos (fecha conocida)
MISMA_ESTACION_KM = 0.05  # pares a menos de 50 m pueden ser la misma estación con dos permisos: se excluyen
PERIODOS = {"completo": (None, None), "antes": (None, CORTE), "despues": (CORTE, None)}

PRODUCTOS = {
    "Diésel": (RAIZ / "datos_diesel/precios_diarios_puebla_diesel.csv",
               RAIZ / "datos_diesel/precio_tar_puebla_diesel_2024_2026.csv", "Diesel"),
    "Premium": (RAIZ / "datos/precios_diarios_puebla_premium.csv",
                RAIZ / "datos/precio_tar_puebla_2024_2026.csv", "Premium"),
}

estaciones = pd.read_csv(RAIZ / "datos/estaciones_puebla.csv")


def cargar_precios(ruta):
    """Lee precios y quita los que están a más de 5 pesos de la mediana de su estación."""
    p = pd.read_csv(ruta, parse_dates=["fecha"]).sort_values(["permiso", "fecha"])
    mediana = p.groupby("permiso").precio.transform("median")
    return p[(p.precio - mediana).abs() <= 5]


def distancia_km(lat1, lon1, lat2, lon2):
    """Distancia en línea recta (haversine) en km."""
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    return 6371 * 2 * np.arcsin(np.sqrt(a))


def fraccion_acompanada(cambios_a, cambios_b):
    """Fracción de cambios de A que B acompaña en la misma dirección el mismo día o ±1."""
    if not cambios_a:
        return np.nan
    hits = sum(any((f + pd.Timedelta(days=d), s) in cambios_b for d in (-1, 0, 1)) for f, s in cambios_a)
    return hits / len(cambios_a)


filas_sinc, filas_asim, series_ctx, filas_datos = [], [], {}, []

for producto, (ruta_precios, ruta_tar, nombre_tar) in PRODUCTOS.items():
    precios = cargar_precios(ruta_precios)

    # --- Resumen de los datos (cifras de la página) ---
    n_crudo = len(pd.read_csv(ruta_precios, usecols=["permiso"]))
    dif_estado = precios.groupby("permiso").precio.diff().abs()
    dias_estado = precios.groupby("permiso").fecha.diff().dt.days
    es_cambio = dif_estado >= UMBRAL_CAMBIO
    filas_datos.append({"producto": producto, "estaciones": precios.permiso.nunique(),
                        "municipios": estaciones[estaciones.permiso.isin(precios.permiso)].municipio.nunique(),
                        "observaciones": len(precios), "atipicos_quitados": n_crudo - len(precios),
                        "cambios_10c": int((es_cambio & (dias_estado <= MAX_DIAS_HUECO)).sum()),
                        "cambios_tras_hueco": int((es_cambio & (dias_estado > MAX_DIAS_HUECO)).sum()),
                        "fecha_min": precios.fecha.min().date(), "fecha_max": precios.fecha.max().date()})

    # --- Sincronía (municipio de Puebla, estaciones con coordenadas) ---
    est = estaciones[(estaciones.municipio == MUNICIPIO) & estaciones.latitud.notna()]
    p = precios[precios.permiso.isin(est.permiso)].copy()
    p["dif"] = p.groupby("permiso").precio.diff()
    p["dias"] = p.groupby("permiso").fecha.diff().dt.days
    p = p[(p.dif.abs() >= UMBRAL_CAMBIO) & (p.dias <= MAX_DIAS_HUECO)]
    cambios = {k: set(zip(g.fecha, np.sign(g.dif))) for k, g in p.groupby("permiso")}

    def en_periodo(conj, ini, fin):
        """Cambios de una estación dentro de [ini, fin)."""
        return {(f, s) for f, s in conj if (ini is None or f >= ini) and (fin is None or f < fin)}
    est = est[est.permiso.isin(cambios)].reset_index(drop=True)

    for i in range(len(est)):
        for j in range(i + 1, len(est)):
            a, b = est.iloc[i], est.iloc[j]
            d = distancia_km(a.latitud, a.longitud, b.latitud, b.longitud)
            if VECINAS_KM < d <= LEJANAS_KM or d < MISMA_ESTACION_KM:
                continue
            ca, cb = cambios[a.permiso], cambios[b.permiso]
            for periodo, (ini, fin) in PERIODOS.items():
                # B se busca en todos sus cambios para no perder coincidencias de ±1 día en el corte
                s = np.nanmean([fraccion_acompanada(en_periodo(ca, ini, fin), cb),
                                fraccion_acompanada(en_periodo(cb, ini, fin), ca)])
                filas_sinc.append({"producto": producto, "periodo": periodo,
                                   "tipo": "Vecinas" if d <= VECINAS_KM else "Lejanas", "distancia_km": d,
                                   "mismo_dueno": a.razon_social == b.razon_social, "sincronia": s})

    # --- Asimetría (todo el estado) ---
    tar = pd.read_csv(ruta_tar, parse_dates=["fecha"])
    tar = tar[tar.producto == nombre_tar].set_index("fecha").precio_tar
    publico = precios.groupby("fecha").precio.mean()
    series_ctx[producto] = (publico, tar)

    tar_sem = tar.resample("W").last()
    pub_sem = publico.resample("W").mean()
    choque = tar_sem.diff()
    for fecha, c in choque[choque.abs() >= UMBRAL_TAR].items():
        k0 = pub_sem.index.get_loc(fecha)
        if k0 < 1 or k0 + 4 >= len(pub_sem):
            continue
        base = pub_sem.iloc[k0 - 1]
        for k in range(5):
            filas_asim.append({"producto": producto, "tipo": "Subida" if c > 0 else "Bajada",
                               "periodo": "antes" if fecha < CORTE else "despues",
                               "fecha_choque": fecha, "semana": k,
                               "traslado": (pub_sem.iloc[k0 + k] - base) / c})

sinc = pd.DataFrame(filas_sinc)
asim = pd.DataFrame(filas_asim)
sinc.to_csv(RES / "sincronia_pares.csv", index=False)
asim.to_csv(RES / "asimetria_eventos.csv", index=False)

# count = pares con sincronía definida (al menos una de las dos estaciones cambió en el periodo)
resumen_sinc = pd.concat([
    sinc.groupby(["producto", "periodo", "tipo"]).sincronia.agg(["mean", "count"]).assign(muestra="todos"),
    sinc[~sinc.mismo_dueno].groupby(["producto", "periodo", "tipo"]).sincronia.agg(["mean", "count"]).assign(muestra="sin_mismo_dueno"),
]).reset_index()
resumen_asim = asim.groupby(["producto", "tipo", "semana"]).traslado.agg(["mean", "count"]).reset_index()
resumen_asim_periodo = asim.groupby(["producto", "periodo", "tipo", "semana"]).traslado.agg(["mean", "count"]).reset_index()
resumen_asim_periodo.to_csv(RES / "resumen_asimetria_periodo.csv", index=False)
resumen_sinc.to_csv(RES / "resumen_sincronia.csv", index=False)
pd.DataFrame(filas_datos).to_csv(RES / "resumen_datos.csv", index=False)
resumen_asim.to_csv(RES / "resumen_asimetria.csv", index=False)
print(resumen_sinc.round(3).to_string(index=False))
print(resumen_asim.round(3).to_string(index=False))

# --- Figura 1: contexto ---
fig, ejes = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
for ax, (producto, (publico, tar)) in zip(ejes, series_ctx.items()):
    ax.plot(publico.index, publico, color="#1f2d3d", label="Precio promedio al público")
    ax.plot(tar.index, tar, color="#95a5a6", label="Precio en terminal (TAR Puebla)")
    ax.axvline(CORTE, color="#c0392b", lw=0.8, ls=":")
    ax.set_title(producto)
    ax.set_ylabel("Pesos por litro")
ejes[0].text(CORTE, ejes[0].get_ylim()[0], " marzo de 2025", color="#c0392b", fontsize=9, va="bottom")
ejes[0].legend(frameon=False)
fig.suptitle("Cuando la terminal baja, el precio al público casi no la sigue")
fig.tight_layout()
fig.savefig(FIG / "contexto_precio_vs_tar.png", dpi=150)

# --- Figura 2: sincronía ---
fig, ax = plt.subplots(figsize=(7, 4.5))
tabla = resumen_sinc[(resumen_sinc.muestra == "todos") & (resumen_sinc.periodo == "completo")].pivot(index="producto", columns="tipo", values="mean")
tabla[["Vecinas", "Lejanas"]].plot.bar(ax=ax, rot=0, color=["#c0392b", "#95a5a6"])
ax.set_ylabel("Fracción de cambios acompañados (0 a 1)")
ax.set_xlabel("")
for barras in ax.containers:  # cifra encima de cada barra, en porcentaje
    ax.bar_label(barras, labels=[f"{v:.1%}" for v in barras.datavalues], padding=2)
ax.set_title("Las vecinas cambian juntas apenas un poco más que las lejanas\n"
             "Puebla capital: vecinas ≤ 2 km, lejanas > 5 km", fontsize=11)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(FIG / "sincronia_vecinas_vs_lejanas.png", dpi=150)

# --- Figura 3: asimetría ---
fig, ejes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, producto in zip(ejes, PRODUCTOS):
    for tipo, color in (("Subida", "#c0392b"), ("Bajada", "#2980b9")):
        r = resumen_asim[(resumen_asim.producto == producto) & (resumen_asim.tipo == tipo)]
        ax.plot(r.semana, r["mean"], marker="o", color=color, label=f"{tipo}s de la terminal")
    ax.axhline(1, color="gray", lw=0.8, ls="--")
    ax.set_title(producto)
    ax.set_xlabel("Semanas después del choque")
    ax.set_xticks(range(5))
ejes[0].set_ylabel("Fracción del choque trasladada al público")
ejes[0].legend(frameon=False)
fig.suptitle("Las subidas de la terminal llegan al público; las bajadas casi no")
fig.tight_layout()
fig.savefig(FIG / "asimetria_subidas_bajadas.png", dpi=150)

# --- Figura 4 (presentación): mapa de estaciones y pares vecinos en Puebla capital ---
est = estaciones[(estaciones.municipio == MUNICIPIO) & estaciones.latitud.notna()]
vec = sinc[(sinc.tipo == "Vecinas") & (sinc.producto == "Premium") & (sinc.periodo == "completo")]
fig, ax = plt.subplots(figsize=(6.5, 6.5))
lat, lon = est.latitud.values, est.longitud.values
for i in range(len(est)):
    d = distancia_km(lat[i], lon[i], lat, lon)
    for j in np.where((d <= VECINAS_KM) & (np.arange(len(est)) > i))[0]:
        ax.plot([lon[i], lon[j]], [lat[i], lat[j]], color="#c0392b", lw=0.4, alpha=0.35)
ax.scatter(lon, lat, s=14, color="#1f2d3d", zorder=3)
ax.set_xlabel("Longitud (grados)")
ax.set_ylabel("Latitud (grados)")
ax.set_title(f"{len(est)} gasolineras en Puebla capital; líneas = pares a 2 km o menos")
# Zoom a la mancha urbana: una estación con coordenadas fuera de la ciudad (probable error) queda fuera del encuadre
ax.set_xlim(np.percentile(lon, 1) - 0.01, np.percentile(lon, 99) + 0.01)
ax.set_ylim(np.percentile(lat, 1) - 0.01, np.percentile(lat, 99) + 0.01)
ax.set_aspect(1 / np.cos(np.radians(np.median(lat))))
fig.tight_layout()
fig.savefig(FIG / "mapa_estaciones_puebla.png", dpi=150)
print("pares vecinos premium:", len(vec))
