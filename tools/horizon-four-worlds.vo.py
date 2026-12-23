import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Same astronaut, four worlds. How far away is the horizon?",
 'l2': "On Earth: about four point seven kilometers. Almost three miles.",
 'l3': "Mars is smaller, so it curves away faster: three point four.",
 'l4': "On the Moon: just two point four kilometers.",
 'l5': "And on the asteroid Bennu? Guess!",
 'l6': "About twenty-nine meters. One basketball court!",
 'l7': "Which world would you stand on?",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.16 if n == 'l1' else 1.12, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
