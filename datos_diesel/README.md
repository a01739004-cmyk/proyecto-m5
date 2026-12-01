# Datos: diésel en Puebla

Descarga autorizada por el profesor el 1 de diciembre de 2026. Se generan con `python analisis/00_descargar_diesel.py`; no se editan a mano.

Archivos:
- `precios_diarios_puebla_diesel.csv`: precio diario al público de diésel automotriz por estación, estado de Puebla, del 1 de enero de 2024 al 30 de septiembre de 2026. Columnas: `permiso`, `fecha`, `precio`. 478 estaciones, todas presentes en `datos/estaciones_puebla.csv` (de ahí salen municipio y coordenadas).
- `precio_tar_puebla_diesel_2024_2026.csv`: precio diario de venta de diésel en la terminal de almacenamiento y reparto (TAR) de Puebla. Columnas: `producto`, `fecha`, `precio_tar`. 1004 días.
- `crudos/`: archivos originales de la CNE (279 MB). No se suben a git; el script los vuelve a bajar.

Fuente: Comisión Nacional de Energía (CNE), datos abiertos de gasolinas y diésel, **edición de octubre de 2026** (`H_pl_exp_pre_dia.xlsx`, hoja "Diésel Automotriz", y `PrecioDeVentaEnTAR.csv`). La edición de septiembre, que usan los archivos de `datos/`, ya no tiene el histórico por estación en el sitio de la CNE.

Validación: aplicada a la hoja "Premium" del mismo archivo, la rutina reproduce exactamente `datos/precios_diarios_puebla_premium.csv` (520,846 observaciones, 100 % de precios iguales).

Limitaciones:
- Hay menos estaciones con diésel (478) que con premium (592): no todas venden diésel.
- Hay precios atípicos (mínimo de 15.19 pesos contra una mediana de 25.67); la spec debe decidir si se filtran.
- Los precios son los que reportan los permisionarios; un día sin reporte no significa que la estación cerró.
