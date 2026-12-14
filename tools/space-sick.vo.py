import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Would you get sick in space? Up to seven in ten astronauts do, in their first days.",
 'l2': "Guess: how long does it last? Hours, days, or weeks?",
 'l3': "Deep in your inner ear, tiny crystals sit on a soft gel. Gravity pulls on them, so your brain always knows which way is down.",
 'l4': "In orbit, you and the crystals fall together. Weightless, they stop pressing on the hairs.",
 'l5': "Your eyes say the floor is down. Your ear says there is no down. That mismatch can make you sick.",
 'l6': "So, how long? Usually two to three days, until your brain adapts.",
 'l7': "And back on Earth, gravity can make some astronauts sick again.",
 'l8': "Would you still go?",
}
for n, s in L.items():
    a, sr = k.create(s, voice='am_michael', speed=1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
