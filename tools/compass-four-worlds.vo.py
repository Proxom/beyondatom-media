import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Same compass on four worlds. Which one points south? The Moon, Mars, or Jupiter?",
 'l2': "On Earth, the needle points north. Our planet's churning core makes a giant magnet.",
 'l3': "The Moon has no global magnet. The needle has no direction to find.",
 'l4': "Mars lost its global magnet billions of years ago. Now the needle just follows patches of magnetic rock.",
 'l5': "And Jupiter? Imagine floating at its cloud tops.",
 'l6': "It points south!",
 'l7': "Jupiter's magnet is flipped compared with Earth's. And as a whole, it's about twenty thousand times stronger.",
 'l8': "Would you trust a compass in space?",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.14 if n == 'l1' else 1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
