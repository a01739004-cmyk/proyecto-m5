# Colusión en gasolina

Proyecto integrador de los Módulos 1 y 5. Concentración de Economía Aplicada y Ciencia de Datos para el Bien Público. Diciembre de 2026.

## La pregunta

¿Las estaciones vecinas mueven sus precios el mismo día y en la misma dirección? ¿Las subidas se siguen más rápido que las bajadas?

## El modelo

Juegos repetidos y colusión tácita, del Módulo 1.

## Los datos

CNE: precios diarios por estación en el estado de Puebla, de enero de 2024 a septiembre de 2026, con coordenadas y precio en la terminal. Están en `datos/`, ya limpios; el archivo `datos/README.md` describe cada variable, la fuente y las limitaciones.

## Qué tienes que hacer

1. **Spec** (`especificacion/plantilla_spec.md`), antes de pedirle código al agente.
2. **Análisis.** Mide la sincronía de los cambios de precio entre estaciones cercanas y compara la respuesta a subidas y bajadas del precio en terminal. Los precios cambian pocas veces, así que usa toda la ventana.
3. **Página.** Publica tus resultados en `sitio/index.html`. Debe contener: Una medida de sincronía en un municipio y la asimetría entre subidas y bajadas.
4. **Bitácora** (`bitacora.md`): qué le pediste al agente, qué salió mal y cómo lo corregiste.
5. **Defensa.** Diez minutos sobre tu página publicada y cinco de preguntas.

## Cómo se califica (10 puntos)

- Spec, incluida la revisión de la spec de un compañero: 2.
- Análisis reproducible y bitácora: 2.
- Página publicada (claridad, figuras legibles, fuentes citadas, liga que funciona): 3.
- Defensa: 3.

Los niveles de cada criterio están en `RUBRICA.md`.

## Calendario

- Lunes 30 de noviembre: asignación del proyecto y taller de GitHub. Spec (una página) antes de las 23:59.
- Martes 1 de diciembre: revisión cruzada de specs y taller de HTML y Vercel. El sitio queda en línea desde ese día, aunque esté vacío.
- Miércoles 2 de diciembre: taller de visualización. Llega con la primera versión de una figura.
- Jueves 3 de diciembre: sesión de trabajo y ensayo. Sitio, repo y bitácora antes de las 23:59.
- Viernes 4 de diciembre: defensa individual sobre la página publicada.

## Instalación (una sola vez)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## El agente

Puedes usar Claude Code (`claude`), Codex (`codex`) o Antigravity (`agy`). Ábrelo dentro de esta carpeta. Las reglas del curso están en `CLAUDE.md`, `AGENTS.md` y `GEMINI.md`, que son idénticos: cada agente lee el suyo. No los modifiques. Anota en la bitácora qué agente usaste.

## Publicación

El código vive en tu repositorio de GitHub. En Vercel, importa el repositorio y pon `sitio` como directorio raíz. Cada cambio que subas a GitHub actualiza la página.
