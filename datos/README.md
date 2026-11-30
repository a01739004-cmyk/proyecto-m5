# Datos: gasolina en Puebla

Archivos:
- `precios_diarios_puebla_regular.csv` y `precios_diarios_puebla_premium.csv`: precio diario al público por estación, estado de Puebla, del 1 de enero de 2024 al 30 de septiembre de 2026. Columnas: `permiso`, `fecha`, `precio`. 623 estaciones en 114 municipios; el municipio está en `estaciones_puebla.csv`.
- `estaciones_puebla.csv`: una fila por estación con `permiso`, `razon_social`, `entidad`, `municipio`, fechas de primera y última observación en toda la serie histórica, y `latitud`, `longitud` (faltan en 19 estaciones).
- `precio_tar_puebla_2024_2026.csv`: precio diario de venta en la terminal de almacenamiento y reparto de Puebla, por producto.

Fuente: Comisión Nacional de Energía (CNE), datos abiertos de gasolinas y diésel, edición de septiembre de 2026; coordenadas del servicio de publicación de precios vigentes de la CNE.

Las estaciones se unen entre archivos por `permiso`. La razón social es el operador, no la marca comercial.
