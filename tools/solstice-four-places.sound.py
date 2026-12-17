# Original bed for "solstice: same day, 4 places" (37.4 s). Soft low pads that warm up through the day, a low swell at the results board,
# low thumps at Tromso noon, London sunset and the Sydney reveal, low whooshes on card changes. No beeps or bright tones.
# usage: python3 solstice-four-places.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 37.4; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(1221)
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
P = pad([73.42, 110.0, 146.83], 0, 8.6, .05) + pad([65.41, 98.0, 130.81], 8.3, 13.6, .05, 600) + pad([61.74, 92.5, 123.47], 13.3, 20.6, .05, 650)
P += pad([73.42, 110.0, 146.83], 20.3, 27.2, .055, 800) + pad([55.0, 82.41, 110.0], 26.9, 33.2, .05, 650) + pad([73.42, 110.0, 146.83], 32.9, D, .05, 750)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .4), (2, .14)]:
    add(env([(0, .3), (20.4, .3), (25.0, .6), (26.0, .3), (37.4, .3)]) * a * np.sin(2 * np.pi * 41.2 * m * t + m), 0)
rum = lp(rng.standard_normal(N), 200) * env([(0, .1), (8.6, .3), (9.6, .12), (20.4, .12), (24.6, .45), (25.4, .15), (27.0, .25), (33, .12), (37.4, .1)])
add(rum * .6, -.3); add(np.roll(rum, 700) * .6, .3)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
thump(8.9, .45); thump(13.6, .4); thump(20.6, .35); thump(24.9, .7); thump(27.1, .4)
def whoosh(tc, amp, dur=.9):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 700); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
for tc, a in [(4.2, .3), (8.4, .3), (13.4, .3), (16.5, .3), (20.4, .4), (27.0, .4), (33.0, .3), (35.4, .3)]: whoosh(tc, a)
whoosh(37.35, .3, .5); whoosh(0.0, .25, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
