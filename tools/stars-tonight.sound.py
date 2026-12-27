# Original bed for "How many stars can you see tonight?" (40.6 s). Soft low pads, a low drone,
# low whooshes on the probe passes and cuts, a low riser under the race, low thumps on the reveals. No beeps, hiss or bright tones.
# usage: python3 stars-tonight.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 40.6; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(271)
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
P = pad([55.0, 82.41, 110.0], 0, 8.2, .05, 600) + pad([65.41, 98.0, 130.81], 7.9, 15.8, .05, 650) + pad([58.27, 87.31, 116.54], 15.5, 20.6, .05, 600)
P += pad([51.91, 77.78, 103.83], 20.3, 27.5, .05, 550) + pad([55.0, 82.41, 110.0], 27.2, 34.6, .055, 600) + pad([49.0, 73.42, 98.0], 34.3, 37.2, .05, 550)
P += pad([55.0, 82.41, 110.0], 36.9, D, .05, 600)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .35), (2, .12)]:
    add(env([(0, .35), (15.5, .35), (20, .6), (21, .35), (29.6, .35), (33, .6), (34, .35), (D, .35)]) * a * np.sin(2 * np.pi * 36.7 * m * t + m), 0)
drone = lp(rng.standard_normal(N), 160) * env([(0, .6), (15.5, .6), (20, .8), (34.3, .8), (37.5, .6), (D, .6)])
add(drone * .7, -.3); add(np.roll(drone, 1700) * .7, .3)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
for t0, a in [(1.3, .2), (2.2, .2), (3.1, .2), (8.0, .75), (12.3, .45), (15.55, .4), (20.4, .4), (27.2, .35), (29.6, .3), (32.9, .7), (34.35, .55), (36.9, .35)]: thump(t0, a)
def whoosh(tc, amp, dur=1.2, fc=650):
    n = int(dur * SR); w = lp(rng.standard_normal(n), fc); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
for tc, a in [(0.5, .4), (8.0, .3), (15.55, .4), (20.4, .35), (27.2, .35), (34.35, .4), (39.6, .3), (40.4, .3)]: whoosh(tc, a, .9)
# city riser: low filtered noise and a slow upward glide while the glow rises, 15.6 -> 20.0
n0, n1 = int(15.6 * SR), int(20.0 * SR); tt = np.arange(n1 - n0) / SR; k = tt / tt[-1]
r = lp(rng.standard_normal(n1 - n0), 450) * (k ** 2) * 1.2 + np.sin(2 * np.pi * np.cumsum(50 + 40 * k ** 2) / SR) * .22 * k
r *= np.minimum(1, (tt[-1] - tt) / .3)
add(r * .7, -.2, n0); add(np.roll(r, 700) * .7, .2, n0)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
