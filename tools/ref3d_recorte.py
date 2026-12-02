# Referência limpa para IA de imagem→3D: recorte, remove fundo e pedestal, re-pixeliza e amplia
import sys, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, '/home/claude/tools')
from repix import repix, grid_size
S = Image.open('/home/claude/assets/concept/menu_personagens.jpg').convert('RGB')
K = 2576 / 2000
def crop(x0, y0, x1, y1): return S.crop((int(x0 * K), int(y0 * K), int(x1 * K), int(y1 * K)))
c = crop(85, 70, 250, 255).convert('RGBA')
a = np.array(c).astype(np.int32)
lum = a[..., :3].max(axis=2)
a[..., 3] = np.where(lum < 40, 0, 255)          # fundo preto
im = Image.fromarray(a.astype(np.uint8), 'RGBA')
g = grid_size(im); print('grade', g)
px, pp = repix(im)
print('nativo', px.size)
px.save('gato_px.png')
px.resize((px.width * 10, px.height * 10), Image.NEAREST).save('gato_px10.png')
