# Original bed for "How close will asteroid Apophis pass in 2029?" (40.4 s). Soft low pads, a low space drone,
# low whooshes on every zoom, low thumps on the reveals. No beeps, hiss or bright tones.
# usage: python3 space-globe-height.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 40.4; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(2029)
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
P = pad([65.41, 98.0, 130.81], 0, 5.9, .05) + pad([58.27, 87.31, 116.54], 5.5, 12.1, .05, 600) + pad([69.3, 103.83, 138.59], 11.7, 18.7, .05, 650)
P += pad([55.0, 82.41, 110.0], 18.3, 24.7, .055, 600) + pad([61.74, 92.5, 123.47], 24.3, 29.7, .045, 550) + pad([73.42, 110.0, 146.83], 29.3, 35.2, .05, 700)
P += pad([65.41, 98.0, 130.81], 34.8, D, .05, 750)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .35), (2, .12)]:
    add(env([(0, .3), (18.4, .3), (19.4, .7), (23.5, .7), (24.4, .3), (D, .3)]) * a * np.sin(2 * np.pi * 36.7 * m * t + m), 0)
drone = lp(rng.standard_normal(N), 160) * env([(0, .9), (5.0, .9), (5.6, .5), (15.3, .5), (16.5, .9), (18.4, .9), (19.4, .5), (D, .5)])
add(drone * .7, -.3); add(np.roll(drone, 1700) * .7, .3)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
thump(5.9, .4); thump(12.1, .4); thump(19.4, .8); thump(24.6, .35); thump(30.6, .6); thump(35.1, .45)
def whoosh(tc, amp, dur=1.2):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 650); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
for tc, a in [(0.6, .45), (5.6, .35), (11.8, .35), (16.4, .45), (24.4, .35), (29.4, .35), (34.9, .45), (39.0, .3)]: whoosh(tc, a)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
