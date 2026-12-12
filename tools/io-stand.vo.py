# Kokoro VO for "What If You Stood on Io?" -> run inside wip/io-stand/vo
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "What if you stood on Io, the most volcanic world we know? Guess how high it blasts.",
 'l2': "First, look up. Jupiter looms huge, about thirty-seven times wider than our full Moon.",
 'l3': "And it stays put.",
 'l4': "Its pull squeezes Io. The ground under you rises and falls, up to a hundred meters.",
 'l5': "That squeezing melts rock. About four hundred volcanoes.",
 'l6': "So, how high can one blast? Ten kilometers? A hundred? Three hundred?",
 'l7': "Three hundred thirty kilometers!",
 'l7b': "And in two thousand one, one rose at least five hundred. Higher than the space station!",
 'l8': "Would you stand here?",
}
only = sys.argv[1:] or list(L)
for n in only:
    s = L[n]
    a, sr = k.create(s, voice='am_michael', speed=1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
