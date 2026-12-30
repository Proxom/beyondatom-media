# Kokoro voice lines for "What Sent This 72-Second Signal From Space?" (run inside wip/wow-signal/vo)
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': 'Nineteen seventy-seven. A radio telescope in Ohio caught a signal so strong, an astronomer wrote: Wow!',
 'l2': 'The U means about thirty times stronger than the background noise.',
 'l3': 'Seventy-two seconds: about how long a spot in the sky takes to drift past the telescope, as Earth turns.',
 'l4': 'Right by the radio glow of hydrogen, where scientists had suggested aliens might call.',
 'l5': 'Telescopes searched that spot again and again, for almost fifty years. Nothing.',
 'l6': 'One new idea: a flare from a dead star, a magnetar, lit up a cold hydrogen cloud. Nobody knows for sure.',
 'l7': 'So what sent it?',
}
for n, s in L.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    a, sr = k.create(s, voice='am_michael', speed=1.16, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
