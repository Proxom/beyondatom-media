import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Snow and ice on four worlds. On one, it's probably made of metal. Which one?",
 'l2': 'On Earth, snowflakes have six sides: frozen water locks into hexagons.',
 'l3': 'On Mars, it snows dry ice, and the flakes should be tiny cubes, smaller than a hair is wide.',
 'l4': 'Only at the poles, at night, under clouds.',
 'l5': 'On Jupiter, scientists think it hails mushballs: ammonia and water slush in a shell of ice.',
 'l6': 'No ground to land on: they sink, and vanish.',
 'l7': 'And Venus? Four hundred sixty-four degrees Celsius. But scientists think its highest mountains get a thin frost of heavy-metal compounds: lead and bismuth sulfide.',
 'l8': 'On Venus, the frost is probably heavy metal.',
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.16 if n == 'l1' else 1.12, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
