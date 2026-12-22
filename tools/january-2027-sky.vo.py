# Kokoro voice lines for "January 2027 Sky" (run inside wip/january-2027-sky/vo)
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "January's sky: four nights to save. Which one has the biggest Moon of the year?",
 'l2': "January third: Venus swings farthest from the Sun in our sky. A blazing morning star before sunrise.",
 'l3': "That night, the Quadrantid meteors peak, with only a thin Moon. Dark skies!",
 'l4': "January twenty-second: the closest full Moon of the year. A supermoon!",
 'l5': "And the next night, the Moon passes close to Jupiter.",
 'l6': "Which one will you watch?",
}
for n, s in L.items():
    a, sr = k.create(s, voice='am_michael', speed=1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
