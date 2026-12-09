import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Could Jupiter ever become a star? Guess how many Jupiters it would take. Two, ten, or eighty?",
 'l2': "Let's pile them on.",
 'l3': "Strange: it gets much heavier, but it barely gets any bigger.",
 'l4': "Thirteen Jupiters: a brown dwarf. More than a planet, but still not a star.",
 'l5a': "Keep going.",
 'l5b': "Thirty.",
 'l5c': "Fifty.",
 'l5d': "Seventy...",
 'l6': "About eighty! Now its core pressure is high enough for fusion. A star is born!",
 'l7': "And the Sun is still thirteen times heavier.",
}
for n, s in L.items():
    a, sr = k.create(s, voice='am_michael', speed=1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
