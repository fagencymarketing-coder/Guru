# -*- coding: utf-8 -*-
# Венец из перьев с фото в центре. Белое поле, оранжевые перья,
# чёрная типографика, красный — точечно.
from _base_white import FINE

AR = 3241/5274  # ширина/высота пера

def ring(cx, cy, h, n, color, start=0.0, z=1):
    w = h*AR
    out = []
    for i in range(n):
        a = start + i*360.0/n
        out.append(
            f'  <img class="pf" src="../../assets/brand/feathers/pero_{color}.png" '
            f'style="left:{cx-w/2:.0f}px;top:{cy-h:.0f}px;width:{w:.0f}px;height:{h:.0f}px;'
            f'z-index:{z};transform-origin:50% 100%;transform:rotate({a:.1f}deg);">')
    return "\n".join(out)

HEAD = '''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<title>{title}</title><link rel="stylesheet" href="brand.css">
<style>
  /* Венец из перьев, в центре — медальон с фото.
     Белое поле, оранжевые перья, чёрная типографика, красный точечно.
     Знака нет — он стоит аватаром под обложкой.
     Нижний левый угол свободен под аватар (примерно 320×150).
     Безопасная зона 1196×400 (x 197…1393, y 65…465):
     венец целиком в неё вписан. */
  body{{background:var(--white);color:var(--black);}}
  .pf{{position:absolute;}}
  .disc{{position:absolute;border-radius:50%;overflow:hidden;z-index:5;}}
  .disc img{{position:absolute;}}
  .safe{{position:absolute;left:197px;top:65px;width:1196px;height:400px;z-index:7;padding:0 44px;}}
  .block{{position:absolute;left:44px;}}
  .hh{{color:var(--red);font-weight:500;font-size:23px;letter-spacing:.22em;
       text-transform:uppercase;margin-bottom:26px;}}
  .name{{font-weight:700;font-size:46px;line-height:1.14;letter-spacing:.01em;}}
  .rule{{height:3px;width:132px;background:var(--orange);margin:30px 0 24px;}}
  .fine{{font-weight:400;font-size:17px;line-height:1.45;max-width:600px;}}
{extra}
</style></head>
<body data-w="1590" data-h="530">
'''

TEXT = '''  <div class="safe"><div class="block">
    <div class="hh">Его Святейшество</div>
    <div class="name">Бхакти Бхагаватамрита<br>Кешава Свами Махарадж</div>
    <div class="rule"></div>
    <div class="fine">%s</div>
  </div></div>
</body></html>
''' % FINE

def write(name, title, extra, body):
    html = HEAD.format(title=title, extra=extra) + body + "\n" + TEXT
    open(name, 'w').write(html)
