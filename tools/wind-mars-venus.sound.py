# Original bed for "Mars storm vs Venus breeze" (40.9 s). Soft low pads, a low-passed wind rumble (strong for the storms,
# slow and heavy for Venus), low thumps when each push meter fills and at the answer, low whooshes on camera moves. No beeps, hiss or bright tones.
# usage: python3 wind-mars-venus.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 40.9; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(61)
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
def pad(freqs, t0, t1, amp, fc=750):
    n0, n1 = int(t0 * SR), int(min(t1, D) * SR); tt = np.arange(n1 - n0) / SR; s = np.zeros(n1 - n0)
    for f in freqs:
        for det in (-.2, .2):
            x = (tt * (f + det)) % 1.0; s += (2 * x - 1) * .5
    s = lp(s, fc, 2); e = np.minimum(1, tt / .6) * np.minimum(1, (tt[-1] - tt) / .6)
    out = np.zeros(N); out[n0:n1] = s * e * amp; return out
P = pad([73.42, 110.0, 146.83], 0, 5.8, .05) + pad([65.41, 98.0, 130.81], 5.5, 10.4, .05, 650) + pad([69.3, 103.83, 138.59], 10.1, 20.7, .05, 650)
P += pad([61.74, 92.5, 123.47], 20.4, 26.1, .05, 600) + pad([55.0, 82.41, 110.0], 25.8, 30.6, .055, 450) + pad([73.42, 110.0, 146.83], 30.0, D, .05, 750)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .4), (2, .14)]:
    add(env([(0, .3), (25.8, .3), (30.0, .7), (30.8, .3), (40.9, .3)]) * a * np.sin(2 * np.pi * 41.2 * m * t + m), 0)
# wind: gusty low-passed noise; storms (Earth, Mars) faster gusts, Venus slow heavy swell
g1 = lp(rng.standard_normal(N), 2.5, 2); g1 = 0.6 + 0.4 * g1 / np.abs(g1).max()
wind = lp(rng.standard_normal(N), 380) * g1
lvl = env([(0, .9), (2.5, .9), (3.6, .45), (5.0, .45), (5.9, .95), (9.8, .95), (10.7, .8), (20.1, .8), (21.0, .25), (34.0, .25), (35.1, .4), (40.0, .4), (40.9, .9)])
add(wind * lvl * .9, -.35); add(np.roll(wind, 1300) * lvl * .9, .35)
g2 = 0.5 + 0.5 * np.sin(2 * np.pi * 0.23 * t) ** 2
heavy = lp(rng.standard_normal(N), 140) * g2 * env([(0, 0), (20.1, 0), (21.0, .8), (34.0, .8), (35.1, .2), (40.9, 0)])
add(heavy * 1.1, 0)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
thump(8.8, .45); thump(17.9, .4); thump(30.2, .8); thump(34.3, .45)
def whoosh(tc, amp, dur=.9):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 700); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
for tc, a in [(3.0, .35), (5.45, .35), (10.25, .3), (20.55, .3), (34.55, .4), (40.25, .3)]: whoosh(tc, a)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
