import numpy as np, wave

SR = 44100
DUR = 69.0
N = int(SR * DUR)
t = np.arange(N) / SR
mix = np.zeros((N, 2), np.float32)

def env(n, a, r):
    e = np.ones(n, np.float32)
    a, r = int(a * SR), int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e

def add(sig, start, gain=1.0, pan=0.0):
    s = int(start * SR); e = min(N, s + len(sig)); sig = sig[:e - s] * gain
    mix[s:e, 0] += sig * (1 - pan) ** 0.5 if pan > 0 else sig
    mix[s:e, 1] += sig * (1 + pan) ** 0.5 if pan < 0 else sig

rng = np.random.default_rng(7)
def lp(x, k):  # simple one-pole lowpass
    y = np.empty_like(x); acc = 0.0
    for i in range(0, len(x)):
        acc += k * (x[i] - acc); y[i] = acc
    return y

def lp_fast(x, k):
    from scipy.signal import lfilter
    return lfilter([k], [1, -(1 - k)], x).astype(np.float32)

# ---- music bed: soft pad chords, tension in problem, lift in answer ----
def note(f, d, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * 2.003 * f * tt) + 0.25 * np.sin(2 * np.pi * 3.01 * f * tt))
    s *= (1 + 0.15 * np.sin(2 * np.pi * 0.3 * tt))
    return (s * env(n, d * 0.35, d * 0.45) * g).astype(np.float32)

def hz(m): return 440 * 2 ** ((m - 69) / 12)
problem = [[45, 52, 57, 60], [41, 48, 53, 57], [43, 50, 55, 58], [45, 52, 57, 60]]   # minor-ish, 0-18.5
answer = [[48, 55, 60, 64], [43, 50, 55, 59], [45, 52, 57, 60], [41, 48, 53, 57]]    # major, 18.5-69
def chords(seq, start, end, length):
    tt = start; i = 0
    while tt < end - 0.5:
        d = min(length + 1.0, end - tt + 0.8)
        for m in seq[i % len(seq)]:
            add(note(hz(m), d, 0.05), tt, pan=(m % 5 - 2) * 0.1)
        tt += length; i += 1
chords(problem, 0, 18.7, 4.6)
chords(answer, 18.5, 69, 4.0)

# gentle pulse in the answer (kick-ish), stops for pit stop silence moment
def kick():
    n = int(0.25 * SR); tt = np.arange(n) / SR
    f = 50 + 70 * np.exp(-tt * 30)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 14)).astype(np.float32)
k = kick()
b = 23.5
while b < 63.0:
    if not (43.4 < b < 47.2):
        add(k, b, 0.22)
    b += 0.5

# ---- sound effects ----
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def whoosh(d=0.7):
    x = noise(d); n = len(x)
    ks = np.linspace(0.02, 0.25, n // 2); ks = np.interp(np.arange(n), [0, n / 2, n - 1], [0.02, 0.25, 0.02])
    y = np.empty_like(x); acc = 0.0
    for i in range(n): acc += ks[i] * (x[i] - acc); y[i] = acc
    return y * np.sin(np.linspace(0, np.pi, n)) * 1.6
W = whoosh()
for s in (4, 13.5, 18.5, 23.5, 30, 36.5, 43.5, 50.5, 57, 63.5):
    add(W, s - 0.35, 0.18)

def thud():
    n = int(0.5 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (60 + 80 * np.exp(-tt * 25)) * tt) * np.exp(-tt * 9)
    s += lp_fast(noise(0.5), 0.15) * np.exp(-tt * 30) * 0.8
    return s.astype(np.float32)
add(thud(), 4 + 6.4 + 0.25, 0.7)               # APPROVED stamp

def paper():
    x = lp_fast(noise(0.06), 0.5); return x * np.exp(-np.arange(len(x)) / SR * 60)
for i in range(34):
    add(paper(), 4 + 0.6 + 5.4 * (i / 34) ** 0.9 + rng.uniform(0, 0.05), 0.06)

def tick():
    n = int(0.05 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1800 * tt) * np.exp(-tt * 120)).astype(np.float32)
for s in (23.5 + 2.2, 23.5 + 2.6, 23.5 + 3.0, 30 + 1.8, 30 + 2.2, 30 + 2.6):
    add(tick(), s, 0.15)

def engine(d, f0, f1, g):
    n = int(d * SR); tt = np.arange(n) / SR
    f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sign(np.sin(ph)) * 0.4 + np.sin(2 * ph) * 0.3 + lp_fast(noise(d), 0.1) * 0.3
    return (lp_fast(s.astype(np.float32), 0.08) * g).astype(np.float32)
add(engine(2.2, 80, 170, 1.0) * np.sin(np.linspace(0, np.pi, int(2.2 * SR))), 18.5 + 0.7, 0.35)   # car passes
e = engine(7.0, 150, 160, 1.0) * env(int(7 * SR), 0.4, 0.4)
add(e * (1 + 0.1 * np.sin(2 * np.pi * 6 * np.arange(len(e)) / SR)), 36.5, 0.22)  # race
for j in range(28):  # telemetry blips
    add(tick(), 36.5 + 0.3 + j * 0.24, 0.05)

def radio():
    n = int(0.12 * SR); tt = np.arange(n) / SR
    s = (np.sin(2 * np.pi * 1200 * tt) > 0).astype(np.float32) * 0.5 * np.exp(-tt * 10)
    return s
add(radio(), 43.5 + 0.2, 0.25); add(radio(), 43.5 + 0.38, 0.25)
add(lp_fast(noise(0.9), 0.4) * env(int(0.9 * SR), 0.05, 0.3), 43.5 + 0.3, 0.05)   # radio static
add(engine(1.6, 170, 40, 1.0) * env(int(1.6 * SR), 0.05, 0.5), 43.5 + 0.8, 0.3)   # car brakes in
def gun():
    x = noise(0.18) * np.exp(-np.arange(int(0.18 * SR)) / SR * 25)
    return (lp_fast(x, 0.35) + np.sin(2 * np.pi * 220 * np.arange(len(x)) / SR) * np.exp(-np.arange(len(x)) / SR * 30) * 0.4)
for i in range(3):
    add(gun(), 43.5 + 2.4 + i * 0.25, 0.35, pan=(i - 1) * 0.5)
def chime(f):
    n = int(0.6 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 6)).astype(np.float32)
for i in range(3):
    add(chime(hz(76 + [0, 4, 7][i])), 43.5 + 3.4 + i * 0.25, 0.12)
add(engine(1.2, 60, 200, 1.0) * env(int(1.2 * SR), 0.1, 0.5), 43.5 + 5.0, 0.25)  # pulls away

for i, f in enumerate((72, 76, 79)):  # 4/4 reveal
    add(chime(hz(f)), 57 + 1.5 + i * 0.4, 0.12)
add(chime(hz(84)), 63.5 + 1.25, 0.14); add(chime(hz(79)), 63.5 + 1.25, 0.1)

# master: fade in/out, normalise
mix[:, 0] *= env(N, 1.0, 3.0); mix[:, 1] *= env(N, 1.0, 3.0)
mix /= max(1e-6, np.abs(mix).max()) / 0.85
pcm = (mix * 32767).astype(np.int16)
with wave.open("sound.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
