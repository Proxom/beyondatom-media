import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "How big a helium balloon to lift you on Mars? Five, ten, or twenty-plus meters?",
 'l2': "On Earth, you plus your gear, a hundred kilos, needs a balloon five point seven meters wide.",
 'l3': "Titan's air is cold and four times denser. Three and a half meters.",
 'l4': "On Venus, the air is over fifty times denser. Just one and a half meters!",
 'l5': "And Mars? Its air is about one percent as dense as ours.",
 'l6a': "Five...",
 'l6b': "Ten...",
 'l6c': "Still growing!",
 'l7': "About twenty-four meters! Thirteen times your height.",
 'l8': "Weak gravity doesn't help: it weakens the lift just as much. Only the air counts.",
 'l9': "NASA has test-flown a balloon robot for the clouds of Venus.",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.14 if n == 'l1' else 1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
