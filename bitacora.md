# Bitácora

**Nombre:** Luis Gómez López

Una entrada por sesión de trabajo. Escríbela tú; el agente no la redacta.

**Agente usado:** Claude Code

## 30 de noviembre de 2026

- Qué le pedí al agente: que me explicara el proyecto, que pusiera mi nombre en la bitácora y en la spec, y que hiciera un commit.
- Qué salió mal o me sorprendió: nada.
- Cómo lo detecté: no aplica.
- Cómo lo corregí: no aplica.

## 1 de diciembre de 2026 (mañana)

- Qué le pedí al agente: descargar los datos de diésel, con autorización del profesor.
- Qué salió mal o me sorprendió: salió con 0 estaciones.
- Cómo lo detecté: vi que no tenía sentido; Puebla tiene cientos de gasolineras.
- Cómo lo corregí: el código borraba cada fila antes de leer su número; se cambió para leer el número primero. Lo comprobé comparando con premium: coincidían al 100 % las estaciones y las fechas.

## 1 de diciembre de 2026 (tarde)

- Qué le pedí al agente: ayuda con la spec.
- Qué salió mal o me sorprendió: mi primera idea era comparar a las vecinas contra fechas al azar.
- Cómo lo detecté: las fechas al azar no toman en cuenta que todas compran a la misma terminal.
- Cómo lo corregí: cambié a pares lejanos, porque las lejanas tienen el mismo costo pero no compiten.
