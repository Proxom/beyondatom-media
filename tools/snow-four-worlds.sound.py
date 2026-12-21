# Original bed for "Snow on 4 worlds" (41.7 s). Soft low wintry pads (no bells or chimes), a faint low-passed "snowfall" hush,
# low whooshes on each zoom, a soft low thump on each new world and a bigger one at the answer. No beeps, hiss or bright tones.
# usage: python3 snow-four-worlds.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 41.7; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(83)
L = np.zeros(N); R = np.zeros(N)
def env(points):
    ts, vs = zip(*points); return np.interp(t, ts, vs)
def lp(x, fc, order=4):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / np.sqrt(1 + (f / fc) ** (2 * order)); return np.fft.irfft(X, len(x))
def add(sig, pan=0.0, i0=0):
    a = (pan + 1) * np.pi / 4
    if i0 < 0: sig = sig[-i0:]; i0 = 0
    n = min(len(sig), N - i0)
    if n <= 0: return
    L[i0:i0 + n] += sig[:n] * np.cos(a); R[i0:i0 + n] += sig[:n] * np.sin(a)
def pad(freqs, t0, t1, amp, fc=700):
    n0, n1 = int(t0 * SR), int(min(t1, D) * SR); tt = np.arange(n1 - n0) / SR; s = np.zeros(n1 - n0)
    for f in freqs:
        for det in (-.18, .18):
            x = (tt * (f + det)) % 1.0; s += (2 * x - 1) * .5
    s = lp(s, fc, 2); e = np.minimum(1, tt / .7) * np.minimum(1, (tt[-1] - tt) / .7)
    out = np.zeros(N); out[n0:n1] = s * e * amp; return out
# D minor-ish winter progression, one chord per world
P = pad([73.42, 110.0, 174.61], 0, 4.9, .05) + pad([58.27, 87.31, 146.83], 4.5, 10.0, .05, 650) + pad([65.41, 98.0, 155.56], 9.6, 19.1, .05, 600)
P += pad([55.0, 82.41, 130.81], 18.7, 28.3, .05, 600) + pad([69.3, 103.83, 164.81], 27.9, 34.9, .05, 550) + pad([73.42, 110.0, 174.61], 34.7, D, .055, 750)
add(P, -.25); add(np.roll(P, 1100), .25)
for m, a in [(1, .35), (2, .12)]:
    add(env([(0, .3), (34.6, .3), (35.0, .75), (36.0, .35), (41.7, .3)]) * a * np.sin(2 * np.pi * 36.7 * m * t + m), 0)
# soft snowfall hush (heavily low-passed noise with slow swell)
sw = 0.6 + 0.4 * np.sin(2 * np.pi * t / D * 3) ** 2
hush = lp(rng.standard_normal(N), 300) * sw * env([(0, .5), (27.8, .5), (28.4, .25), (38.3, .25), (38.9, .5), (41.7, .5)])
add(hush * .55, -.4); add(np.roll(hush, 2000) * .55, .4)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
for t0 in (4.85, 10.0, 19.1, 28.3): thump(t0, .35)
thump(34.95, .8); thump(38.85, .35)
def whoosh(tc, amp, dur=.9):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 650); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
for tc, a in [(4.6, .35), (9.5, .35), (18.6, .35), (27.8, .35), (31.8, .25), (38.3, .35)]: whoosh(tc, a)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
