# Original bed for "How high is space? (Earth as a 30 cm globe)" (39.6 s). Soft low pads, a low space drone,
# low whooshes on every zoom, low thumps on the reveals. No beeps, hiss or bright tones.
# usage: python3 space-globe-height.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 39.6; N = int(SR * D); t = np.arange(N) / SR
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
def pad(freqs, t0, t1, amp, fc=750):
    n0, n1 = int(t0 * SR), int(min(t1, D) * SR); tt = np.arange(n1 - n0) / SR; s = np.zeros(n1 - n0)
    for f in freqs:
        for det in (-.2, .2):
            x = (tt * (f + det)) % 1.0; s += (2 * x - 1) * .5
    s = lp(s, fc, 2); e = np.minimum(1, tt / .6) * np.minimum(1, (tt[-1] - tt) / .6)
    out = np.zeros(N); out[n0:n1] = s * e * amp; return out
P = pad([65.41, 98.0, 130.81], 0, 5.0, .05) + pad([58.27, 87.31, 116.54], 4.7, 11.6, .05, 600) + pad([69.3, 103.83, 138.59], 11.3, 17.0, .05, 650)
P += pad([73.42, 110.0, 146.83], 16.7, 22.6, .05, 700) + pad([61.74, 92.5, 123.47], 22.3, 27.5, .05, 600) + pad([55.0, 82.41, 110.0], 27.2, 32.4, .055, 500)
P += pad([65.41, 98.0, 130.81], 32.1, D, .05, 750)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .35), (2, .12)]:
    add(env([(0, .3), (26.9, .3), (28.0, .65), (31.5, .65), (32.5, .3), (D, .3)]) * a * np.sin(2 * np.pi * 36.7 * m * t + m), 0)
drone = lp(rng.standard_normal(N), 160) * env([(0, .5), (4.6, .5), (5.6, .9), (10.8, .9), (11.8, .5), (D, .5)])
add(drone * .7, -.3); add(np.roll(drone, 1700) * .7, .3)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
thump(6.0, .4); thump(12.3, .4); thump(20.8, .8); thump(23.4, .4); thump(28.6, .6)
def whoosh(tc, amp, dur=1.2):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 650); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
for tc, a in [(5.0, .45), (11.4, .35), (16.8, .35), (22.3, .35), (27.2, .4), (32.1, .4), (34.0, .25), (38.6, .3)]: whoosh(tc, a)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
