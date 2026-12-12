# -*- coding: utf-8 -*-
# Кадры живой обложки ВК. Безопасная зона пересчитана по реальным скриншотам
# обоих состояний (см. README). Полоса для текста на всю ширину: y 750…1010.
HEAD = '''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<title>{title}</title><link rel="stylesheet" href="brand.css">
<style>
  /* Живая обложка ВК 1080×1920.
     Свёрнутое состояние кадрирует иначе, чем развёрнутое: обложка кроется
     с обрезкой по бокам, видна полоса y 371…1560, и аватарка стоит на другой
     высоте обложки — y 1018…1268 при x 97…348 (в развёрнутом: y 1355…1570).
     Запрещено: y < 743 (статусбар и кнопки навигации в свёрнутом),
     y > 1228 (название группы и кнопки в свёрнутом), и блок аватарки.
     Свободно на всю ширину: y 750…1010. Правее x 360 — до y 1220. */
  body{{{bg};color:var(--black);}}
  .safe{{position:absolute;left:160px;top:750px;width:760px;height:260px;z-index:4;
         text-align:center;display:flex;flex-direction:column;justify-content:center;}}
  .hh{{color:{hh};font-weight:500;font-size:28px;letter-spacing:.24em;text-transform:uppercase;}}
  .name{{font-weight:700;font-size:48px;line-height:1.16;letter-spacing:.01em;margin-top:20px;}}
  .stroke{{display:block;width:170px;height:auto;margin:0 auto 18px;}}
  .fine{{font-weight:400;font-size:26px;line-height:1.5;}}
  .site{{font-weight:700;font-size:34px;margin-top:24px;}}
{extra}
</style></head>
<body data-w="1080" data-h="1920">
{body}
</body></html>
'''
NAME = '<div class="name">Бхакти Бхагаватамрита<br>Кешава Свами Махарадж</div>'
KICK = '<div class="hh">Его Святейшество</div>'
STROKE = '<img class="stroke" src="../../assets/brand/feathers/pero_orange_horiz.png" alt="">'
GRAD = 'background:linear-gradient(170deg,#ffffff 0%,#ffffff 40%,#ff8234 100%)'

def deco(col, op):
    # Верх кадра (y < 743) в свёрнутом состоянии перекрыт, низ (y > 1228) тоже:
    # там только декор.
    return (f'  <img src="../../assets/brand/feathers/pero_{col}.png" style="position:absolute;'
            f'left:-170px;top:-140px;width:460px;height:748px;opacity:{op};'
            'transform:rotate(18deg);z-index:1;">\n'
            f'  <img src="../../assets/brand/feathers/pero_{col}.png" style="position:absolute;'
            f'right:-200px;top:1180px;width:430px;height:700px;opacity:{op};'
            'transform:rotate(-24deg);z-index:1;">')

def w(n, **k):
    k.setdefault('extra', ''); k.setdefault('hh', 'var(--red)')
    open(n, 'w').write(HEAD.format(**k))

w('vk_mobile_A_imya.html', title='Живая обложка — имя на градиенте', bg=GRAD,
  body=deco('orange', '.16') + f'\n  <div class="safe">{STROKE}{KICK}{NAME}</div>')

# C — оранжевое поле. Крупного пера нет сознательно: чистой полосы под него
# в обоих состояниях не существует (сверху кадр режется на y 371 и до y 743
# перекрыт интерфейсом, снизу с y 1228 — название и кнопки, между ними аватарка).
# Перо работает двумя способами: росчерк внутри безопасной зоны — его никогда
# не режет, и крупное перо-подложка на .10, уходящее за правый край как фактура.
STROKE_W = ('<img class="stroke" src="../../assets/brand/feathers/pero_white_horiz.png" alt="">')
w('vk_mobile_C_orange.html', title='Живая обложка — оранжевое поле',
  bg='background:var(--orange)', hh='var(--black)',
  extra='  .stroke{width:230px;}',
  body='  <img src="../../assets/brand/feathers/pero_white_trim.png" style="position:absolute;'
       'right:-230px;top:120px;width:700px;height:1796px;opacity:.10;z-index:1;">\n'
       f'  <div class="safe">{STROKE_W}{KICK}{NAME}</div>')

w('vk_mobile_D_pattern.html', title='Живая обложка — паттерн и плашка',
  bg='background:url(../../assets/brand/patterns/pattern-02.png) 50% 50%/620px auto',
  extra='  .card{position:absolute;left:110px;top:716px;width:860px;height:328px;'
        'background:var(--white);z-index:3;}',
  body=f'  <div class="card"></div>\n  <div class="safe">{KICK}{NAME}</div>')

w('vk_mobile_E_sait.html', title='Живая обложка — ученики и сайт', bg=GRAD,
  body=deco('orange', '.16') + '\n  <div class="safe">'
       '<div class="fine">Группу ведут ученики инициирующего Гуру&nbsp;— Е.С. Бхакти '
       'Бхагаватамрита Кешава Свами Махараджа (Владимира Ивлева)</div>'
       '<div class="site">www.bbks.online</div></div>')
print('ok')
