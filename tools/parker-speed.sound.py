# Original bed for "Fastest thing ever built: London to New York" (38.8 s). Soft low pads, a low drone,
# low whooshes on the probe passes and cuts, a low riser under the race, low thumps on the reveals. No beeps, hiss or bright tones.
# usage: python3 parker-speed.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 38.8; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(97)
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
P = pad([65.41, 98.0, 130.81], 0, 5.1, .05) + pad([58.27, 87.31, 116.54], 4.8, 13.2, .05, 600) + pad([69.3, 103.83, 138.59], 12.9, 18.7, .05, 650)
P += pad([73.42, 110.0, 146.83], 18.4, 22.4, .055, 700) + pad([65.41, 98.0, 130.81], 22.1, 27.9, .05, 650) + pad([55.0, 82.41, 110.0], 27.6, 33.0, .055, 550)
P += pad([61.74, 92.5, 123.47], 32.7, D, .05, 650)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .35), (2, .12)]:
    add(env([(0, .35), (18.5, .35), (22.1, .7), (23.5, .35), (D, .35)]) * a * np.sin(2 * np.pi * 36.7 * m * t + m), 0)
drone = lp(rng.standard_normal(N), 160) * env([(0, .6), (4.8, .6), (5.4, .45), (27.3, .45), (27.9, .7), (D, .6)])
add(drone * .7, -.3); add(np.roll(drone, 1700) * .7, .3)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
for t0, a in [(5.15, .4), (10.5, .4), (13.0, .45), (15.05, .25), (15.8, .25), (16.55, .25), (22.1, .85), (25.4, .4), (28.4, .55), (31.9, .45), (36.0, .3)]: thump(t0, a)
def whoosh(tc, amp, dur=1.2, fc=650):
    n = int(dur * SR); w = lp(rng.standard_normal(n), fc); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
for tc, a in [(0.25, .35), (3.4, .4), (4.85, .45), (27.6, .45), (28.4, .35), (31.8, .35), (35.2, .3), (38.45, .3)]: whoosh(tc, a, .9)
# race riser: low filtered noise and a slow upward glide, 18.5 -> 22.1
n0, n1 = int(18.5 * SR), int(22.15 * SR); tt = np.arange(n1 - n0) / SR; k = tt / tt[-1]
r = lp(rng.standard_normal(n1 - n0), 500) * (k ** 2) * 1.6 + np.sin(2 * np.pi * np.cumsum(55 + 55 * k ** 2) / SR) * .25 * k
r *= np.minimum(1, (tt[-1] - tt) / .05)
add(r * .8, -.2, n0); add(np.roll(r, 700) * .8, .2, n0)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
