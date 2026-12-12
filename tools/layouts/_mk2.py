# -*- coding: utf-8 -*-
HEAD = '''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<title>{title}</title><link rel="stylesheet" href="brand.css">
<style>
  /* Развитие варианта M: перо-росчерк в типографике,
     за фигурой — тёплый свет плашечным оранжевым (без градиентов).
     Нижний левый угол свободен под аватар. Безопасная зона 1196×400 (x 197…1393, y 65…465). */
  body{{background:var(--white);color:var(--black);}}
  .light{{position:absolute;z-index:1;}}
  .photo{{position:absolute;right:215px;top:80px;height:450px;z-index:2;}}
  .safe{{position:absolute;left:197px;top:65px;width:1196px;height:400px;z-index:3;padding:0 44px;}}
  .block{{position:absolute;left:44px;top:16px;max-width:700px;}}
  .hh{{color:var(--red);font-weight:500;font-size:23px;letter-spacing:.22em;text-transform:uppercase;}}
  .name{{font-weight:700;font-size:46px;line-height:1.14;letter-spacing:.01em;margin-top:22px;}}
  .stroke{{display:block;width:300px;height:auto;margin:22px 0 20px;}}
  .fine{{font-weight:400;font-size:17px;line-height:1.45;max-width:600px;}}
{extra}
</style></head>
<body data-w="1590" data-h="530">
{light}
  <img class="photo" src="../../assets/photo/gurumaharaj_mic_trim.png" alt="">
  <div class="safe">
    <div class="block">
      <div class="hh">Его Святейшество</div>
      <div class="name">Бхакти Бхагаватамрита<br>Кешава Свами Махарадж</div>
      <img class="stroke" src="../../assets/brand/feathers/pero_orange_horiz.png" alt="">
      <div class="fine">Страницу ведут ученики инициирующего Гуру&nbsp;— Е.С. Бхакти Бхагаватамрита
        Кешава Свами Махараджа (Владимира Ивлева) и сайт www.bbks.online</div>
    </div>
  </div>
</body></html>
'''

def w(n, t, light, extra=''):
    open(n,'w').write(HEAD.format(title=t, light=light, extra=extra))

CX, CY = 1200, 265

# R — сплошной оранжевый диск за фигурой: солнце, свет за спиной учителя
disc = (f'  <div class="light" style="left:{CX-195}px;top:{CY-195}px;width:390px;height:390px;'
        'border-radius:50%;background:var(--orange);"></div>')
w('vk_cover_r_solnce.html', 'Обложка ВК — свет за спиной', disc)

# S — столп света: вертикальная оранжевая полоса во всю высоту
col = ('  <div class="light" style="left:1062px;top:0;width:296px;height:530px;'
       'background:var(--orange);"></div>')
w('vk_cover_s_stolp.html', 'Обложка ВК — столп света', col)

# T — расходящийся свет: три тонких оранжевых кольца
rings = "\n".join(
    f'  <div class="light" style="left:{CX-r}px;top:{CY-r}px;width:{2*r}px;height:{2*r}px;'
    f'border-radius:50%;border:{bw}px solid var(--orange);box-sizing:border-box;"></div>'
    for r, bw in ((198, 3), (156, 2), (114, 2)))
w('vk_cover_t_koltsa.html', 'Обложка ВК — расходящийся свет', rings)
print('ok')
