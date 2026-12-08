import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "One day, in four places. Where does space radiation hit you the hardest?",
 'l2': "On Earth, the air and the magnetic field protect you.",
 'l3': "One day on the space station? About three months of Earth radiation.",
 'l4': "Mars: about two and a half months.",
 'l5': "And one day on the Moon? Guess: one, three, or five months?",
 'l6': "Over five months, in a single day!",
 'l7': "No air, no magnetic field. Nothing shields you from the cosmic rays.",
 'l8': "One week there is over three years on Earth. Would you go?",
}
for n, s in L.items():
    a, sr = k.create(s, voice='am_michael', speed=1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
