import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/claude-0/kokoro/kokoro-v1.0.onnx', '/tmp/claude-0/kokoro/voices-v1.0.bin')
L = {
 'l1': "Twins. One spends a year in space. One stays on Earth.",
 'l2': "When the space twin lands, how much younger? A day, a second, or less?",
 'l3': "The station flies at about twenty-eight thousand kilometers per hour. And Einstein showed: the faster you move, the slower your clock ticks.",
 'l4': "Farther from Earth, clocks run a bit faster. Speed wins.",
 'l5': "So every day up there, the clock falls behind by about twenty-five millionths of a second.",
 'l6': "After a whole year? About nine thousandths of a second. Less than a blink.",
 'l7': "Most days in space ever: one thousand one hundred eleven. About twenty-seven thousandths.",
 'l8': "To be one full second younger, you'd need a hundred and eleven years up there.",
}
for n, s in L.items():
    a, sr = k.create(s, voice='am_michael', speed=1.15, lang='en-us')
    sf.write(f'{n}.wav', a, sr); print(n, round(len(a)/sr, 2))
