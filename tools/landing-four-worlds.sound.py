# Original bed for "Landing on 4 Worlds: Which Takes Longest?" (30.2 s; template horizon-four-worlds.sound.py). Calm space pads that change chord
# with each world card (3.8, 7.4, 12.1, 15.1, 18.9, 24.4 s), a low thump on each landing (Mars 6.6, Moon 10.2, Earth 13.8, Titan 24.4 s, biggest),
# a soft low pulse while the Titan guess is open, low whooshes on the loop. No beeps, chimes or bright tones: everything below ~1.5 kHz before the master low-pass.
# usage: python3 landing-four-worlds.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 30.2; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(412)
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
P = pad([73.42, 110.0, 146.83], 0, 4.0, .05) + pad([65.41, 98.0, 130.81, 164.81], 3.6, 7.6, .05) + pad([82.41, 123.47, 164.81], 7.2, 12.3, .05, 700)
P += pad([61.74, 92.5, 123.47, 185.0], 11.9, 15.3, .05, 650) + pad([55.0, 82.41, 110.0, 130.81], 14.9, 19.1, .05, 600)
P += pad([58.27, 87.31, 116.54, 146.83], 18.7, 24.6, .05, 620) + pad([73.42, 110.0, 146.83, 196.0], 24.2, D, .05, 700)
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
# low rumble of the entries in the first seconds (fades out)
rum = lp(rng.standard_normal(N), 180) * env([(0, .0), (.15, .9), (3.5, .5), (6.5, 0), (D, 0)]) * 1.6
add(rum, -.1); add(np.roll(rum, 700), .1)
for t0, a, p in ((6.6, .5, -.3), (10.2, .5, -.6), (13.8, .55, .2)): thump(t0, a, pan=p)
thump(24.42, .8, pan=.5)
for tc in (3.8, 7.4, 12.1, 15.1, 18.9): whoosh(tc, .22, .8)
for k in range(7):  # soft low pulse while the guess is open
    n = int(.35 * SR); tt = np.arange(n) / SR; add(np.sin(2 * np.pi * 55 * tt) * np.exp(-tt / .1) * .35, 0, int((15.3 + k * 0.5) * SR))
whoosh(30.05, .4); whoosh(0.0, .3, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
