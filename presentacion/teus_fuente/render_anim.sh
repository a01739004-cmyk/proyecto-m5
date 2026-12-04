#!/bin/zsh
# Renderiza los cuadros de Teus gasolinero (respira 0-7, salta 32-39, explica 40-47) con Chrome headless.
# Uso: zsh render_anim.sh <carpeta_salida>
D=${0:A:h}; OUT=$1
mkdir -p $OUT; cd $D; python3 -m http.server 8765 >/dev/null 2>&1 & SRV=$!; sleep 1
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
{ seq 0 7; seq 32 47; } | xargs -P 6 -I{} "$CH" --headless=new --hide-scrollbars --enable-unsafe-swiftshader --use-angle=swiftshader \
  --default-background-color=00000000 --virtual-time-budget=6000 --window-size=1000,1200 \
  --user-data-dir=/tmp/chr_{} --screenshot="$OUT/f_{}.png" "http://localhost:8765/anim.html?f={}&w=1000&h=1200" >/dev/null 2>&1
kill $SRV
