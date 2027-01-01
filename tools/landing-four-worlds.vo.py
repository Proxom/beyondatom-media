import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Four landings on four worlds. Which one takes the longest?",
 'l2': "Mars: heat shield, parachute, rockets. About seven minutes.",
 'l3': "The Moon has no air, so only the engine can brake. Twelve and a half minutes.",
 'l4': "Earth: fire, then parachutes. About twenty minutes.",
 'l5': "And Saturn's moon Titan? Thirty minutes, one hour, or more?",
 'l6': "Its air is four times denser than ours, and gravity is weak. So it drifts down slowly.",
 'l7': "Two hours and twenty-seven minutes!",
 'l8': "Which landing would you watch?",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.16 if n in ('l1', 'l6') else 1.12, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
