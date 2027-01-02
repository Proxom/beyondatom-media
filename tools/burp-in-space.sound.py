# Original bed for "What Happens If You Burp in Space?" (burp-in-space, 36.4 s; template space-smell.sound.py).
# Light, curious pads (one chord per scene), low thumps on scene changes, soft low "bloop" bubbles (sine glides below 400 Hz) in the stomach scenes,
# a low gurgle on the wet burp, a long low air push under the slow-motion push, a soft low puff on the clean burp, a whoosh on lift-off and on the loop.
# No beeps, chimes, crackles or bright tones: everything sits below ~1.5 kHz before the master low-pass.
# usage: python3 burp-in-space.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 36.4; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(2701)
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



P = pad([55.0, 82.41, 138.59], 0, 3.5, .05, 650) + pad([65.41, 98.0, 164.81], 3.0, 10.1, .05, 650) + pad([58.27, 87.31, 146.83], 9.6, 14.2, .05, 650)
P += pad([61.74, 92.5, 155.56], 13.7, 19.1, .05, 650) + pad([58.27, 87.31, 146.83], 18.6, 22.6, .05, 650) + pad([65.41, 98.0, 164.81], 22.1, 25.2, .05, 650)
P += pad([73.42, 110.0, 185.0], 24.7, 32.9, .05, 700) + pad([55.0, 82.41, 138.59], 32.4, D, .05, 650)
add(P, -.25); add(np.roll(P, 900), .25)
add(env([(0, .25), (D, .25)]) * .3 * np.sin(2 * np.pi * 41.2 * t), 0)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
def whoosh(tc, amp, dur=.9, pan=0, fc=600):
    n = int(dur * SR); w = lp(rng.standard_normal(n), fc); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, pan - .3, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, pan + .3, int((tc - dur / 2) * SR))
def bloop(t0, amp, f0=180, f1=320, dur=.16, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f0 + (f1 - f0) * (tt / dur); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / dur) ** 2
    add(s * amp, pan, int(t0 * SR))
for t0 in (3.2, 9.8, 13.9, 18.8, 22.3, 24.9, 32.6): thump(t0, .45); whoosh(t0 - .05, .18, .7)
# bubbles in the stomach scenes (soft, low)
for t0 in np.arange(3.6, 8.5, .37): bloop(t0 + rng.uniform(0, .2), .10, rng.uniform(150, 220), rng.uniform(260, 360), .15, rng.uniform(-.6, .6))
for t0 in np.arange(10.4, 13.6, .45): bloop(t0 + rng.uniform(0, .25), .08, rng.uniform(140, 200), rng.uniform(220, 300), .2, rng.uniform(-.6, .6))
# Earth burp: one clean low glide ("just air")
bloop(8.75, .45, 110, 70, .55)
# wet burp: low gurgle (several wobbling glides + low noise)
for i in range(7): bloop(20.7 + i * .08, .22, rng.uniform(80, 120), rng.uniform(150, 230), .22, rng.uniform(-.3, .3))
whoosh(21.0, .25, .8, 0, 300)
# slow-motion push: long low air swell, then clean burp puff and lift-off
add(env([(0, 0), (26.0, 0), (31.0, 1), (31.9, .3), (32.8, 0), (D, 0)]) * .12 * np.sin(2 * np.pi * 49.0 * t), 0)
whoosh(28.9, .18, 5.6, 0, 350)
bloop(31.0, .5, 105, 68, .6); whoosh(31.3, .22, .6, -.2, 500)
whoosh(32.2, .45, .8)
whoosh(36.2, .35); whoosh(0.0, .3, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
