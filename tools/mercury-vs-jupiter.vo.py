import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Mercury can come almost eight times closer to us than Jupiter. So which takes longer to reach?",
 'l2': "Beppi Colombo flies to Mercury, NASA's Juno to Jupiter. Who gets there first?",
 'l4': "Juno reaches Jupiter in under five years.",
 'l5': "Beppi Colombo? Eight years! It arrived just last month.",
 'l6': "Falling toward the Sun, a probe speeds up, like a car rolling downhill. To stop at Mercury, it must brake.",
 'l7': "That takes huge amounts of fuel, so it used ion engines, and planets as brakes: nine flybys.",
 'l8': "Closer isn't faster. Would you wait eight years?",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.2, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
