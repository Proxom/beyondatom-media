# Kokoro voice lines for "2027 Sky: 4 dates to save" (run inside wip/sky-2027/vo)
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Twenty twenty-seven: four sky dates to save. Which one turns day into night for six minutes?",
 'l2': "February sixth: a ring of fire. The Moon looks too small to cover the whole Sun.",
 'l3': "February nineteenth: Mars is opposite the Sun, up all night, with bright Jupiter nearby.",
 'l4': "May sixth: the Eta Aquariid meteors peak at new Moon. Dark skies!",
 'l5': "August second: a total solar eclipse. Near Luxor, Egypt, darkness lasts up to six minutes and twenty-three seconds.",
 'l6': "No total eclipse this long over land again until twenty-one fourteen.",
 'l7': "Which one will you watch?",
}
for n, s in L.items():
    a, sr = k.create(s, voice='am_michael', speed=1.12, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
