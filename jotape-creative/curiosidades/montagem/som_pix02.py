"""Som da v2 do vídeo 1 de curiosidades (Pix): trilha, efeitos e a voz Puck, mixados para o celular."""
import numpy as np, subprocess as sp, sys
from scipy.signal import butter, sosfilt
SR = 48000; DUR = 47.4; n = int(SR * DUR); R = np.random.default_rng(3)
VOZ = '/home/user/Projetos/jotape-creative/curiosidades/voz-01-pix-puck.wav'
OUT = sys.argv[1]
def T(d): return np.arange(int(SR * d)) / SR
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def norm(x, p=1.0): return x / (np.max(np.abs(x)) + 1e-9) * p
def load(f):
    r = sp.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
fx = np.zeros(n); mus = np.zeros(n)
def put(buf, t, x, g=1.0):
    i = int(t * SR); x = x[:max(0, n - i)]; buf[i:i + len(x)] += x * g
def plim():
    t = T(0.5); a = np.sin(2*np.pi*1568*t)*np.exp(-t*14)*(t < .09); b = np.sin(2*np.pi*2093*t)*np.exp(-(t-.08).clip(0)*7)*(t >= .08)
    return norm(a + b, .8)
def whoosh(d=.45, lo=300, hi=3500):
    t = T(d); return norm(bp(R.standard_normal(len(t)), lo, hi) * np.sin(np.pi*t/d)**2, .7)
def popx():
    t = T(.12); f = 500 + 900*np.exp(-t*40); return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30), .8)
def thump(f=55, d=.6):
    t = T(d); ph = 2*np.pi*np.cumsum(f*(1+2*np.exp(-t*30)))/SR; return norm(np.sin(ph)*np.exp(-t*6), 1)
def bell(fs=(880, 1320, 2640), d=1.0):
    t = T(d); return norm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*(4+i*2)) for i, f in enumerate(fs)), .7)
def tick():
    t = T(.03); return norm(bp(R.standard_normal(len(t)), 2500, 7000)*np.exp(-t*200), .5)
# trilha: batida leve de 112 bpm, baixo e acordes curtos; some no fim
bpm = 112; beat = 60/bpm
chords = [(55, 220, 277, 330), (49, 196, 247, 294), (41.2, 165, 208, 247), (46.2, 185, 233, 277)]
k = 0; t0 = 0.0
while t0 < DUR - 1.0:
    ch = chords[(k // 8) % 4]
    put(mus, t0, thump(ch[0]*1, .35), .55 if k % 2 == 0 else .3)
    if k % 2 == 1:
        tt = T(.12); put(mus, t0, norm(bp(R.standard_normal(len(tt)), 6000, 12000)*np.exp(-tt*45), .25))
    if k % 4 == 2:
        tt = T(.18); put(mus, t0, norm(bp(R.standard_normal(len(tt)), 1200, 5000)*np.exp(-tt*25), .35))
    if k % 2 == 0:
        tt = T(beat*0.9); pad = sum(np.sin(2*np.pi*f*tt) for f in ch[1:]) * np.exp(-tt*3)
        put(mus, t0 + beat*0.5, norm(pad, .18))
    k += 1; t0 += beat
mus *= np.clip((DUR - 0.8 - np.arange(n)/SR)/2.0, 0, 1)
# efeitos (cue sheet do pix-01.html)
put(fx, .15, whoosh(), .6); put(fx, .88, plim(), .7); put(fx, 1.76, popx(), .8)
for t in (3.5, 8.3, 16.2, 25.0, 31.7, 39.8): put(fx, t - .1, whoosh(), .55)
put(fx, 6.82, thump(48), .8); put(fx, 12.5, popx(), .7)
put(fx, 13.98, bell((1046, 1568, 2093), .8), .6)
for i in range(30):  # rolagem da lista
    put(fx, 9.4 + (1 - (1 - i/30)**0.5) * 4.4, tick(), .35)
put(fx, 17.84, whoosh(1.2, 200, 2500), .6); put(fx, 21.4, bell((1975, 2637, 3951), .7), .55)
put(fx, 24.08, thump(50), .9); put(fx, 27.18, plim(), .8); put(fx, 27.2, popx(), .6)
for i in range(10): put(fx, 29.2 + i*.15, tick(), .4)
for i in range(18): put(fx, 34.46 + i*.085, tick(), .45)
put(fx, 36.0, thump(45), .9); put(fx, 36.0, bell(), .5); put(fx, 37.76, popx(), .7)
put(fx, 41.72, popx(), .5); put(fx, 43.74, popx(), .8); put(fx, 44.36, plim(), .7)
# v2: glitch nas viradas, whoosh grave no SPI e o tique do relógio virando data
def glitchx(d=.16):
    t = T(d); x = R.standard_normal(len(t)); x = np.repeat(x[::40], 40)[:len(t)]
    return norm(bp(x, 400, 6000) * (np.sin(2*np.pi*23*t) > 0), .7)
for g in (16.2, 27.18, 36.0): put(fx, g, glitchx(), .55)
put(fx, 24.55, whoosh(.55, 120, 1800), .7); put(fx, 31.7, whoosh(.4, 600, 5000), .4)
voz = load(VOZ); v = np.zeros(n); v[:min(n, len(voz))] = voz[:n]
def db(x): return 20*np.log10(np.sqrt(np.mean(x[np.abs(x) > 1e-4]**2)) + 1e-12)
mix = v + mus * 10**((db(v) - 15 - db(mus))/20) + fx * 10**((db(v) - 9 - db(fx))/20)
raw = (mix / np.max(np.abs(mix)) * .9).astype(np.float32).tobytes()
sp.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
        '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), '-ac', '2', OUT], input=raw, check=True)
print('ok', OUT)
