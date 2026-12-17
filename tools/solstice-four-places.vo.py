import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Same day, four places. One of them gets no sun at all. Which one?",
 'l2': "December twenty-first. In London, the Sun comes up after eight.",
 'l3': "In Tromsø, Norway, it's noon. And the Sun never rises. Just blue twilight.",
 'l4': "London's Sun is gone before four in the afternoon.",
 'l5': "Singapore, near the equator, gets about twelve hours.",
 'l6': "Tromsø: zero. London: seven hours forty-nine. And Sydney? Almost fourteen and a half hours.",
 'l7': "Same day! Earth is tilted, so the north leans away from the Sun, and the south leans toward it.",
 'l8': "How much daylight do you get today?",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n].replace('Tromsø', 'Tromso'), voice='am_michael', speed=1.14 if n == 'l1' else 1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
