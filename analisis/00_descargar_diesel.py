"""Descarga y filtra los precios de diésel en Puebla (autorizado por el profesor).

Fuente: Comisión Nacional de Energía (CNE), datos abiertos de gasolinas y diésel,
edición de octubre de 2026 (la de septiembre ya no tiene el histórico por estación).

Produce, en datos_diesel/, los mismos formatos que los archivos de datos/:
- precios_diarios_puebla_diesel.csv: permiso, fecha, precio
- precio_tar_puebla_diesel_2024_2026.csv: producto, fecha, precio_tar

Los archivos crudos (279 MB) se guardan en datos_diesel/crudos/, que no se sube a git.
Uso: python analisis/00_descargar_diesel.py
"""

import csv
import io
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos_diesel"
CRUDOS = SALIDA / "crudos"

BASE = "https://www.cne.gob.mx/da/CNE/DATOS%20ABIERTOS%20(GASOLINAS%20Y%20DI%C3%89SEL)/2026/Octubre/"
URL_HISTORICO = BASE + "H_pl_exp_pre_dia.xlsx"  # precio diario por estación, todo el país
URL_TAR = BASE + "PrecioDeVentaEnTAR.csv"  # precio diario por terminal

# Misma ventana que los datos del curso
FECHA_INICIO = date(2024, 1, 1)
FECHA_FIN = date(2026, 9, 30)

# Hoja del Excel con diésel automotriz (hoja 3: Regular, Premium, Diésel Automotriz, ...)
HOJA_DIESEL = "xl/worksheets/sheet3.xml"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def descargar(url, destino):
    """Baja un archivo solo si no está ya en disco."""
    if destino.exists():
        print(f"Ya existe {destino.name}, no se vuelve a bajar")
        return
    print(f"Descargando {url}")
    urllib.request.urlretrieve(url, destino)


def letras_a_columna(ref):
    """Convierte la referencia de celda de Excel (p. ej. 'EBD2') en índice de columna (base 0)."""
    n = 0
    for ch in ref:
        if ch.isalpha():
            n = n * 26 + (ord(ch) - 64)
        else:
            break
    return n - 1


def serial_excel_a_fecha(serial):
    """Excel guarda las fechas como días desde el 30 de diciembre de 1899."""
    return date(1899, 12, 30) + timedelta(days=int(float(serial)))


def extraer_diesel_puebla(ruta_xlsx):
    """Lee la hoja de diésel fila por fila (el XML pesa ~900 MB) y conserva solo Puebla.

    Se usa la biblioteca estándar (zipfile + xml) para no agregar dependencias.
    Columnas A-D: permiso, razón social, entidad, municipio; de la E en adelante, una por día.
    """
    libro = zipfile.ZipFile(ruta_xlsx)

    # Los textos de las celdas viven en una tabla aparte (sharedStrings)
    textos = []
    for _, elem in ET.iterparse(libro.open("xl/sharedStrings.xml")):
        if elem.tag == NS + "si":
            textos.append("".join(t.text or "" for t in elem.iter(NS + "t")))
            elem.clear()

    fechas_por_columna = {}
    registros = []
    with libro.open(HOJA_DIESEL) as hoja:
        for _, fila in ET.iterparse(hoja):
            if fila.tag != NS + "row":
                continue
            celdas = {}
            for c in fila.iter(NS + "c"):
                v = c.find(NS + "v")
                if v is None:
                    continue
                valor = textos[int(v.text)] if c.get("t") == "s" else v.text
                celdas[letras_a_columna(c.get("r"))] = valor
            numero_fila = fila.get("r")  # leerlo antes de clear(), que borra los atributos
            fila.clear()  # libera memoria: la hoja no cabe completa en RAM

            if numero_fila == "1":  # encabezado: columnas de fechas
                fechas_por_columna = {
                    col: serial_excel_a_fecha(val) for col, val in celdas.items() if col >= 4
                }
                continue
            if celdas.get(2, "").strip().lower() != "puebla":
                continue
            permiso = celdas[0].strip()
            for col, precio in celdas.items():
                fecha = fechas_por_columna.get(col)
                if fecha and FECHA_INICIO <= fecha <= FECHA_FIN:
                    registros.append((permiso, fecha.isoformat(), float(precio)))

    return pd.DataFrame(registros, columns=["permiso", "fecha", "precio"])


def extraer_tar_diesel_puebla(ruta_csv):
    """El CSV de la TAR tiene tres bloques (Regular, Premium, Diésel), con una fila por terminal
    y una columna por día. Se toma la fila PUEBLA del bloque de diésel."""
    filas = list(csv.reader(io.open(ruta_csv, encoding="utf-8-sig")))
    bloque = None
    encabezado = None
    for i, fila in enumerate(filas):
        if fila and fila[0].startswith("PRECIOS POR TERMINAL"):
            bloque = fila[0]
            encabezado = filas[i + 1]
        elif bloque and "DIÉSEL" in bloque and fila and fila[0].strip() == "PUEBLA":
            datos = []
            for f_txt, p_txt in zip(encabezado[1:], fila[1:]):
                if not f_txt or not p_txt:
                    continue
                fecha = datetime.strptime(f_txt, "%d/%m/%Y").date()
                if FECHA_INICIO <= fecha <= FECHA_FIN:
                    datos.append(("Diesel", fecha.isoformat(), float(p_txt)))
            return pd.DataFrame(datos, columns=["producto", "fecha", "precio_tar"])
    raise ValueError("No se encontró la fila PUEBLA en el bloque de diésel")


def main():
    CRUDOS.mkdir(parents=True, exist_ok=True)
    ruta_xlsx = CRUDOS / "H_pl_exp_pre_dia_octubre_2026.xlsx"
    ruta_tar = CRUDOS / "PrecioDeVentaEnTAR_octubre_2026.csv"
    descargar(URL_HISTORICO, ruta_xlsx)
    descargar(URL_TAR, ruta_tar)

    tar = extraer_tar_diesel_puebla(ruta_tar)
    tar.to_csv(SALIDA / "precio_tar_puebla_diesel_2024_2026.csv", index=False)
    print(f"TAR diésel Puebla: {len(tar)} días, de {tar.fecha.min()} a {tar.fecha.max()}")

    print("Leyendo la hoja de diésel (tarda unos minutos)...")
    precios = extraer_diesel_puebla(ruta_xlsx).sort_values(["permiso", "fecha"])
    precios.to_csv(SALIDA / "precios_diarios_puebla_diesel.csv", index=False)

    # Revisión: ¿los permisos se unen con el catálogo de estaciones del curso?
    estaciones = pd.read_csv(RAIZ / "datos" / "estaciones_puebla.csv")
    unidas = precios.permiso.isin(estaciones.permiso)
    print(f"Diésel Puebla: {len(precios)} observaciones, {precios.permiso.nunique()} estaciones")
    print(f"Estaciones que se unen con estaciones_puebla.csv: "
          f"{precios.loc[unidas, 'permiso'].nunique()} de {precios.permiso.nunique()}")


if __name__ == "__main__":
    main()
