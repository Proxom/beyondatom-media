import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "The fastest thing humans ever built. How long would it take from London to New York?",
 'l2': "The fastest jet ever, the SR-71: thirty-five hundred kilometers an hour.",
 'l3': "The space station: twenty-eight thousand.",
 'l4': "And NASA's Parker Solar Probe? Thirty seconds, five minutes, or thirty minutes?",
 'l5': "Twenty-nine seconds! The space station has gone just two hundred twenty-seven kilometers.",
 'l6': "Parker hit six hundred ninety-two thousand kilometers an hour, swinging past the Sun on Christmas Eve, 2024.",
 'l7': "Would you ride it?",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.15, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
