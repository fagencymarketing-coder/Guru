# -*- coding: utf-8 -*-
import _gen_venec as G

CX, CY = 1160, 265
D = 236
L, T = CX-D//2, CY-D//2

PHOTO = ('    <img src="../../assets/photo/gurumaharaj_mic_trim.png" '
         'style="width:250px;left:28px;top:39px;">')

def disc(fill, extra=''):
    return (f'  <div class="disc" style="left:{L}px;top:{T}px;width:{D}px;height:{D}px;'
            f'background:{fill};{extra}">\n{PHOTO}\n  </div>')

EXTRA = '  .block{top:62px;max-width:660px;}'

# O — венец из 12 перьев, медальон на чёрном
G.write('vk_cover_o_venec_foto.html', 'Обложка ВК — венец с фото, чёрный медальон', EXTRA,
        G.ring(CX, CY, 198, 12, 'orange', start=15.0, z=2) + "\n"
        + disc('var(--black)'))

# P — венец из 16 перьев, оранжевый медальон, тонкий красный кант
G.write('vk_cover_p_venec_orange.html', 'Обложка ВК — венец с фото, оранжевый медальон', EXTRA,
        G.ring(CX, CY, 198, 16, 'orange', start=11.25, z=2) + "\n"
        + disc('var(--orange)', 'box-shadow:0 0 0 4px var(--red);'))

# Q — венец в два яруса, белый медальон, тонкий оранжевый кант
G.write('vk_cover_q_venec_dva_koltsa.html', 'Обложка ВК — венец в два яруса', EXTRA,
        G.ring(CX, CY, 198, 8, 'orange', start=22.5, z=2) + "\n"
        + G.ring(CX, CY, 168, 8, 'orange', start=67.5, z=3) + "\n"
        + disc('var(--white)', 'box-shadow:0 0 0 3px var(--orange);'))
print('ok')
