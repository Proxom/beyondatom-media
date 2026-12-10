# Original bed for "What If Betelgeuse Replaced the Sun?" (34.9 s). Soft low pads, a low rumble that rises while the star grows,
# a soft deep thud each time a planet is swallowed, a boom when it stops, low whooshes on camera moves. No beeps or bright tones.
# usage: python3 betelgeuse-sun.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 34.9; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(71)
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
P = pad([65.41, 98.0, 130.81], 0, 9.6, .05, 650) + pad([55.0, 82.41, 110.0], 9.3, 19.9, .055, 500) + pad([58.27, 87.31, 116.54], 19.6, 23.4, .055, 450)
P += pad([49.0, 73.42, 98.0, 146.83], 23.0, 27.2, .06, 700) + pad([55.0, 82.41, 110.0, 164.81], 26.9, 31.6, .06, 800) + pad([65.41, 98.0, 130.81], 31.3, D, .05, 650)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .4), (2, .14)]:
    add(env([(0, .3), (9.5, .3), (22.8, .8), (23.6, .3), (34.9, .3)]) * a * np.sin(2 * np.pi * 41.2 * m * t + m), 0)
rum = lp(rng.standard_normal(N), 200) * env([(0, .12), (9.5, .14), (22.8, .75), (23.3, .25), (27.9, .2), (30.5, .35), (31.5, .15), (34.9, .1)])
add(rum * .6, -.3); add(np.roll(rum, 700) * .6, .3)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
for tq, a, p in [(12.6, .4, .3), (14.8, .45, -.3), (17.0, .55, .2), (19.6, .6, -.2)]: thump(tq, a, 85, 42, 1.2, p)
thump(23.0, 1.0, 110, 35, 2.6)
def whoosh(tc, amp, dur=.9):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 700); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
for tc, a in [(4.5, .3), (9.4, .3), (27.6, .45), (29.0, .3), (34.5, .35)]: whoosh(tc, a, 1.2 if tc in (4.5, 27.6) else .9)
whoosh(0.0, .25, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
