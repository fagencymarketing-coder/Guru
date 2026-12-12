# -*- coding: utf-8 -*-
# Мокап личной страницы ВК (ПК). Геометрия снята со скриншота 1480×567:
#   обложка 1920×768 показывается шириной 1095 (масштаб 0.5703);
#   карточка профиля закрывает её снизу начиная с y 475 обложки;
#   аватарка — круг x 30…368, y 305…643 в координатах обложки.
import sys
from PIL import Image, ImageDraw
cover, avatar, out = sys.argv[1], sys.argv[2], sys.argv[3]
W = 1095; S = W / 1920.0
c = Image.open(cover).convert('RGB').resize((W, int(768 * S)), Image.LANCZOS)
canvas = Image.new('RGB', (W, 520), '#edeef0')
canvas.paste(c, (0, 0))
d = ImageDraw.Draw(canvas)
d.rectangle([0, int(475 * S), W, 520], fill='white')
ax0, ay0, ax1, ay1 = [int(v * S) for v in (30, 305, 368, 643)]
d.ellipse([ax0 - 5, ay0 - 5, ax1 + 5, ay1 + 5], fill='white')
side = ax1 - ax0
a = Image.open(avatar).convert('RGB')
k = max(side / a.width, side / a.height)
a = a.resize((int(a.width * k) + 1, int(a.height * k) + 1), Image.LANCZOS)
a = a.crop(((a.width - side) // 2, (a.height - side) // 2,
            (a.width - side) // 2 + side, (a.height - side) // 2 + side))
m = Image.new('L', (side, side), 0)
ImageDraw.Draw(m).ellipse([0, 0, side - 1, side - 1], fill=255)
canvas.paste(a, (ax0, ay0), m)
canvas.save(out)
print(out)
