# Adenda: Colusión en gasolina

30 de noviembre de 2026. Complementa `datos/README.md`. Los datos que ya descargaste no cambian.

## Cómo usarla

Copia este archivo dentro de tu carpeta `datos/`, junto a los que ya tienes. No reemplaces la carpeta. Luego dile a tu agente: "Lee `datos/ADENDA.md`; si contradice a `datos/README.md`, vale la adenda".

## Correcciones

- `datos/README.md` no menciona el acuerdo de precios de la regular. Está en los avisos de abajo.

## Avisos antes de analizar

- **Hay un acuerdo para vender la regular a menos de 24 pesos** desde inicios de 2025. Precios iguales pueden venir del acuerdo y no de una coordinación entre estaciones. Separa antes y después de marzo de 2025, y compara regular con premium.
- **El precio en terminal casi no cambia después de marzo de 2025:** 18 días en regular y 80 en premium, contra cerca de 290 en cada una antes. Hay poca información para medir asimetría en el segundo periodo.
- **Un costo común también mueve precios al mismo tiempo.** Compara vecinas contra estaciones lejanas.
- **La razón social no es la marca ni el grupo.** Hay 505. Analiza aparte los pares con la misma razón social.
- **Hay huecos:** 244 estaciones tienen al menos uno de más de 30 días en regular. Si el precio cambia después de un hueco, no se conoce la fecha exacta.
- **Hay posibles errores de captura**, por ejemplo premium a 15.39 pesos. Define una regla y explícala.
- **No llames margen a precio menos terminal.** No está confirmado qué impuestos incluye el precio en terminal.
- Cuatro pares de estaciones están a menos de 50 metros y pueden ser la misma con dos permisos.

## Instalación en Windows (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

Dile a tu agente que use el Python de `.venv`.
