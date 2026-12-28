import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Friday the thirteenth, 2029. An asteroid flies past Earth. How close?",
 'l2': "Apophis is about three hundred and forty meters wide. About as wide as the Eiffel Tower is tall.",
 'l3': "The Moon is three hundred and eighty-four thousand kilometers away. Apophis will pass about twelve times closer.",
 'l4': "Just thirty-two thousand kilometers above the surface. That's closer than some of our satellites!",
 'l5': "It should be bright enough to see with your own eyes, from parts of Europe, Africa and Asia.",
 'l6': "Will it hit us? No. NASA says there's no risk of impact for at least a hundred years.",
 'l7': "So save the date: Friday the thirteenth of April, twenty twenty-nine.",
}
only = sys.argv[1:] or list(L)
for n in only:
    a, sr = k.create(L[n], voice='am_michael', speed=1.2 if n == "l1" else 1.17, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
