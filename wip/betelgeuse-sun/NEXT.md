# betelgeuse-sun — for 12 Dec 2026 17:00 Europe/London (series "What If…?", family Q). Run yt-0910-1210
topic key: betelgeuse size (betelgeuse replaces sun / red supergiant size) — not in registry (checked 79 rows + synonym groups; "black hole replaces sun" #39 = different object, "sun size" #27 = Sun vs Earth)
Title: "What If Betelgeuse Replaced the Sun? 🔴". Answer (stops past Mars, 724) at 23.0 s of 34.9 s; twist (outer gas past Jupiter) at 27.9 s.
Facts: NASA Watch the Skies blog 6 Sep 2024 (radius ~724 x Sun; swallows orbits of Mercury, Venus, Earth, Mars; ~548 ly uncertain); NASA Science image "Betelgeuse location and size" (outer atmosphere past Jupiter's orbit); Joyce et al. 2020 (764 +116/-62); NSSDC Sun radius + planet distances. 724 x 695,700 km = 503.7e6 km = 3.37 AU = 0.65 of Jupiter's distance.
## Build
Scene tools/p_betelgeuse-sun.html. Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js betelgeuse-sun 0 1047 (3 ranges in parallel, ~5 min).
VO tools/betelgeuse-sun.vo.py (kokoro-onnx, am_michael 1.08; models from GitHub releases thewh1teagle/kokoro-onnx model-files-v1.0) -> wip/betelgeuse-sun/vo; bed tools/betelgeuse-sun.sound.py.
Mix: mix-vo.py vo bed.wav mix0.wav 34.9 l1=0.15 l2=6.5 l3=9.1 l4=12.25 l5=14.45 l6=16.7 l7=19.3 l8=23.2 l9=27.9 l10=31.5; then highshelf -4 @3.8k, +1.3 dB, afade in 0.06 / out 34.82, alimiter=limit=0.63:level=disabled (level must be disabled, otherwise it normalizes to 0 dBFS).
Encode: ffmpeg -framerate 30 -i f/%04d.jpg -i mix.wav -c:v libx264 -preset slow -crf 18 -c:a aac -b:a 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 34.9 s; -15.4 LUFS, -3.8 dBTP; HF (>4 kHz) 19.5 dB below; first/last YAVG 44.2/43.9; text zones {}; spelling clean.
## Review r1 (fresh subagent): avg 5.9 (hook 6, visual 6, clarity 6, payoff 5.5); all facts correct. Fixed once (v2): opens on the yellow Sun labelled THE SUN that turns red and swells while the question + guess are on screen from frame 0; "A RED SUPERGIANT IN ORION" card; l3 "Now grow the Sun to its size."; counter from 6.3 s; answer card "ANSWER: PAST MARS"; outer gas edge stronger + rim, "JUPITER'S ORBIT" label, gas card starts 27.5 s (no empty gap).
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 34.9 s; -15.4 LUFS, -3.8 dBTP; HF 19.5 dB below; first/last YAVG 41.5/37.7; text zones {}; spelling clean. media/betelgeuse-sun/.
