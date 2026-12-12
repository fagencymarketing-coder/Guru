#!/bin/bash
# Мокап личной страницы ВК (ПК). Геометрия снята со скриншота:
# обложка 1920×768 показывается шириной 1095, видна полоса y 0…475,
# ниже её закрывает карточка профиля; аватарка — x 30…368, y 305…643.
set -e
cd "$(dirname "$0")"
S=out/$1
convert "$S" -resize 1095x - | convert -size 1095x520 xc:'#edeef0' - -geometry +0+0 -composite \
  \( -size 1095x272 xc:none -fill white -draw 'roundrectangle 0,0 1094,271 0,0' \) -geometry +0+248 -composite \
  \( -size 1095x520 xc:none -fill white -stroke white -strokewidth 8 \
     -draw 'circle 113,187 113,91' \) -composite \
  \( "$2" -resize 190x190^ -gravity center -extent 190x190 \
     \( -size 190x190 xc:black -fill white -draw 'circle 95,95 95,1' \) -alpha off -compose copyopacity -composite \) \
  -geometry +18+92 -composite \
  out/lkmock_$1
echo out/lkmock_$1
