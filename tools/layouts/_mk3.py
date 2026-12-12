# -*- coding: utf-8 -*-
HEAD = '''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<title>{title}</title><link rel="stylesheet" href="brand.css">
<style>
  /* Фактура бренда — паттерн из перьев (белый на оранжевом) — работает полем,
     а не декором. Типографика лежит на ровной плашке, чтобы не спорить с орнаментом.
     Фигура уходит за нижний край: кадр перестаёт быть аппликацией.
     Нижний левый угол свободен под аватар. Безопасная зона 1196×400 (x 197…1393, y 65…465). */
  body{{background:var(--white);color:var(--black);}}
  .pat{{position:absolute;background:url(../../assets/brand/patterns/pattern-02.png) 50% 50%/1250px auto;}}
  .photo{{position:absolute;z-index:3;}}
  .hh{{font-weight:500;font-size:22px;letter-spacing:.22em;text-transform:uppercase;}}
  .name{{font-weight:700;font-size:47px;line-height:1.12;letter-spacing:.01em;margin-top:24px;}}
  .rule{{height:4px;width:124px;background:var(--red);margin:30px 0 24px;}}
  .fine{{font-weight:400;font-size:17px;line-height:1.45;max-width:580px;}}
{extra}
</style></head>
<body data-w="1590" data-h="530">
{body}
</body></html>
'''
FINE = ('Страницу ведут ученики инициирующего Гуру&nbsp;— Е.С. Бхакти Бхагаватамрита\n'
        '      Кешава Свами Махараджа (Владимира Ивлева) и сайт www.bbks.online')
TXT = '''    <div class="hh">Его Святейшество</div>
    <div class="name">Бхакти Бхагаватамрита<br>Кешава Свами Махарадж</div>
    <div class="rule"></div>
    <div class="fine">%s</div>''' % FINE
PHOTO = '  <img class="photo" src="../../assets/photo/gurumaharaj_mic_trim.png" style="{s}">'

def w(n, t, extra, body):
    open(n, 'w').write(HEAD.format(title=t, extra=extra, body=body))

# U — ровная оранжевая плашка слева, орнамент справа, фигура уходит за нижний край
w('vk_cover_u_plashka.html', 'Обложка ВК — плашка и орнамент',
  '''  .plate{position:absolute;left:0;top:0;width:880px;height:530px;background:var(--orange);z-index:2;}
  .block{position:absolute;left:241px;top:92px;z-index:4;}''',
  '  <div class="pat" style="left:0;top:0;width:1590px;height:530px;z-index:1;"></div>\n'
  '  <div class="plate"></div>\n'
  + PHOTO.format(s='right:205px;top:70px;height:460px;') +
  '\n  <div class="block">\n' + TXT + '\n  </div>')

# V — белая страница, орнамент полосой у правого края, фигура на границе
w('vk_cover_v_polosa.html', 'Обложка ВК — орнамент полосой',
  '''  .hh{color:var(--red);}
  .block{position:absolute;left:241px;top:92px;z-index:4;}''',
  '  <div class="pat" style="right:0;top:0;width:430px;height:530px;z-index:1;"></div>\n'
  + PHOTO.format(s='right:230px;top:70px;height:460px;') +
  '\n  <div class="block">\n' + TXT + '\n  </div>')

# W — белая карточка поверх орнамента, фигура разрывает её правый край
w('vk_cover_w_kartochka.html', 'Обложка ВК — карточка поверх орнамента',
  '''  .card{position:absolute;left:120px;top:60px;width:960px;height:410px;
         background:var(--white);z-index:2;}
  .hh{color:var(--red);}
  .block{position:absolute;left:241px;top:116px;z-index:4;}''',
  '  <div class="pat" style="left:0;top:0;width:1590px;height:530px;z-index:1;"></div>\n'
  '  <div class="card"></div>\n'
  + PHOTO.format(s='right:230px;top:70px;height:460px;') +
  '\n  <div class="block">\n' + TXT + '\n  </div>')
print('ok')
