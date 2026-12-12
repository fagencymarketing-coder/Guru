# -*- coding: utf-8 -*-
T = '''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<title>{title}</title><link rel="stylesheet" href="brand.css">
<style>
  /* Пропорция цвета — с разворота брендбука: оранжевая колонка слева примерно
     на четверть-треть кадра, остальное белое, типографика чёрная.
     Композиция — с референса: портрет в круге слева, имя справа, тонкие дуги.
     Портрет вынесен на стык колонки и белого поля: низ колонки остаётся чистым
     под аватар ВК (x 128…305, y 485…530), иначе под портретом встаёт второй круг.
     Белая заливка круга читается на оранжевом, тонкий оранжевый кант — на белом.
     Безопасная зона 1196×400 (x 197…1393, y 65…465). */
  body{{background:var(--white);color:var(--black);}}
  .col{{position:absolute;left:0;top:0;width:{cw}px;height:530px;background:var(--orange);z-index:1;}}
  .arc{{position:absolute;border-radius:50%;box-sizing:border-box;border:2px solid var(--orange);z-index:1;}}
  .disc{{position:absolute;left:{dl}px;top:{dt}px;width:{dd}px;height:{dd}px;border-radius:50%;
         overflow:hidden;background:var(--white);box-shadow:0 0 0 2px var(--orange);z-index:3;}}
  .disc img{{position:absolute;width:{iw}px;left:{il}px;top:{it}px;}}
  .block{{position:absolute;left:{bl}px;top:118px;width:640px;z-index:3;}}
  .hh{{font-weight:500;font-size:21px;letter-spacing:.24em;text-transform:uppercase;color:var(--red);}}
  .name{{font-weight:700;font-size:46px;line-height:1.12;letter-spacing:.01em;margin-top:22px;}}
  .rule{{height:3px;width:118px;background:var(--orange);margin:26px 0 22px;}}
  .fine{{font-weight:400;font-size:16px;line-height:1.5;max-width:600px;}}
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
    return f'  <div class="arc" style="left:{cx-d//2}px;top:{cy-d//2}px;width:{d}px;height:{d}px;"></div>'

RIGHT = "\n".join([arc(1520, 55, 300), arc(1575, 110, 430), arc(1470, -15, 190)])

def fit(dd, dl, dt):
    # кадрирование фигуры под круг: лицо в верхней трети, фигура уходит за нижний край
    iw = int(dd*1.075); il = int(dl + dd*0.115) - dl; it = int(dt + dd*0.15) - dt
    return dict(dd=dd, dl=dl, dt=dt, iw=iw, il=int(dd*0.115), it=int(dd*0.15))

# AA — колонка 440, портрет на стыке
open('vk_cover_aa_styk.html','w').write(T.format(
    title='Обложка ВК — колонка и портрет на стыке', cw=440, bl=800,
    arcs=RIGHT + "\n" + arc(520, 260, 460), **fit(380, 330, 70)))

# AB — колонка шире (520), портрет крупнее, имя компактнее
open('vk_cover_ab_shire.html','w').write(T.format(
    title='Обложка ВК — широкая колонка', cw=520, bl=860,
    arcs=RIGHT, **fit(400, 400, 65)))
print('ok')
