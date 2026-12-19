import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "A Mars dust storm, or a lazy breeze on Venus: which one pushes you harder?",
 'l2': "On Earth, a ninety-seven kilometer per hour storm hits you this hard.",
 'l3': "Mars's strongest dust storms blow just as fast, but the air is only about one percent as thick.",
 'l4': "So it pushes like an eleven kilometer per hour breeze.",
 'l5': "On Venus, the surface wind is slower than a walk: three point six kilometers per hour.",
 'l6': "But that air is over fifty times thicker than ours.",
 'l7': "So it pushes like a twenty-six kilometer per hour wind. The lazy breeze wins!",
 'l8': "Thick air beats fast wind. Sorry, movies: a Mars dust storm can't knock you over.",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.16 if n == 'l1' else 1.12, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
