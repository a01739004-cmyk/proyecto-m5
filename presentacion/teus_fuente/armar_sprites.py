"""Arma las tiras de sprites de Teus gasolinero a partir de los cuadros renderizados.

Uso:
    zsh render_anim.sh <carpeta_cuadros>          # renderiza los cuadros f_<n>.png (Chrome headless)
    python armar_sprites.py <carpeta_cuadros>     # recorta, escala y arma las tiras

Solo para la presentación; no forma parte del análisis. Usa Pillow.
"""

import sys
from pathlib import Path

from PIL import Image

ANIMACIONES = {"01_respira": range(0, 8), "05_salta": range(32, 40), "06_explica": range(40, 48)}
ANCHO, ALTO = 396, 572  # mitad del cuadro original (792×1145): pesa menos para la web
SALIDA = Path(__file__).resolve().parent.parent.parent / "sitio" / "presentacion" / "teus"

cuadros_dir = Path(sys.argv[1])
cuadros = {n: Image.open(cuadros_dir / f"f_{n}.png").convert("RGBA")
           for r in ANIMACIONES.values() for n in r}

# Una sola caja para todos los cuadros: así Teus no "brinca" entre cuadros ni entre animaciones
cajas = [im.getchannel("A").getbbox() for im in cuadros.values()]
izq, arr = min(c[0] for c in cajas), min(c[1] for c in cajas)
der, aba = max(c[2] for c in cajas), max(c[3] for c in cajas)

# Ampliar la caja a la proporción 792:1145 centrando horizontalmente y anclando abajo
alto = aba - arr
ancho = der - izq
if ancho / alto < ANCHO / ALTO:
    nuevo = round(alto * ANCHO / ALTO); izq -= (nuevo - ancho) // 2; der = izq + nuevo
else:
    nuevo = round(ancho * ALTO / ANCHO); arr = aba - nuevo

SALIDA.mkdir(parents=True, exist_ok=True)
for nombre, rango in ANIMACIONES.items():
    tira = Image.new("RGBA", (ANCHO * 8, ALTO), (0, 0, 0, 0))
    for k, n in enumerate(rango):
        cuadro = cuadros[n].crop((izq, arr, der, aba)).resize((ANCHO, ALTO), Image.LANCZOS)
        tira.paste(cuadro, (k * ANCHO, 0))
    destino = SALIDA / f"Teus_gas_sprite_{nombre}.png"
    tira.save(destino, optimize=True)
    print(destino.name, tira.size)
