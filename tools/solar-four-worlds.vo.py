import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Same solar panel, same phone, at four worlds. How long to charge on Pluto?",
 'l2': "Near Earth, in full sunlight: one hour.",
 'l3': "Mars gets less than half the light. About two hours twenty.",
 'l4': "Jupiter: twenty-seven times weaker. Over a day!",
 'l5': "And Pluto? Guess: a week, a month, or two months?",
 'l6': "One week. Still charging.",
 'l7': "One month. Still charging!",
 'l8': "Sixty-five days! Over two months for one charge.",
 'l9': "Sunlight there is over fifteen hundred times weaker.",
 'l10': "That's why New Horizons flew to Pluto on nuclear power.",
}
for n, s in L.items():
    a, sr = k.create(s, voice='am_michael', speed=1.16 if n == 'l1' else 1.08, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
