"""Música de la promo de FlareBelt (53 s). Sintetizada con numpy, sin samples ni derechos de terceros.
Uso: python3 music.py salida.wav"""
import sys, wave
import numpy as np

SR = 44100
DUR = 53.0
N = int(SR * DUR)
BPM = 96
BEAT = 60 / BPM
BAR = BEAT * 4
rng = np.random.default_rng(7)

def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
def env_adsr(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na) ** 1.5
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** 1.5
    return e

L = np.zeros(N); R = np.zeros(N)           # seco
WL = np.zeros(N); WR = np.zeros(N)          # envío a reverb

def add(buf, x, t0, gain=1.0):
    i = int(t0 * SR)
    if i < 0:
        x = x[-i:]; i = 0
    if i >= len(buf): return
    x = x[: len(buf) - i]
    buf[i:i + len(x)] += x * gain

def add_st(x, t0, gl, gr, wet=0.0):
    add(L, x, t0, gl); add(R, x, t0, gr)
    if wet: add(WL, x, t0, gl * wet); add(WR, x, t0, gr * wet)

def fft_filter(x, lo=None, hi=None):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo: m *= 1 / (1 + (lo / np.maximum(f, 1e-9)) ** 4)
    if hi: m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))

# Acordes en La menor: Am, F, C, G (una por compás)
CH = [
    dict(root=33 + 12, tones=[57, 60, 64, 69]),   # Am
    dict(root=29 + 12, tones=[53, 57, 60, 65]),   # F
    dict(root=36 + 12, tones=[55, 60, 64, 67]),   # C
    dict(root=31 + 12, tones=[55, 59, 62, 67]),   # G
]
NBARS = int(np.ceil(DUR / BAR))

def level(t, pts):
    xs, ys = zip(*pts)
    return np.interp(t, xs, ys)

# ---------- pad ----------
def pad(freqs, dur):
    n = int((dur + 1.2) * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for d in (-0.004, 0.0, 0.004):
            ph = 2 * np.pi * f * (1 + d) * t
            for h in range(1, 7):
                x += np.sin(h * ph + h) / (h ** 1.6)
    x *= env_adsr(n, 0.9, 1.1)
    return x / (len(freqs) * 3)

for b in range(NBARS):
    t0 = b * BAR
    c = CH[b % 4]
    g = float(level(t0, [(0, .55), (5, .8), (45.5, 1.0)]))
    p = pad([mtof(m) for m in c['tones']], BAR)
    add_st(p, t0 - 0.2, 0.55 * g, 0.55 * g, wet=0.9)

# ---------- bajo ----------
for b in range(NBARS):
    t0 = b * BAR
    if t0 < 5 - 0.01: continue
    c = CH[b % 4]; f = mtof(c['root'] - 12)
    n = int(BAR * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(8):                      # corcheas con acento
        s = int(k * BEAT / 2 * SR)
        tt = np.arange(n - s) / SR
        e = np.exp(-tt * (5 if k % 2 == 0 else 8))
        amp = 1.0 if k % 2 == 0 else 0.55
        seg = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(4 * np.pi * f * tt)) * e * amp
        seg = seg[: int(BEAT / 2 * SR * 1.6)]
        x[s:s + len(seg)] += seg
    add_st(x, t0, 0.33, 0.33)

# ---------- arpegio ----------
PAT = [0, 2, 3, 2, 4, 3, 2, 1]
for b in range(NBARS):
    c = CH[b % 4]
    tones = [c['tones'][0] + 12, c['tones'][1] + 12, c['tones'][2] + 12, c['tones'][0] + 24, c['tones'][1] + 24]
    for k, idx in enumerate(PAT):
        t0 = b * BAR + k * BEAT / 2
        if t0 < 2.0 or t0 > 51: continue
        f = mtof(tones[idx])
        n = int(1.0 * SR); t = np.arange(n) / SR
        x = (np.sin(2 * np.pi * f * t) * np.exp(-t * 6.5) + 0.32 * np.sin(4 * np.pi * f * t) * np.exp(-t * 10)
             + 0.12 * np.sin(6 * np.pi * f * t) * np.exp(-t * 14))
        g = float(level(t0, [(2, .25), (5, .55), (11, .75), (45.5, 1.0)]))
        pan = 0.5 + 0.3 * np.sin(k * 1.7 + b)
        add_st(x * 0.22 * g, t0, 1 - pan, pan, wet=0.55)

# ---------- percusión ----------
def kick():
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 48 + 90 * np.exp(-t * 22)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 8.5) * 0.95

def hat():
    n = int(0.09 * SR)
    x = rng.standard_normal(n); x = np.diff(x, prepend=0)
    return x * np.exp(-np.arange(n) / SR * 55) * 0.25

K = kick(); H = hat()
nbeats = int(DUR / BEAT)
for i in range(nbeats):
    t0 = i * BEAT
    if 11 <= t0 < 51:
        kg = float(level(t0, [(11, .35), (18, .9)]))
        if t0 >= 18 or i % 2 == 0:
            add_st(K * kg, t0, 0.8, 0.8)
    if 18 <= t0 < 50:
        add_st(H, t0 + BEAT / 2, 0.45, 0.55)

# ---------- whooshes y golpe final ----------
def whoosh(dur=1.0, peak=0.5):
    n = int((dur + 0.3) * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    x = fft_filter(x, lo=500, hi=7000)
    e = np.where(t < dur, (t / dur) ** 2.4, np.exp(-(t - dur) * 12))
    return x * e * peak

for tb in (5, 11, 18, 24, 29.5, 34.5, 41.5):
    w = whoosh(0.85, 0.5)
    add_st(w, tb - 0.85, 0.5, 0.5, wet=0.4)

# golpe en el logo final (45.5 s)
w = whoosh(1.4, 0.8); add_st(w, 45.5 - 1.4, 0.55, 0.55, wet=0.5)
n = int(3.0 * SR); t = np.arange(n) / SR
boom = np.sin(2 * np.pi * np.cumsum(32 + 70 * np.exp(-t * 6)) / SR) * np.exp(-t * 1.7)
add_st(boom, 45.5, 0.9, 0.9)
crash = fft_filter(rng.standard_normal(int(3.0 * SR)), lo=3000) * np.exp(-np.arange(int(3.0 * SR)) / SR * 1.8)
add_st(crash * 0.25, 45.5, 0.5, 0.5, wet=0.6)
# campana brillante al arrancar el logo (0.2 s)
for k, m in enumerate((81, 88)):
    f = mtof(m); n = int(2.5 * SR); t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t * 2.2)
    add_st(x * 0.12, 0.25 + k * 0.18, 0.5, 0.5, wet=0.9)

# ---------- reverb por convolución ----------
irn = int(2.2 * SR); ti = np.arange(irn) / SR
def ir(seed):
    r = np.random.default_rng(seed).standard_normal(irn) * np.exp(-ti * 2.3)
    r = fft_filter(r, lo=150, hi=7000)
    r[: int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
    return r / np.sqrt(np.sum(r ** 2))
size = 1 << int(np.ceil(np.log2(N + irn)))
def conv(x, h):
    return np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(h, size), size)[:N]
L += conv(WL, ir(1)) * 0.55
R += conv(WR, ir(2)) * 0.55

# ---------- master ----------
t = np.arange(N) / SR
fade = np.minimum(1, t / 1.2) * np.minimum(1, np.maximum(0, (DUR - t) / 2.2))
L *= fade; R *= fade
peak = max(np.abs(L).max(), np.abs(R).max())
L, R = L / peak * 1.5, R / peak * 1.5
L, R = np.tanh(L), np.tanh(R)               # saturación suave
peak = max(np.abs(L).max(), np.abs(R).max())
L, R = L / peak * 0.89, R / peak * 0.89

out = sys.argv[1]
pcm = (np.stack([L, R], 1) * 32767).astype('<i2')
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
rms = lambda a, b: float(np.sqrt(np.mean(L[int(a * SR):int(b * SR)] ** 2)))
print('ok', out, ' rms 0-5: %.3f  11-18: %.3f  30-40: %.3f  46-50: %.3f' % (rms(0, 5), rms(11, 18), rms(30, 40), rms(46, 50)))
