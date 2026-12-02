import numpy as np
from PIL import Image, ImageFilter
px = Image.open('gato_clean_px.png').convert('RGBA')

def scale2x(im):
    a = np.array(im); H, W = a.shape[:2]
    p = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode='edge')
    E = p[1:-1, 1:-1]; B = p[:-2, 1:-1]; D = p[1:-1, :-2]; F = p[1:-1, 2:]; Hh = p[2:, 1:-1]
    eq = lambda x, y: np.all(x == y, axis=2)
    o = np.zeros((H * 2, W * 2, 4), a.dtype)
    c0 = np.where((eq(D, B) & ~eq(B, F) & ~eq(D, Hh))[..., None], D, E)
    c1 = np.where((eq(B, F) & ~eq(B, D) & ~eq(F, Hh))[..., None], F, E)
    c2 = np.where((eq(D, Hh) & ~eq(D, B) & ~eq(Hh, F))[..., None], D, E)
    c3 = np.where((eq(Hh, F) & ~eq(D, Hh) & ~eq(B, F))[..., None], F, E)
    o[0::2, 0::2] = c0; o[0::2, 1::2] = c1; o[1::2, 0::2] = c2; o[1::2, 1::2] = c3
    return Image.fromarray(o, 'RGBA')

def place(im, size=1280, bg=(255, 255, 255, 255), fill=0.82):
    k = (size * fill) / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.NEAREST if fill < 0 else Image.LANCZOS)
    out = Image.new('RGBA', (size, size), bg)
    out.alpha_composite(im, ((size - im.width) // 2, (size - im.height) // 2))
    return out

# 1) pixel nítido ampliado (inteiro)
k = 1280 * 0.82 // max(px.size)
big = px.resize((int(px.width * k), int(px.height * k)), Image.NEAREST)
o = Image.new('RGBA', (1280, 1280), (255, 255, 255, 255)); o.alpha_composite(big, ((1280 - big.width) // 2, (1280 - big.height) // 2))
o.convert('RGB').save('gato_ref_pixel.png')
# 2) suavizado (Scale2x ×3 = ×8, depois leve desfoque e ampliação)
sm = scale2x(scale2x(scale2x(px)))
sm = sm.filter(ImageFilter.GaussianBlur(1.2))
place(sm).convert('RGB').save('gato_ref_suave.png')
# 3) versões com fundo transparente
t = Image.new('RGBA', (1280, 1280), (0, 0, 0, 0)); t.alpha_composite(place(sm, bg=(0, 0, 0, 0)))
t.save('gato_ref_suave_transparente.png')
print('ok')
