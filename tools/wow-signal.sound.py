# Original bed for "What Sent This 72-Second Signal From Space?" (wow-signal, 39.2 s; template sky-2027.sound.py).
# Dark mystery pads, low thumps on each scene change and on the spoken "Wow!", a low 55 Hz swell that rises and falls with the 72-second pass,
# a soft low rumble (radio static far below 1 kHz) under the sky scenes, a deep hit + whoosh on the magnetar flare, a low whoosh on the loop.
# No beeps, chimes, crackles or bright tones: everything sits below ~1.5 kHz before the master low-pass.
# usage: python3 wow-signal.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 39.2; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(1977)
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

P = pad([55.0, 82.41, 130.81], 0, 7.9, .05, 650) + pad([49.0, 73.42, 116.54], 7.4, 11.8, .05, 650) + pad([58.27, 87.31, 138.59], 11.3, 18.9, .05, 650)
P += pad([65.41, 98.0, 155.56], 18.4, 24.4, .05, 700) + pad([51.91, 77.78, 123.47], 23.9, 29.1, .05, 600) + pad([46.25, 69.3, 110.0, 164.81], 28.6, 36.6, .055, 600) + pad([55.0, 82.41, 130.81], 36.1, D, .05, 650)
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .35), (2, .12)]:
    add(env([(0, .3), (D, .3)]) * a * np.sin(2 * np.pi * 36.7 * m * t + m), 0)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
thump(6.55, .7, 80, 40, 2.0)
for t0 in (7.6, 11.5, 18.65, 24.1, 28.85, 36.3): thump(t0, .5)
# signal pass swell (bell, 12-17.5 s), slow 2 Hz throb
add(env([(0, 0), (11.9, 0), (14.7, 1), (17.5, 0), (D, 0)]) * .22 * np.sin(2 * np.pi * 55.0 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 2.0 * t)), 0)
# spike moment on the spectrum (19.7 s)
thump(19.7, .45, 70, 38, 1.8)
# low rumble under the sky scenes
rum = lp(rng.standard_normal(N), 260) * 1.2
add(rum * env([(0, 0), (11.2, 0), (11.8, 1), (18.4, 1), (18.9, 0), (23.9, 0), (24.4, 1), (28.6, 1), (29.1, 0), (D, 0)]) * .5, 0)
def whoosh(tc, amp, dur=.9, pan=0):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 600); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, pan - .3, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, pan + .3, int((tc - dur / 2) * SR))
# magnetar flare: deep hit + long whoosh, cloud glow swell
thump(30.5, .85, 65, 30, 2.8); whoosh(31.3, .45, 2.0)
add(env([(0, 0), (31.4, 0), (32.7, 1), (34.2, 0), (D, 0)]) * .16 * np.sin(2 * np.pi * 73.42 * t), 0)
for k in range(5): whoosh(24.5 + k * 0.7, .08, .5, rng.uniform(-.5, .5))
whoosh(7.55, .2, .7); whoosh(11.45, .2, .7); whoosh(18.6, .2, .7); whoosh(28.8, .2, .7)
whoosh(39.0, .45); whoosh(0.0, .3, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
