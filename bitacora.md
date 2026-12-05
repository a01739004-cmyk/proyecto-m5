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

## 4 de diciembre de 2026 (tarde)

- Qué le pedí al agente: correr el análisis y hacer 3 diapositivas con un mapa de las gasolineras de Puebla.
- Qué salió mal o me sorprendió: el mapa salía con el aviso "API KEY REQUIRED" en vez del mapa de Puebla.
- Cómo lo detecté: lo vi al abrir las diapositivas.
- Cómo lo corregí: se cambió el proveedor del mapa por uno que no pide clave.

## 4 de diciembre de 2026 (tarde, Vercel)

- Qué le pedí al agente: publicar la presentación en Vercel para mandarle la liga al profesor.
- Qué salió mal o me sorprendió: la liga de Vercel mostraba otro proyecto ("Crimen y vigilancia"), y otra liga pedía iniciar sesión.
- Cómo lo detecté: abrí la liga y no era mi presentación.
- Cómo lo corregí: encontré la liga correcta en mi panel de Vercel (proyecto-m5-sitio-one.vercel.app) y se la pasé al agente.

## 4 de diciembre de 2026 (noche)

- Qué le pedí al agente: armar la página del curso y una prueba extra con vecinas a 500 m y 1 km, para la defensa.
- Qué salió mal o me sorprendió: la prueba no estaba en mi spec. En diésel la sincronía crece mientras más cerca están, pero a 500 m solo hay 30 pares; en premium no hay patrón claro.
- Cómo lo detecté: con la tabla que sale de analisis/03_robustez_distancia.py.
- Cómo lo corregí: la agregué a la página como prueba de robustez, avisando que no estaba en la spec. Mi conclusión no cambia: la sincronía es débil con cualquier distancia.
