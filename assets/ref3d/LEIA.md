# Referências para gerar os modelos 3D (Tripo / Meshy) — começando pelo Gato

Objetivo: modelo 3D de cada personagem jogável, de pé, para receber esqueleto (Tripo, Meshy ou Mixamo), ser animado e depois renderizado em pixel art para o jogo (ver `docs/arte.md`).

## Arquivos do Gato (`gato/`)
| Arquivo | Para quê |
|---|---|
| `gato_ref_suave.png` | **Use primeiro.** 1280×1280, fundo branco, bordas suavizadas (a IA entende melhor formas lisas que "escadinha" de pixel). |
| `gato_ref_suave_transparente.png` | O mesmo, com fundo transparente (algumas ferramentas preferem). |
| `gato_ref_pixel.png` | Pixel art nítida ampliada. Teste se a versão suave ficar "derretida". |
| `gato_clean_px.png` | Original limpo no tamanho nativo (37×47), sem pedestal. |

Origem: `assets/concept/menu_personagens.jpg` (Gato no pedestal, 1º quadro). Scripts: `tools/ref3d_recorte.py` e `tools/ref3d_exportar.py`.

## Como gerar (Tripo ou Meshy)
1. **Image to 3D** → envie `gato_ref_suave.png`.
2. Opções: estilo **cartoon/stylized**, malha em **quads** (ou "Smart Mesh"/"Remesh"), contagem baixa a média de polígonos (5–15 mil triângulos bastam: vai virar pixel art), textura ligada.
3. Se a ferramenta pedir texto junto, use o prompt abaixo.
4. Gere 2–4 variações e escolha a que tem **silhueta mais fiel**: visor rosa grande, orelhas pontudas, jaqueta escura com debrum ciano, camisa rosa, pernas laranja, tênis ciano/rosa, cauda longa curvada.
5. **Esqueleto:** use o auto-rig da própria ferramenta (tipo **humanoide/bípede**). Se falhar por causa da cabeça grande, exporte em FBX/OBJ sem esqueleto e tente no Mixamo (marcar queixo, pulsos, cotovelos, joelhos e virilha).
6. Exporte **FBX** (para Mixamo/Blender) e **GLB** (prévia). Traga os arquivos para cá.

### Prompt (inglês funciona melhor nessas ferramentas)
```
Stylized chibi 3D game character: an anthropomorphic orange tabby cat standing upright on two legs,
big head, large magenta/pink visor goggles covering the eyes, cropped dark navy jacket with glowing cyan
neon trim, hot pink shirt, bare orange legs, cyan and pink sneakers, long thin curled orange tail.
Cyberpunk neon style, clean toon shading, simple shapes, full body, slight A-pose, front three-quarter view,
plain white background.
```
Evitar (se houver campo "negative"): `realistic fur, photorealistic, extra limbs, four legs, quadruped, weapons, base, pedestal, text`.

## Depois do Gato
Mesmo processo para Guaxinim, Pug, Coelho, Macaco e Tatu (o Tatu é quadrúpede: o esqueleto humanoide não serve; usar esqueleto de quadrúpede da ferramenta ou animar à parte).
