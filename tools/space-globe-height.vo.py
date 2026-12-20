import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Shrink Earth down to a desk globe. How high above it is the space station?",
 'l2': "First, the air. Half of it is below five and a half kilometers. On the globe, that's about a sheet of paper.",
 'l3': "Space starts about a hundred kilometers up. That's just two point four millimeters.",
 'l4': "And the space station? About four hundred kilometers up. On the globe: one centimeter!",
 'l5': "The highest any crew has flown around Earth? Three point three centimeters.",
 'l6': "Weather satellites that stay over one spot? Eighty-four centimeters away.",
 'l7': "So space is close. The hard part is staying up there: twenty-eight thousand kilometers per hour.",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.16 if n == 'l1' else 1.12, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
