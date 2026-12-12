# -*- coding: utf-8 -*-
HEAD = '''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<title>{title}</title><link rel="stylesheet" href="brand.css">
<style>
  /* Пропорция цвета — как на развороте брендбука: оранжевая колонка слева
     примерно на треть кадра, остальное белое, типографика чёрная.
     Композиция — как в референсе: портрет в круге слева, имя справа,
     тонкие линейные дуги вместо декора.
     Круг стоит выше аватара ВК (x 128…305, y 485…530) и его не задевает.
     Безопасная зона 1196×400 (x 197…1393, y 65…465). */
  body{{background:var(--white);color:var(--black);}}
  .col{{position:absolute;left:0;top:0;width:{cw}px;height:530px;background:var(--orange);z-index:1;}}
  .arc{{position:absolute;border-radius:50%;box-sizing:border-box;border:2px solid var(--orange);z-index:1;}}
  .disc{{position:absolute;left:{dl}px;top:65px;width:400px;height:400px;border-radius:50%;
         overflow:hidden;background:{disc};z-index:3;}}
  .disc img{{position:absolute;width:430px;left:46px;top:60px;}}
  .block{{position:absolute;left:{bl}px;top:112px;width:700px;z-index:3;}}
  .hh{{font-weight:500;font-size:21px;letter-spacing:.24em;text-transform:uppercase;color:var(--red);}}
  .name{{font-weight:700;font-size:52px;line-height:1.1;letter-spacing:.01em;margin-top:22px;}}
  .rule{{height:3px;width:120px;background:var(--orange);margin:28px 0 22px;}}
  .fine{{font-weight:400;font-size:16px;line-height:1.5;max-width:620px;}}
</style></head>
<body data-w="1590" data-h="530">
  <div class="col"></div>
{arcs}
  <div class="disc"><img src="../../assets/photo/gurumaharaj_mic_trim.png" alt=""></div>
  <div class="block">
    <div class="hh">Его Святейшество</div>
    <div class="name">Бхакти Бхагаватамрита<br>Кешава Свами Махарадж</div>
    <div class="rule"></div>
    <div class="fine">Страницу ведут ученики инициирующего Гуру&nbsp;— Е.С.&nbsp;Бхакти Бхагаватамрита
      Кешава Свами Махараджа (Владимира Ивлева) и сайт www.bbks.online</div>
  </div>
</body></html>
'''
def arc(cx, cy, d):
    return (f'  <div class="arc" style="left:{cx-d//2}px;top:{cy-d//2}px;width:{d}px;height:{d}px;"></div>')

def w(n, t, **k):
    open(n, 'w').write(HEAD.format(title=t, **k))

# Z1 — круг целиком в оранжевой колонке
w('vk_cover_z1_kolonka.html', 'Обложка ВК — колонка и портрет',
  cw=460, dl=30, bl=600, disc='var(--white)',
  arcs="\n".join([arc(1520, 55, 300), arc(1575, 110, 430), arc(1470, -15, 190)]))

# Z2 — круг на стыке колонки и белого поля
w('vk_cover_z2_styk.html', 'Обложка ВК — портрет на стыке',
  cw=400, dl=200, bl=740, disc='var(--white)',
  arcs="\n".join([arc(400, 265, 470), arc(1520, 55, 300), arc(1575, 110, 430)]))
print('ok')
