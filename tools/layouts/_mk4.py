# -*- coding: utf-8 -*-
HEAD = '''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<title>{title}</title><link rel="stylesheet" href="brand.css">
<style>
  /* Плотное поле на весь кадр, фото слева в круге, имя справа,
     тонкие линейные дуги — единственный декор.
     Круг приподнят и сдвинут правее относительно референса:
     нижний левый угол (x 128…305, y 485…530) занимает аватар ВК.
     Безопасная зона 1196×400 (x 197…1393, y 65…465). */
  body{{background:{bg};color:{fg};}}
  .arc{{position:absolute;border-radius:50%;box-sizing:border-box;z-index:1;}}
  .disc{{position:absolute;left:320px;top:65px;width:400px;height:400px;border-radius:50%;
         overflow:hidden;background:{disc};z-index:2;}}
  .disc img{{position:absolute;width:430px;left:46px;top:60px;}}
  .block{{position:absolute;left:800px;top:104px;width:590px;z-index:3;}}
  .hh{{font-weight:500;font-size:21px;letter-spacing:.24em;text-transform:uppercase;color:{kick};}}
  .name{{font-weight:700;font-size:50px;line-height:1.1;letter-spacing:.01em;margin-top:22px;}}
  .rule{{height:3px;width:120px;background:{rule};margin:28px 0 22px;}}
  .fine{{font-weight:400;font-size:16px;line-height:1.5;}}
</style></head>
<body data-w="1590" data-h="530">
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

def arc(cx, cy, d, color, bw=2):
    return (f'  <div class="arc" style="left:{cx-d//2}px;top:{cy-d//2}px;width:{d}px;height:{d}px;'
            f'border:{bw}px solid {color};"></div>')

def w(n, t, **k):
    open(n, 'w').write(HEAD.format(title=t, **k))

# дуги вокруг портрета + свободный линейный узел в правом верхнем углу
def arcs(c):
    return "\n".join([
        arc(520, 265, 470, c, 2),
        arc(585, 215, 560, c, 2),
        arc(1505, 40, 300, c, 2),
        arc(1560, 95, 420, c, 2),
        arc(1450, -20, 200, c, 2),
    ])

# X — оранжевое поле, белый круг, чёрная типографика
w('vk_cover_x_ref_orange.html', 'Обложка ВК — поле и портрет в круге',
  bg='var(--orange)', fg='var(--black)', disc='var(--white)',
  kick='var(--black)', rule='var(--red)', arcs=arcs('rgba(255,255,255,.85)'))

# Y — белое поле, оранжевый круг, чёрная типографика
w('vk_cover_y_ref_white.html', 'Обложка ВК — светлое поле и портрет в круге',
  bg='var(--white)', fg='var(--black)', disc='var(--orange)',
  kick='var(--red)', rule='var(--orange)', arcs=arcs('var(--orange)'))
print('ok')
