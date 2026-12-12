# -*- coding: utf-8 -*-
# Кадры живой обложки ВК без фото. Весь значимый текст — в безопасной полосе
# y 900…1330, x 100…980 (см. README: правила сняты с мокапа).
HEAD = '''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<title>{title}</title><link rel="stylesheet" href="brand.css">
<style>
  /* Живая обложка ВК 1080×1920. Безопасная полоса — y 900…1330, x 100…980:
     выше 600 отрезается в свёрнутом состоянии, ниже 1334 стоит аватарка,
     ниже 1588 — название группы и кнопки. Верх кадра — только декор. */
  body{{{bg};color:var(--black);}}
  .safe{{position:absolute;left:160px;top:900px;width:760px;height:430px;z-index:4;
         text-align:center;display:flex;flex-direction:column;justify-content:center;}}
  .hh{{color:{hh};font-weight:500;font-size:30px;letter-spacing:.24em;text-transform:uppercase;}}
  .name{{font-weight:700;font-size:{ns}px;line-height:1.16;letter-spacing:.01em;margin-top:28px;}}
  .stroke{{display:block;width:330px;height:auto;margin:0 auto 34px;}}
  .fine{{font-weight:400;font-size:30px;line-height:1.5;}}
  .site{{font-weight:700;font-size:38px;margin-top:30px;}}
{extra}
</style></head>
<body data-w="1080" data-h="1920">
{body}
</body></html>
'''
NAME = '<div class="name">Бхакти Бхагаватамрита<br>Кешава Свами Махарадж</div>'
KICK = '<div class="hh">Его Святейшество</div>'
STROKE = '<img class="stroke" src="../../assets/brand/feathers/pero_orange_horiz.png" alt="">'
GRAD = 'background:linear-gradient(170deg,#ffffff 0%,#ffffff 46%,#ff8234 100%)'

def deco(a, b):
    return (f'  <img src="../../assets/brand/feathers/pero_{a}.png" style="position:absolute;'
            f'left:-150px;top:-120px;width:480px;height:781px;opacity:{b};'
            'transform:rotate(18deg);z-index:1;">\n'
            f'  <img src="../../assets/brand/feathers/pero_{a}.png" style="position:absolute;'
            f'right:-190px;top:60px;width:430px;height:700px;opacity:{b};'
            'transform:rotate(-24deg);z-index:1;">')

def w(n, **k):
    k.setdefault('extra', ''); k.setdefault('hh', 'var(--red)'); k.setdefault('ns', 56)
    open(n, 'w').write(HEAD.format(**k))

# C — оранжевое поле, крупное белое перо вверху, имя чёрным
w('vk_mobile_C_orange.html', title='Живая обложка — оранжевое поле',
  bg='background:var(--orange)', hh='var(--black)',
  body='  <img src="../../assets/brand/feathers/pero_white.png" style="position:absolute;'
       'left:300px;top:-60px;width:480px;height:781px;opacity:.55;z-index:1;">\n'
       f'  <div class="safe">{KICK}{NAME}</div>')

# D — паттерн из перьев, белая плашка с именем
w('vk_mobile_D_pattern.html', title='Живая обложка — паттерн и плашка',
  bg='background:url(../../assets/brand/patterns/pattern-02.png) 50% 50%/900px auto',
  extra='  .card{position:absolute;left:110px;top:860px;width:860px;height:510px;'
        'background:var(--white);z-index:3;}\n'
        '  .rule{height:3px;width:120px;background:var(--orange);margin:26px auto 0;}',
  body='  <div class="card"></div>\n'
       f'  <div class="safe">{KICK}{NAME}<div class="rule"></div></div>')

# E — светлое поле, перья по углам, строка про учеников и сайт
w('vk_mobile_E_sait.html', title='Живая обложка — ученики и сайт',
  bg=GRAD,
  body=deco('orange', '.16') + '\n'
       '  <div class="safe">' + STROKE +
       '<div class="fine">Группу ведут ученики инициирующего Гуру&nbsp;— Е.С. Бхакти '
       'Бхагаватамрита Кешава Свами Махараджа (Владимира Ивлева)</div>'
       '<div class="site">www.bbks.online</div></div>')
print('ok')
