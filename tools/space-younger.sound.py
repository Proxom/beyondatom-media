# Original bed for "Does Space Make You Younger?" (40.8 s): soft low pads, a slow low "tick" pulse (soft low thuds, no clicks) under the clocks,
# low thumps on the reveals (speed wins, 0.009 s, 0.027 s, 111 years), low whooshes on scene changes.
# No beeps, chimes or bright tones: everything sits below ~1.5 kHz before the master low-pass.
# usage: python3 space-younger.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 40.8; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(1812)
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
def pad(freqs, t0, t1, amp, fc=700, wob=0.0):
    n0, n1 = int(t0 * SR), int(min(t1, D) * SR); tt = np.arange(n1 - n0) / SR; s = np.zeros(n1 - n0)
    w = 1 + wob * np.sin(2 * np.pi * 0.35 * tt)
    for f in freqs:
        for det in (-.2, .2):
            ph = np.cumsum((f + det) * w) / SR; x = ph % 1.0; s += (2 * x - 1) * .5
    s = lp(s, fc, 2); e = np.minimum(1, tt / .6) * np.minimum(1, (tt[-1] - tt) / .6)
    out = np.zeros(N); out[n0:n1] = s * e * amp; return out
P = (pad([55.0, 82.41, 110.0, 130.81], 0, 8.3, .05, 650) + pad([58.27, 87.31, 116.54, 138.59], 7.9, 16.9, .05, 650)
     + pad([51.91, 77.78, 103.83, 130.81], 16.5, 20.4, .05, 600) + pad([55.0, 82.41, 110.0], 20.0, 25.6, .045, 600)
     + pad([65.41, 98.0, 130.81, 164.81], 25.3, 30.3, .05, 750) + pad([58.27, 87.31, 116.54], 29.9, 35.9, .05, 650)
     + pad([49.0, 73.42, 98.0, 123.47], 35.5, 40.1, .05, 600) + pad([55.0, 82.41, 110.0, 130.81], 39.7, D, .05, 650))
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .35), (2, .12)]:
    add(env([(0, .3), (D, .3)]) * a * np.sin(2 * np.pi * 41.2 * m * t + m), 0)
rum = lp(rng.standard_normal(N), 200) * env([(0, .15), (35.6, .15), (36, .35), (39.6, .35), (40, .15), (D, .15)]); add(rum * .5, -.3); add(np.roll(rum, 700) * .5, .3)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
# soft low clock pulse under the clock scenes (a low thud each second, no click)
for tk in np.arange(13.0, 16.6, 1.0): thump(tk, .18, 70, 50, .5)
for tk in np.arange(20.6, 25.3, 1.0): thump(tk, .16, 70, 50, .5)
thump(19.0, .55); thump(26.9, .75); thump(33.8, .6); thump(39.4, .8)
def whoosh(tc, amp, dur=.9):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 700); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
whoosh(8.1, .45, 1.2); whoosh(12.9, .3, .8); whoosh(16.8, .35, .9); whoosh(20.2, .4, 1.0); whoosh(30.1, .35); whoosh(35.8, .45, 1.1); whoosh(40.5, .4); whoosh(0.0, .3, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
