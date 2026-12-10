import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "What if Betelgeuse took the Sun's place? Guess where its surface would stop. Earth, Mars, or Jupiter?",
 'l2': "It's a red supergiant star in Orion.",
 'l3': "Now grow the Sun to its size.",
 'l4': "Mercury, gone.",
 'l5': "Venus, gone.",
 'l6': "Earth, gone.",
 'l7': "Mars, gone too!",
 'l8': "It stops past Mars. Over seven hundred times wider than the Sun.",
 'l9': "And its thin outer gas? It reaches past Jupiter.",
 'l10': "All of that is one star.",
}
for n, s in L.items():
    a, sr = k.create(s, voice='am_michael', speed=1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
