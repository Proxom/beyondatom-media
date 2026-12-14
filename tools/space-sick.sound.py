# Original bed for "Would You Get Sick in Space?" (39.8 s): soft low pads with a slow queasy pitch wobble while the astronaut is sick,
# a steadier pad after the brain adapts, low thumps on the tilt, the mismatch and the answer, low whooshes on scene changes.
# No beeps, chimes or bright tones: everything sits below ~1.5 kHz before the master low-pass.
# usage: python3 space-sick.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 39.8; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(1412)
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
P = (pad([58.27, 87.31, 116.54], 0, 9.4, .05, 650, .012) + pad([55.0, 82.41, 110.0, 130.81], 9.0, 17.8, .045, 600)
     + pad([51.91, 77.78, 103.83], 17.4, 23.0, .05, 550) + pad([58.27, 87.31, 116.54, 138.59], 22.6, 29.4, .05, 650, .018)
     + pad([65.41, 98.0, 130.81, 164.81], 29.0, 33.6, .05, 750) + pad([58.27, 87.31, 116.54], 33.2, 37.4, .045, 650, .012)
     + pad([65.41, 98.0, 130.81], 37.0, D, .05, 700) )
add(P, -.25); add(np.roll(P, 900), .25)
for m, a in [(1, .35), (2, .12)]:
    add(env([(0, .3), (D, .3)]) * a * np.sin(2 * np.pi * 41.2 * m * t + m), 0)
rum = lp(rng.standard_normal(N), 200) * env([(0, .15), (17.4, .15), (17.9, .35), (22.5, .3), (23, .15), (25.7, .15), (26, .4), (29, .15), (D, .15)]); add(rum * .5, -.3); add(np.roll(rum, 700) * .5, .3)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
thump(13.4, .5); thump(25.8, .6); thump(30.9, .75); thump(29.0, .3); thump(29.9, .3)
def whoosh(tc, amp, dur=.9):
    n = int(dur * SR); w = lp(rng.standard_normal(n), 700); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, -.4, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, .4, int((tc - dur / 2) * SR))
whoosh(9.2, .45, 1.2); whoosh(17.5, .4, 1.0); whoosh(22.7, .4, 1.0); whoosh(33.3, .45, 1.0); whoosh(37.1, .35); whoosh(39.55, .4); whoosh(0.0, .3, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
