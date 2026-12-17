# solstice-four-places — for 19 Dec 2026 17:00 Europe/London (series "same experiment, 4 places" / Who Wins?, family Q; timed: December solstice 21 Dec). Run yt-0909-1712
topic key: solstice daylight by latitude (shortest day / polar night / day length on 21 Dec) — not in registry (checked 145 lines; grep solstice/season/daylight/polar night = 0; neighbours: #7 uranus tilt = Uranus, #9 earth perihelion = Earth-Sun distance, #13 iss sunrises = orbit; this one is hours of daylight in 4 places on one day)
Title: "Same Day, 4 Places: Who Gets No Sun at All? ☀️". 37.4 s.
Numbers (Skyfield + JPL DE421, wip/solstice-four-places/sun.py + track.py data tools/img/solstice-sun.json): London 08:03:44-15:53:23 (7:49:39), Singapore 07:01:14-19:04:02 (12:02:48), Tromso no sunrise (max alt -3.09 deg; polar night 27 Nov 2026 - 14 Jan 2027), Sydney 05:40:38-20:05:23 (14:24:45; 22 Dec is 1 s longer), solstice 2026-12-21 20:50:14 UTC; polar-night limit ~67.4 N. London cross-check sunrise-sunset.org 7h49m.
## Build
Scene tools/p_solstice-four-places.html (canvas 2-D). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js solstice-four-places 0 1122 (4 ranges in parallel, ~1 min).
VO tools/solstice-four-places.vo.py (kokoro-onnx am_michael 1.08, l1 1.14) -> vo/; bed tools/solstice-four-places.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 37.4 l1=0.15 l2=4.5 l3=8.5 l4=13.6 l5=16.6 l6=20.6 l7=27.1 l8=33.1
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=37.32:d=0.08,alimiter=limit=0.63:level=0" (NOTE: alimiter needs level=0, otherwise it auto-levels to ~-11 LUFS); libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 37.4 s; -15.2 LUFS, -3.8 dB peak; HF (>4 kHz) 23.0 dB below; first/last mean luma 35.9/35.9; text zones {}; spelling clean (names/URLs/code only); check-description OK (2.8 KB).
## Review r1 (fresh subagent): avg 6.25 (hook 6, visual 6, clarity 7, payoff 6); all numbers confirmed (re-checked with Skyfield). Found: Sydney Sun mirrored (rose on the W side), "S" label over "DAY SIDE", "sun" = daylight, Tromso counter red from frame 0. Polar-night first day: reviewer got a 20-min sunrise on 27 Nov, my run none -> description says "about 27 November".
Fixed once (v2): removed mirror (Sydney rises at E, looking north), DAY SIDE moved top, board "HOURS OF DAYLIGHT", question + l8 "How much daylight do you get today?" (2.09 s), Tromso counter white until 8.4 s.
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 37.4 s; -15.2 LUFS, -3.8 dB peak; HF 23.1 dB below; first/last mean luma 36.0/36.0; text zones {}; spelling clean. media/solstice-four-places/.
