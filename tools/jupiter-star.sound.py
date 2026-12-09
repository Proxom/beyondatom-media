# Original bed for "Could Jupiter Become a Star?" (35.5 s). Soft low pads, soft low thuds as the first Jupiters arrive, a low rumble that
# rises while the mass builds, a deep boom at ignition, low whooshes on scene changes. No beeps or bright tones.
# usage: python3 jupiter-star.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 35.5; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(53)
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
P = pad([73.42, 110.0, 146.83], 0, 6.5, .05) + pad([65.41, 98.0, 130.81], 6.2, 14.3, .05, 650) + pad([55.0, 82.41, 110.0], 14.0, 18.9, .055, 500)
P += pad([58.27, 87.31, 116.54], 18.6, 26.8, .055, 450) + pad([73.42, 110.0, 146.83, 220.0], 26.6, 32.2, .06, 900) + pad([73.42, 110.0, 146.83], 31.9, D, .05, 750)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .4), (2, .14)]:
    add(env([(0, .3), (18.6, .3), (26.5, .75), (27.2, .3), (35.5, .3)]) * a * np.sin(2 * np.pi * 41.2 * m * t + m), 0)
rum = lp(rng.standard_normal(N), 200) * env([(0, .1), (18.6, .12), (26.5, .7), (26.9, .25), (31.9, .2), (32.6, .12), (35.5, .1)])
add(rum * .6, -.3); add(np.roll(rum, 700) * .6, .3)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
# arrivals of the first incoming Jupiters (same timing as the scene: mass = 1 + 12 * ((t - 6.2) / 7.8) ** 1.6)
for k in range(2, 13):
    ta = 6.2 + 7.8 * ((k - 1) / 12) ** (1 / 1.6)
    thump(ta, .22 - .01 * k, 75, 40, .7, (-1) ** k * .3)
thump(14.0, .55); thump(26.6, 1.0, 110, 35, 2.6); thump(32.0, .45)
def whoosh(tc, amp, dur=.9):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 700); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
for tc, a in [(6.1, .35), (9.3, .25), (14.0, .3), (18.6, .3), (32.4, .45), (35.2, .35)]: whoosh(tc, a)
whoosh(0.0, .25, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
