# space-younger — for 20 Dec 2026 17:00 Europe/London (series "Your Body in Space" / What If, family Q). Run yt-0909-1812
topic key: iss time dilation (astronauts age slower / twin paradox at orbital speed) — not in registry (148 lines; grep twin/time dilation/relativity/gps/younger = 0; neighbours: #36/#37 black hole fall = gravity time dilation at a black hole, #48 age on planets = orbital years, #47 galactic motion — different mechanism/question)
Title: "Does Space Make You Younger? ⏳". 40.8 s.
Numbers (own calculation, h 400-420 km, GM 3.986004e14, R 6371 km): v 7.66 km/s (27,600 km/h; NASA ~28,000 km/h); speed v^2/2c^2 = 28.2-28.3 us/day slow; height (GM/c^2)(1/R-1/r) = 3.6-3.7 us/day fast; net 24.5-24.7 us/day; 1 yr 8.95-9.04 ms; 6 months ~4.5 ms (Smithsonian 0.005 s); 1,111 d (Kononenko, NASA 23 Sep 2024) 27.2-27.5 ms; 1 s = 110.7-111.8 yr. Blink 0.1-0.4 s (BioNumbers 100706).
## Build
Scene tools/p_space-younger.html (canvas 2-D). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js space-younger 0 1224 (4 ranges in parallel, ~1 min).
VO tools/space-younger.vo.py (kokoro-onnx am_michael 1.15) -> vo/; bed tools/space-younger.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 40.8 l1=0.15 l2=3.75 l3=8.05 l4=16.7 l5=20.15 l6=25.4 l7=30.1 l8=35.75
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=40.72:d=0.08,alimiter=limit=0.63:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC, 40.8 s; -15.2 LUFS, -3.8 dB peak; HF 28.8 dB below; first/last luma 86/86; text zones: 3 labels outside (SPACE STATION, balance right pan, gap counter) -> fixed in v2.
## Review r1 (fresh subagent): avg 7.25 (hook 7, visual 7, clarity 7, payoff 8); all numbers recomputed and confirmed. Fixes: label above the value; live 0.000 counter in the 111-year scene; clean loop (no ghost text, station off the helmet); "record" -> "most days in space ever" (single-flight record is Polyakov 437 d); gravity wording -> "farther from Earth"; duplicate 28,000 -> "7.7 KM EVERY SECOND"; layout overlaps; giant white ice blob.
Fixed once (v2) + gap counter tied to the whole-day counter.
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 40.8 s; -15.2 LUFS, -3.8 dB peak; HF 28.8 dB below; first/last luma 86/86; text zones {}; spelling clean (names/URLs/code only); check-description OK. media/space-younger/.
