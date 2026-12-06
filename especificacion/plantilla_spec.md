# Especificación del proyecto

Llena esta plantilla ANTES de pedirle código al agente. Máximo una página. Si algo no está escrito aquí, el agente no puede adivinarlo.

**Nombre:** Luis Gómez López
**Fecha:** 1 de diciembre de 2026

## 1. Pregunta

¿Las estaciones de Puebla a menos de 2 km entre sí cambian sus precios de diésel y premium el mismo día y en la misma dirección más que las estaciones a más de 5 km, y trasladan las subidas del precio en terminal más rápido que las bajadas, entre enero de 2024 y septiembre de 2026?

## 2. Modelo del Módulo 1

Los jugadores son dos gasolineras cercanas que cada día ponen su precio. Si una baja su precio, se lleva a los clientes de la otra, pero luego la otra también baja y pierden las dos. Una gasolinera que solo piensa en hoy baja; una que valora el futuro (δ alto) no baja, y ese es el equilibrio de colusión tácita. Con competencia (Bertrand) el precio baja hasta el costo; con colusión queda arriba, y esa diferencia la pagan los consumidores de diésel y premium.

## 3. Predicción

Si hay colusión tácita: (a) las vecinas se sincronizan más que las lejanas, y (b) las subidas de la terminal se trasladan al público más rápido que las bajadas. Me contradiría que (a) las vecinas se sincronicen igual o menos que las lejanas, o (b) las bajadas se trasladen igual o más rápido que las subidas.

## 4. Datos y variables

- Precios diarios: `datos/precios_diarios_puebla_premium.csv` y `datos_diesel/precios_diarios_puebla_diesel.csv`. Estaciones: `datos/estaciones_puebla.csv`. Terminal: `datos/precio_tar_puebla_2024_2026.csv` (Premium) y `datos_diesel/precio_tar_puebla_diesel_2024_2026.csv`.
- Periodo: 1 de enero de 2024 a 30 de septiembre de 2026.
- Filtro: quito los precios a más de 5 pesos de la mediana de su estación (errores de captura).
- **Cambio de precio:** diferencia con el día anterior de 10 centavos o más (subida o bajada).
- **Vecinas:** pares de estaciones del municipio de Puebla a 2 km o menos en línea recta; **lejanas:** a más de 5 km. Solo estaciones con coordenadas.
- **Sincronía de un par:** fracción de los cambios de A que B acompaña en la misma dirección el mismo día o ±1, promediada con la de B hacia A.
- **Choque de la terminal:** cambio semanal del precio TAR de 20 centavos o más.
- **Traslado:** cambio acumulado del precio promedio de todas las estaciones del estado, en las 4 semanas siguientes, como fracción del choque.

## 5. Análisis

1. Calculo la sincronía de cada par, por combustible, y comparo el promedio de vecinas contra lejanas, con y sin los pares de la misma razón social.
2. Mido el traslado semana a semana después de cada subida y cada bajada, y promedio por tipo de choque y combustible.

Métrica: la predicción se cumple si la sincronía promedio de vecinas es mayor que la de lejanas, y si el traslado a las 2 semanas es mayor después de subidas que de bajadas.

## 6. Figura objetivo

1. Precio promedio al público y precio en terminal en el tiempo, por combustible (x: fecha; y: pesos por litro).
2. Sincronía promedio de vecinas y lejanas, por combustible (x: tipo de par; y: fracción de 0 a 1). Contradice (a) si las vecinas no son más altas.
3. Traslado acumulado después de subidas y bajadas, por combustible (x: semanas de 0 a 4; y: fracción del choque). Contradice (b) si las bajadas no van por debajo de las subidas.

## 7. Limitaciones

- **Mismo dueño:** vecinas de la misma razón social cambian juntas sin colusión; por eso reporto con y sin esos pares.
- **Costo común:** todas compran a la misma terminal; los pares lejanos, con el mismo costo, controlan esto solo en parte.
- **Inventarios:** tardar en bajar por vender combustible comprado caro también produce asimetría.
- **Datos:** los precios los reportan las estaciones; un día sin reporte no es un día sin cambio.
- Los datos muestran patrones compatibles con colusión tácita, pero no prueban un acuerdo.

---

## Revisión cruzada

**Revisó:** Luis Gómez López con su agente (Claude Code), por indicación del profesor.

- **Ambigüedad:** la spec no dice qué hacer cuando los choques se enciman, por ejemplo, si la terminal sube una semana y baja la siguiente.
- **Predicción no comprobable:** la predicción (a) no dice cuánto más se tienen que sincronizar las vecinas, así que no se sabe si la diferencia (18.4 % contra 16.6 %) es real o es azar.
- **Sugerencia:** medir el traslado de 8 a 12 semanas para distinguir inventario de colusión.
