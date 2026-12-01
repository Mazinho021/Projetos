"""Vetoriza as peças do logo da jotápe a partir das imagens oficiais (sem redesenhar).
Separa por cor: quadrado azul, JP creme, acento verde, letras escuras e o ponto azul."""
import sys, numpy as np, potrace
from PIL import Image, ImageDraw, ImageFilter

UP = 4  # amplia a máscara suavizada antes de traçar, para curvas lisas

def soft(im, rgb, tol):
    d = np.sqrt(((im - np.array(rgb)) ** 2).sum(-1))
    return np.clip(1 - (d - tol * 0.5) / tol, 0, 1)

def trace(mask, scale=1.0, ox=0, oy=0):
    m = Image.fromarray((mask * 255).astype(np.uint8))
    m = m.resize((m.width * UP, m.height * UP), Image.BICUBIC).filter(ImageFilter.GaussianBlur(UP * 0.6))
    bm = potrace.Bitmap(np.array(m) <= 127)  # o potracer traça o lado escuro
    plist = bm.trace(turdsize=40 * UP, alphamax=1.0, opticurve=True, opttolerance=0.2)
    f = lambda p: f"{(p.x / UP) * scale + ox:.2f},{(p.y / UP) * scale + oy:.2f}"
    d = []
    for curve in plist:
        d.append("M" + f(curve.start_point))
        for s in curve.segments:
            if s.is_corner:
                d.append("L" + f(s.c) + "L" + f(s.end_point))
            else:
                d.append("C" + f(s.c1) + " " + f(s.c2) + " " + f(s.end_point))
        d.append("Z")
    return "".join(d)

def bbox(mask):
    ys, xs = np.where(mask > 0.5); return xs.min(), ys.min(), xs.max(), ys.max()

src = sys.argv[1]; out = sys.argv[2]
BLUE, CREAM, LIME, INK = (44, 53, 255), (244, 241, 234), (197, 255, 47), (15, 17, 32)

# ── Ícone (960 × 960) ──
ic = np.array(Image.open(f"{src}/f777403f-image.jpg").convert("RGB")).astype(float)
blue = soft(ic, BLUE, 90)
# quadrado = tudo que não é o claro ligado aos quatro cantos (crescimento por dilatação)
claro = blue < 0.5
canto = np.zeros_like(claro); canto[[0, 0, -1, -1], [0, -1, 0, -1]] = True
while True:
    g = canto.copy()
    g[1:] |= canto[:-1]; g[:-1] |= canto[1:]; g[:, 1:] |= canto[:, :-1]; g[:, :-1] |= canto[:, 1:]
    g &= claro
    if (g == canto).all(): break
    canto = g
tile = (~canto).astype(float)
tile = np.maximum(tile, blue)
lime = soft(ic, LIME, 90)
cream = soft(ic, CREAM, 60) * (np.array(Image.fromarray((tile*255).astype(np.uint8)).filter(ImageFilter.MinFilter(9))) > 127)
x0, y0, x1, y1 = bbox(tile)
S = 1000 / (x1 - x0)  # quadrado normalizado para 1000 de largura
P = lambda m: trace(m, S, -x0 * S, -y0 * S)
icon = {"tile": P(tile), "glyph": P(cream), "accent": P(lime), "w": 1000, "h": round((y1 - y0) * S)}

# ── Letreiro (1600 × 509, fundo claro) ──
wm = np.array(Image.open(f"{src}/6c664cb8-image.jpg").convert("RGB")).astype(float)
wm[:, :500] = 246  # tira o ícone da esquerda
ink = soft(wm, INK, 110)
limew = soft(wm, LIME, 90)
bluew = soft(wm, BLUE, 110)
H = wm.shape[0]
word = ink.copy(); word[395:] = 0
dot_line = ink.copy(); dot_line[:395] = 0
acc_full = np.maximum(limew, bluew); acc_full[150:] = 0
acc_fill = limew.copy(); acc_fill[150:] = 0
dot = bluew.copy(); dot[:395] = 0
wx0, wy0, wx1, wy1 = bbox(np.maximum(word, acc_full))
S2 = 1000 / (wx1 - wx0)
Q = lambda m: trace(m, S2, -wx0 * S2, -wy0 * S2)
_, _, _, ybot = bbox(np.maximum(word, dot_line))
wordmark = {"word": Q(word), "accentOutline": Q(acc_full), "accentFill": Q(acc_fill),
            "creative": Q(dot_line), "dot": Q(dot), "w": 1000, "h": round((ybot - wy0) * S2),
            "accentBox": [round((v - o) * S2, 1) for v, o in zip(bbox(acc_full), (wx0, wy0, wx0, wy0))],
            "wordBox": [round((v - o) * S2, 1) for v, o in zip(bbox(word), (wx0, wy0, wx0, wy0))],
            "creativeBox": [round((v - o) * S2, 1) for v, o in zip(bbox(np.maximum(dot_line, dot)), (wx0, wy0, wx0, wy0))]}
import json
json.dump({"icon": icon, "wordmark": wordmark}, open(out, "w"))
print("ok", icon["h"], wordmark["h"], wordmark["accentBox"], wordmark["wordBox"], wordmark["creativeBox"])
