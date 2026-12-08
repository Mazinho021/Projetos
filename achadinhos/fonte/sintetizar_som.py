# Trilha (120 BPM) e efeitos da apresentação do Achadinhos, feitos em código.
# Os efeitos caem nos segundos da cue sheet (EVENTS do HTML).
# Saída: som/trilha.wav, som/efeitos.wav (as duas faixas separadas, para a mixagem com a voz)
import numpy as np, wave, pathlib

SR = 48000
DUR = 16.5
BPM = 120
BEAT = 60 / BPM
rng = np.random.default_rng(7)
aqui = pathlib.Path(__file__).resolve().parent.parent
n_total = int(SR * (DUR + 0.5))


def t_(d):
    return np.arange(int(SR * d)) / SR


def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def highpass(x, fc):
    return x - lowpass(x, fc)


def add(buf, sig, at, gain=1.0):
    i = int(at * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += gain * sig[: j - i]


def env(d, a=0.005, k=8.0):
    t = t_(d)
    e = np.exp(-k * t)
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e


def freq(note):  # MIDI → Hz
    return 440 * 2 ** ((note - 69) / 12)


# ── Instrumentos ──
def kick():
    t = t_(0.35)
    f = 45 + 90 * np.exp(-28 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-9 * t)


NOISE = rng.standard_normal(SR * 2)


def clap():
    n = NOISE[: int(0.18 * SR)].copy()
    n = highpass(lowpass(n, 2500), 900)
    e = np.exp(-22 * t_(0.18))
    for d in (0.0, 0.011, 0.022):  # três batidas de mão juntas
        i = int(d * SR); e[i:] += 0.4 * np.exp(-60 * np.arange(len(e) - i) / SR)
    return n * e * 1.6


def hat(open_=False):
    d = 0.12 if open_ else 0.035
    n = highpass(NOISE[SR: SR + int(d * SR)].copy(), 7000)
    return n * np.exp(-(18 if open_ else 90) * t_(d)) * 0.5


def pluck(note, d=0.45):  # Karplus-Strong: corda dedilhada
    f = freq(note)
    p = int(SR / f)
    buf = rng.uniform(-1, 1, p)
    out = np.empty(int(d * SR))
    for i in range(len(out)):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * np.exp(-3 * t_(d))


def bass(note, d):
    t = t_(d)
    f = freq(note)
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
    e = np.minimum(1, t / 0.008) * np.exp(-2.5 * t)
    return s * e


def pad(notes, d):
    t = t_(d)
    s = sum(np.sin(2 * np.pi * freq(n) * t * (1 + det)) for n in notes for det in (-0.003, 0.003))
    e = np.minimum(1, t / 0.25) * np.minimum(1, (d - t) / 0.3)
    return lowpass(s * e, 1800) / (2 * len(notes))


def bell(note, d=1.2):
    t = t_(d)
    f = freq(note)
    s = np.sin(2 * np.pi * f * t + 1.2 * np.sin(2 * np.pi * f * 3.5 * t) * np.exp(-4 * t))
    return s * np.exp(-3.5 * t) * np.minimum(1, t / 0.002)


# ── Trilha: I–V–vi–IV em Dó, um acorde por compasso (2 s) ──
CHORDS = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]
music = np.zeros(n_total)
FIM = 14.5  # o logo trava: acorde final
for b in range(int(DUR / BEAT)):
    t = b * BEAT
    bar = int(t // 2) % 4
    root, ch = CHORDS[bar]
    if t < FIM:
        add(music, pad(ch, 2.0), t, 0.18) if b % 4 == 0 else None
        if t >= 1.0:  # a batida entra quando a sacola pousa
            add(music, kick(), t, 0.9)
            if b % 2 == 1:
                add(music, clap(), t, 0.35)
            add(music, bass(root if b % 2 == 0 else root + 12, BEAT * 0.9), t, 0.35)
        for k in range(2):  # chimbal em colcheias
            add(music, hat(open_=(k == 1 and b % 4 == 3)), t + k * BEAT / 2, 0.35 if t >= 1.0 else 0.15)
        arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12]
        if 2.8 <= t < 13.0:
            for k in range(2):
                add(music, pluck(arp[(2 * b + k) % 4]), t + k * BEAT / 2, 0.22)
# Final: acorde de Dó aberto, segurado até o fim
add(music, pad([48, 55, 60, 64, 67, 72], DUR - FIM + 0.3), FIM, 0.32)
for i, n in enumerate([72, 76, 79, 84]):
    add(music, pluck(n, 1.5), FIM + i * 0.06, 0.25)
add(music, kick(), FIM, 1.0)
fade = np.ones(n_total)
i0, i1 = int((DUR - 1.2) * SR), int(DUR * SR)
fade[i0:i1] = np.linspace(1, 0, i1 - i0)
fade[i1:] = 0
music *= fade


# ── Efeitos ──
def whoosh(d=0.6, f0=300, f1=3000):
    # ruído com filtro que abre e fecha: o ar passando
    n = NOISE[: int(d * SR)].copy()
    y = np.empty_like(n)
    acc = 0.0
    for i, v in enumerate(n):
        fc = f0 * (f1 / f0) ** np.sin(np.pi * i / len(n))
        a = np.exp(-2 * np.pi * fc / SR)
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y * np.sin(np.pi * np.linspace(0, 1, len(y))) ** 2 * 2


def thud():
    t = t_(0.4)
    f = 50 + 60 * np.exp(-25 * t)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-10 * t)
    n = lowpass(NOISE[: len(t)].copy(), 600) * np.exp(-30 * t)
    return s + 0.8 * n


def pop(pitch=1.0):
    t = t_(0.12)
    f = (500 + 900 * (1 - np.exp(-40 * t))) * pitch
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-30 * t) * np.minimum(1, t / 0.002)


def box():
    t = t_(0.22)
    f = 110 + 80 * np.exp(-40 * t)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-22 * t)
    n = highpass(lowpass(NOISE[: len(t)].copy(), 3500), 400) * np.exp(-45 * t)
    return s + 0.6 * n


def swish():
    return whoosh(0.35) * 0.7


def tick(f=3200):
    t = t_(0.025)
    return np.sin(2 * np.pi * f * t) * np.exp(-250 * t)


def shimmer():
    out = np.zeros(int(1.4 * SR))
    for i, n in enumerate([84, 88, 91, 96]):
        b = bell(n, 1.0) * 0.4
        add(out, b, i * 0.07)
    return out


def hit():
    t = t_(1.2)
    sub = np.sin(2 * np.pi * 65.4 * t) * np.exp(-3 * t) * np.minimum(1, t / 0.004)  # Dó grave, a nota do acorde final
    n = lowpass(NOISE[: len(t)].copy(), 1500) * np.exp(-25 * t)
    return sub * 1.2 + 0.5 * n


sfx = np.zeros(n_total)
add(sfx, whoosh(0.6), 0.40, 0.5)
add(sfx, thud(), 1.00, 1.0)
for t, p in zip([3.0, 3.75, 4.5, 4.75], [1.0, 1.12, 1.26, 1.34]):
    add(sfx, pop(p), t, 0.6)
add(sfx, whoosh(1.25), 5.5, 0.8)
add(sfx, shimmer(), 6.0, 0.5)
for i, t in enumerate([7.0, 7.25, 7.5, 7.75, 8.0, 10.75, 11.0, 11.25, 11.5, 11.75]):
    add(sfx, box(), t, 0.7)
add(sfx, swish(), 8.6, 0.6)
add(sfx, swish(), 12.6, 0.6)
# tique-taque acelerando junto com os ponteiros (ease inOut de 9,0 a 10,5 s)
k = 0
for i in range(1, 400):
    p = i / 400
    q = 4 * p ** 3 if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2
    if int(q * 40) > k:  # um tique a cada 1/4 de hora do relógio
        k = int(q * 40)
        add(sfx, tick(3200 if k % 2 else 2400), 9.0 + p * 1.5, 0.35)
add(sfx, bell(88, 1.0), 10.5, 0.45)
add(sfx, whoosh(1.25), 13.0, 0.8)
add(sfx, hit(), 14.5, 0.9)


def salvar(nome, x, pico=0.7):
    x = x / (np.max(np.abs(x)) + 1e-9) * pico
    x = x[: int(DUR * SR)]
    st = np.stack([x, x], 1)
    with wave.open(str(aqui / 'som' / nome), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype('<i2').tobytes())
    print('salvo', nome)


salvar('trilha.wav', music)
salvar('efeitos.wav', sfx)
