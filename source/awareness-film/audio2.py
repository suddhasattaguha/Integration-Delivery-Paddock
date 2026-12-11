import numpy as np, json, wave, soundfile as sf
from scipy.signal import lfilter, resample_poly

SR = 44100
D = json.load(open("scene_durs.json")); starts = np.concatenate([[0], np.cumsum(D)[:-1]]); TOT = sum(D)
N = int(SR * TOT); mus = np.zeros(N, np.float32); vo = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
rng = np.random.default_rng(3)
def env(n, a, r):
    e = np.ones(n, np.float32); a, r = int(a * SR), int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e
def add(buf, sig, start, g=1.0):
    s = int(start * SR); e = min(N, s + len(sig)); buf[s:e] += sig[:e - s] * g
def lp(x, k): return lfilter([k], [1, -(1 - k)], x).astype(np.float32)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def note(f, d):
    n = int(d * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * 2.003 * f * tt) + 0.2 * np.sin(2 * np.pi * 3.01 * f * tt)
    return (s * env(n, d * 0.35, d * 0.45)).astype(np.float32)
def pad(seq, a, b, L):
    t, i = a, 0
    while t < b - 0.5:
        d = min(L + 1.0, b - t + 0.8)
        for m in seq[i % len(seq)]: add(mus, note(hz(m), d), t, 0.05)
        t += L; i += 1
bright = [[48, 55, 60, 64], [43, 50, 55, 59], [45, 52, 57, 60], [41, 48, 53, 57]]
dark = [[45, 52, 57, 60], [41, 48, 53, 57], [43, 50, 55, 58], [40, 47, 52, 56]]
pad(bright, 0, starts[1], 3.5)
pad(dark, starts[1], starts[5], 4.6)
pad(bright, starts[5], TOT, 4.0)
# pulse that speeds up in scene 2, drops out for the mirror
def kick():
    n = int(0.25 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(50 + 70 * np.exp(-tt * 30)) / SR) * np.exp(-tt * 14)).astype(np.float32)
k = kick(); b = starts[1]
while b < starts[3]:
    add(mus, k, b, 0.25); b += 0.6 if b < starts[2] + 6 else 0.3
# fx
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def whoosh(d=0.7):
    x = noise(d); n = len(x); y = np.empty_like(x); acc = 0.0
    ks = np.interp(np.arange(n), [0, n / 2, n - 1], [0.02, 0.25, 0.02])
    for i in range(n): acc += ks[i] * (x[i] - acc); y[i] = acc
    return y * np.sin(np.linspace(0, np.pi, n)) * 1.6
W = whoosh()
for s in starts[1:]: add(fx, W, s - 0.35, 0.15)
def engine(d, f0, f1):
    n = int(d * SR); ph = 2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / SR
    s = np.sign(np.sin(ph)) * 0.4 + np.sin(2 * ph) * 0.3 + lp(noise(d), 0.1) * 0.3
    return lp(s.astype(np.float32), 0.08) * env(n, 0.1, 0.5)
add(fx, engine(2.0, 90, 210), starts[0] + 5.0, 0.35)
add(fx, engine(D[1], 150, 158), starts[1], 0.12)
def tick(f=1800):
    n = int(0.05 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 120)).astype(np.float32)
for ts in (2.9, 3.6, 4.3): add(fx, tick(900), starts[0] + ts, 0.25)
def chime(f, d=0.8):
    n = int(d * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 5)).astype(np.float32)
for ts in (3.5, 4.8, 6.1): add(fx, chime(hz(64), 0.5), starts[1] + ts, 0.08)
add(fx, (np.sign(np.sin(2 * np.pi * 220 * np.arange(int(0.5 * SR)) / SR)) * env(int(0.5 * SR), 0.01, 0.2)).astype(np.float32),
    starts[4] + 1.6, 0.06)  # failure buzz
add(fx, chime(hz(84)), starts[5] + 5.6, 0.1); add(fx, chime(hz(79)), starts[5] + 7.6, 0.1)
# voice-over
for i in range(6):
    v, sr = sf.read(f"vo{i}.wav", dtype="float32")
    v = resample_poly(v, SR, sr).astype(np.float32)
    add(vo, v, starts[i] + 0.8, 1.0)
# duck music under voice
venv = lfilter([0.0005], [1, -0.9995], (np.abs(vo) > 0.02).astype(np.float32))
duck = 1 - 0.55 * np.clip(venv * 8, 0, 1)
mix = (mus * duck * 0.9 + fx) * 0.55 + vo / max(1e-6, np.abs(vo).max()) * 0.8
mix *= env(N, 0.5, 2.5)
mix /= max(1.0, np.abs(mix).max() / 0.95)
pcm = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
with wave.open("sound2.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print(round(TOT, 2))
