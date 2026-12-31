# Original bed for "What Does Space Smell Like?" (space-smell, 33.4 s; template wow-signal.sound.py).
# Dark mystery pads, low thumps on each scene change and on the spoken "Wow!", a low 55 Hz swell that rises and falls with the 72-second pass,
# a soft low rumble (radio static far below 1 kHz) under the sky scenes, a deep hit + whoosh on the magnetar flare, a low whoosh on the loop.
# No beeps, chimes, crackles or bright tones: everything sits below ~1.5 kHz before the master low-pass.
# usage: python3 wow-signal.sound.py bed.wav
import numpy as np, wave, sys
SR = 48000; D = 33.4; N = int(SR * D); t = np.arange(N) / SR
rng = np.random.default_rng(2002)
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


# warm, curious pads (major-ish), one chord per scene; no bright tones
P = pad([55.0, 82.41, 138.59], 0, 5.3, .05, 650) + pad([61.74, 92.5, 146.83], 4.8, 11.4, .05, 650) + pad([65.41, 98.0, 164.81], 10.9, 18.6, .05, 700)
P += pad([49.0, 73.42, 123.47], 18.1, 22.1, .05, 600) + pad([58.27, 87.31, 146.83], 21.6, 30.8, .05, 650) + pad([55.0, 82.41, 138.59], 30.3, D, .05, 650)
add(P, -.25); add(np.roll(P, 900), .25)
add(env([(0, .25), (D, .25)]) * .3 * np.sin(2 * np.pi * 41.2 * t), 0)
def thump(t0, amp, f0=90, f1=45, dur=1.4, pan=0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt / .08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur / 5)); s += lp(rng.standard_normal(n), 400) * 2.0 * np.exp(-tt / .03)
    add(s * amp, pan, int(t0 * SR))
def whoosh(tc, amp, dur=.9, pan=0, fc=600):
    n = int(dur * SR); w = lp(rng.standard_normal(n), fc); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    add(w * e * amp * 2.5, pan - .3, int((tc - dur / 2) * SR)); add(np.roll(w, 500) * e * amp * 2.5, pan + .3, int((tc - dur / 2) * SR))
for t0 in (5.0, 11.1, 18.3, 21.8, 30.5): thump(t0, .5); whoosh(t0 - .05, .2, .7)
# airlock refills: long, low air rush (low-passed, no hiss)
whoosh(8.3, .5, 2.6, 0, 500)
# card pops (soft, low)
for t0 in (11.25, 12.3, 13.1, 14.35): thump(t0, .35, 110, 60, .9)
thump(19.6, .55, 75, 35, 2.0)   # gunpowder
# atoms stick: tiny low taps; O2 drift; ozone forms (low swell)
for i in range(6): thump(22.25 + i * .22 + 1.0, .16, 130, 70, .5, -.5 + i * .2)
for i in range(6): whoosh(25.0 + i * .25 + .8, .06, .9, -.5 + i * .2)
add(env([(0, 0), (27.6, 0), (28.6, 1), (30.3, 0), (D, 0)]) * .16 * np.sin(2 * np.pi * 73.42 * t), 0)
thump(28.1, .3, 90, 45, 1.6)
whoosh(33.2, .4); whoosh(0.0, .3, .5)
mx = np.stack([L, R], 1); mx /= np.abs(mx).max() * 1.12
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
