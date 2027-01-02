# Kokoro voice lines for "What Happens If You Burp in Space?" (run inside wip/burp-in-space/vo)
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': 'What happens if you burp in space?',
 'l2': 'On Earth, gravity sorts your stomach. Gas floats up. Food and drink sink.',
 'l3': 'So a burp is mostly air.',
 'l4': 'But in orbit, you are weightless. Nothing floats up, and nothing sinks.',
 'l5': 'Gas, food and drink stay mixed, like the bubbles in this ball of fizzy water.',
 'l6': 'So a burp usually brings up some lunch too. A wet burp.',
 'l7': 'Astronaut Jim Newman found a trick.',
 'l8': 'Push off a wall. For a moment, the push works like gravity.',
 'l9': 'Food goes down, gas goes up, and out comes a clean burp.',
 'l10': 'Air on Earth. Lunch in space, unless you push.',
}
for n, s in L.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    a, sr = k.create(s, voice='am_michael', speed=1.12, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
