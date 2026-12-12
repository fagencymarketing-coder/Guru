HEAD = '''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<title>{title}</title><link rel="stylesheet" href="brand.css">
<style>
  /* Белое поле, оранжевое перо, чёрная типографика, красный точечно.
     Знака нет — он стоит аватаром под обложкой.
     Нижний левый угол свободен под аватар (примерно 320×150).
     Безопасная зона 1196×400 (x 197…1393, y 65…465). */
  body{{background:var(--white);color:var(--black);}}
  .pf{{position:absolute;z-index:1;}}
  .photo{{position:absolute;right:215px;top:80px;height:450px;z-index:2;}}
  .safe{{position:absolute;left:197px;top:65px;width:1196px;height:400px;z-index:3;padding:0 44px;}}
  .hh{{color:var(--red);font-weight:500;font-size:23px;letter-spacing:.22em;
       text-transform:uppercase;}}
  .name{{font-weight:700;line-height:1.14;letter-spacing:.01em;}}
  .fine{{font-weight:400;font-size:17px;line-height:1.45;max-width:600px;}}
{extra}
</style></head>
<body data-w="1590" data-h="530">
'''
FINE = ('Страницу ведут ученики инициирующего Гуру&nbsp;— Е.С. Бхакти Бхагаватамрита\n'
        '        Кешава Свами Махараджа (Владимира Ивлева) и сайт www.bbks.online')

def feather(h, x, ybottom, angle, color='orange', cls='pf'):
    w = h*3241/5274
    return (f'<img class="{cls}" src="../../assets/brand/feathers/pero_{color}.png" '
            f'style="left:{x-w/2:.0f}px;top:{ybottom-h:.0f}px;width:{w:.0f}px;height:{h:.0f}px;'
            f'transform-origin:50% 100%;transform:rotate({angle}deg);">')
