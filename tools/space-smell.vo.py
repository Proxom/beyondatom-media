# Kokoro voice lines for "What Does Space Smell Like?" (run inside wip/space-smell/vo)
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': 'What does space smell like? Out here, astronauts can\'t tell. Their helmets are sealed.',
 'l2': 'But back inside, the airlock fills with air, the helmets come off, and there it is. On their suits.',
 'l3': 'Seared steak. Something metallic. Sweet welding fumes.',
 'l4': 'One astronaut said: walnuts and motorbike brake pads.',
 'l5': 'And on the Moon, the dust smelled like spent gunpowder.',
 'l6': 'One leading idea: single oxygen atoms cling to the suit, then meet the cabin air and make ozone. Nobody knows for sure.',
 'l7': 'Steak, metal, or gunpowder?',
}
for n, s in L.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    a, sr = k.create(s, voice='am_michael', speed=1.12, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
