import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "How many stars can you see on a clear, dark night? Two hundred, two thousand, or twenty thousand?",
 'l2': "From a truly dark place: about two thousand at once.",
 'l3': "Never twenty thousand. The whole sky has only about nine thousand stars bright enough for your eyes.",
 'l4': "Now add city lights. The sky starts to glow, and the faint stars vanish first.",
 'l5': "And night skies are getting brighter: almost ten percent a year, in more than fifty thousand reports from stargazers.",
 'l6': "At that rate, a child born where two hundred fifty stars are visible would see only about one hundred by age eighteen.",
 'l7': "The Milky Way is already hidden from more than one in three people. How many can you count tonight?",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.2, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
