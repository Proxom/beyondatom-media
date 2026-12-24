import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Why did astronauts skip on the Moon, instead of just walking?",
 'l2': "Walking is like an upside-down pendulum. You vault over your leg, and gravity pulls you back down.",
 'l3': "On Earth, past about seven kilometers an hour, you switch to a run.",
 'l4': "On the Moon, gravity is one sixth as strong. Guess: when do you switch?",
 'l5': "In real Moon-gravity flights, people switched at about five.",
 'l6': "So to go faster, they loped and skipped. In Moon-gravity tests, that's nearly as cheap as walking on Earth.",
 'l7': "Would you skip?",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.12, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
