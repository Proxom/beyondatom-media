# Original bed for "Stand on 4 Worlds: How Close Is the Horizon?" (24.8 s; template january-2027-sky.sound.py). Calm space pads that change chord
# with each world (Earth 4.1, Mars 8.5, Moon 12.6, Bennu 15.7 s), a low whoosh on each morph, a low thump on each horizon number and on the 29 m answer (18.4 s),
# a soft low pulse while the guess is open, a low whoosh on the loop. No beeps, chimes or bright tones: everything below ~1.5 kHz before the master low-pass.
# usage: python3 horizon-four-worlds.sound.py bed.wav
# usage: python3 space-flame.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 24.8; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(331)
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
P = pad([73.42, 110.0, 146.83], 0, 4.3, .05) + pad([65.41, 98.0, 130.81, 164.81], 3.9, 8.7, .05) + pad([82.41, 123.47, 164.81], 8.3, 12.8, .05, 700)
P += pad([61.74, 92.5, 123.47, 185.0], 12.4, 18.6, .05, 650) + pad([73.42, 110.0, 146.83, 196.0], 18.2, D, .05, 700)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .4), (2, .14)]:
    add(env([(0, .3), (D, .3)]) * a * np.sin(2 * np.pi * 41.2 * m * t + m), 0)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
def whoosh(tc, amp, dur=.9, pan=0):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 600); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, pan - .3, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, pan + .3, int((tc - dur / 2) * SR))
for t0 in (5.5, 9.9, 14.0): thump(t0, .5)
thump(18.45, .75)
for tc in (3.7, 8.1, 12.2, 15.3): whoosh(tc, .32, .9)
for k in range(5):  # soft low pulse while the guess is open
    n = int(.35 * SR); tt = np.arange(n) / SR; add(np.sin(2 * np.pi * 55 * tt) * np.exp(-tt / .1) * .35, 0, int((16.0 + k * 0.5) * SR))
whoosh(24.65, .4); whoosh(0.0, .3, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
