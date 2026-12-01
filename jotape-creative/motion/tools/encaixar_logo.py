"""Troca o símbolo errado que a IA do Canva desenhou pelo ícone oficial da jotápe.
Para cada logo: apaga o glifo claro antigo dentro do quadrado (preenche com a cor do próprio
quadrado, com grão) e desenha o JP e o acento oficiais, na posição, no tamanho e no ângulo
do quadrado, com a cor de luz do glifo antigo."""
import sys, json, numpy as np
from PIL import Image, ImageFilter, ImageDraw

M = 'tools/mascaras'
GLIFO = Image.open(f'{M}/mascara-glifo.png').convert('L')
ACENTO = Image.open(f'{M}/mascara-acento.png').convert('L')
QUADRADO = Image.open(f'{M}/mascara-quadrado.png').convert('L')
CREME = np.array([244, 241, 234.]); LIMA = np.array([197, 255, 47.])

def borra(a, r):
    # borrão gaussiano aproximado (três caixas), em float
    r = max(1, int(r))
    for _ in range(3):
        for ax in (0, 1):
            c = np.cumsum(np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode='edge'), axis=ax)
            a = (np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
    return a

def poligono(cx, cy, a, ang, inset=0.0):
    r = a / 2 * (1 - inset); t = np.radians(ang)
    pts = [(-r, -r), (r, -r), (r, r), (-r, r)]
    return [(cx + x * np.cos(t) - y * np.sin(t), cy + x * np.sin(t) + y * np.cos(t)) for x, y in pts]

def coloca(mask, cx, cy, a, ang, W, H):
    # mascara 2000 px = quadrado de lado a; gira em volta do centro
    m = mask.resize((int(a * 2), int(a * 2)), Image.LANCZOS).rotate(-ang, resample=Image.BICUBIC, expand=True)
    m = m.resize((m.width // 2, m.height // 2), Image.LANCZOS)
    full = Image.new('L', (W, H), 0); full.paste(m, (int(round(cx - m.width / 2)), int(round(cy - m.height / 2))))
    return np.array(full).astype(float) / 255

def encaixa(img, cfg):
    im = np.array(img).astype(float); H, W = im.shape[:2]
    cx, cy, a, ang = cfg['cx'], cfg['cy'], cfg['a'], cfg['ang']
    lum = im.mean(-1)
    if cfg.get('apagar'):
        reg = Image.new('L', (W, H), 0); ImageDraw.Draw(reg).polygon([tuple(p) for p in cfg['apagar']], fill=255); reg = np.array(reg) > 0
    else:  # o próprio quadrado arredondado, um pouco menor, para não pegar a borda iluminada
        reg = coloca(QUADRADO, cx, cy, a * 0.9, ang, W, H) > 0.5
    print('  região', reg.sum(), end=' ')
    base = np.median(lum[reg]); velho = reg & (lum > base + cfg.get('limiar', 45))
    print('glifo velho', velho.sum())
    vm = Image.fromarray((velho * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(cfg.get('dilata', 7)))
    velho_d = np.array(vm) > 0
    cor_glifo = np.median(im[velho & (lum >= np.percentile(lum[velho], 40))], 0) if velho.any() else CREME
    # preenchimento: média normalizada das cores em volta (borrão que ignora o glifo)
    peso = (~velho_d & reg).astype(float)
    acc = np.zeros_like(im)
    for c in range(3):
        acc[..., c] = borra(im[..., c] * peso, cfg.get('borrao', 14) / 1.7)
    w = borra(peso, cfg.get('borrao', 14) / 1.7)
    fill = acc / np.maximum(w, 1e-4)[..., None]
    rng = np.random.default_rng(7)
    ruido = rng.normal(0, np.std(lum[reg & ~velho_d]) * 0.6, (H, W))[..., None]
    out = np.where(velho_d[..., None], fill + ruido, im)
    # cor de luz: o glifo oficial recebe a luz do glifo antigo; o acento, na mesma proporção
    luz = cfg.get('cor_glifo') and np.array(cfg['cor_glifo'], float) or cor_glifo
    k = np.clip(luz / CREME, 0.3, 1.1)
    cor_acento = np.clip(LIMA * k, 0, 255)
    sombra = cfg.get('suave', 0.6)
    for mask, cor in [(GLIFO, luz), (ACENTO, cor_acento)]:
        m = coloca(mask, cx, cy, a, ang, W, H)
        if sombra: m = np.array(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(sombra))).astype(float) / 255
        out = out * (1 - m[..., None]) + cor * m[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    for arq, logos in cfg.items():
        img = Image.open(f'filme/assets/img/originais/{arq}').convert('RGB')
        for l in logos: img = encaixa(img, l)
        img.save(f'filme/assets/img/{arq.replace("canva-", "vitrine-").replace(".png", ".jpg")}', quality=92); print('ok', arq)
