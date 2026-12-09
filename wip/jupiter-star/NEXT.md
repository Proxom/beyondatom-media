# jupiter-star — for 11 Dec 2026 17:00 Europe/London (series "What If…?", family Q). Run yt-0910-1209
topic key: jupiter becoming a star (brown dwarf / star mass limit) — not in registry (checked 78 rows + synonym groups; jupiter size #10 = volume, fall into jupiter #42 = descent; different subject)
Title: "Could Jupiter Become a Star? ⭐". Answer (about 80 Jupiters) at 26.6 s of 35.5 s (75 %).
Facts: NASA Photojournal "What is a Brown Dwarf?" (13-80 Jupiter masses; star if core pressure high enough for fusion); JPL PIA12462 (diameter about Jupiter's, up to 80x mass; <8 % solar mass no fusion); NSSDC Sun/Jupiter fact sheets (1047.6 -> /80 = 13.1).
Picture: PIA02873 Cassini (public domain, images-assets ~orig 1920x1080, cropped to tools/img/jupiter-pia02873.jpg).
## Build
Scene tools/p_jupiter-star.html. Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js jupiter-star 0 1065 (3 ranges in parallel).
VO tools/jupiter-star.vo.py (python3.13 kokoro-onnx, am_michael 1.08) -> wip/jupiter-star/vo; bed tools/jupiter-star.sound.py.
Mix: mix-vo.py vo bed.wav mix0.wav 35.5 l1=0.15 l2=6.3 l3=8.9 l4=14.1 l5a=19.3 l5b=20.6 l5c=23.0 l5d=25.4 l6=26.6 l7=32.3; then highshelf -4 @3.8k, +1.3 dB, afade in 0.06 / out 35.42, alimiter 0.63.
## Gate v1
1080x1920, 30 fps, H.264 CRF 18, AAC 192k, 35.5 s; -15.3 LUFS, -4.0 dBTP; HF (>4 kHz) 19.8 dB below; first/last YAVG 53.1/52.9; text zones {}; spelling clean.
## Review r1: avg 6.75 (hook 6, visual 6, clarity 8, payoff 7); no wrong numbers. Fixed once (v2): "fusion" -> "hydrogen fusion" (voice + card "HYDROGEN FUSION: A STAR!"; 13+ Jupiters already fuse deuterium), l3 "stays about the same size"; Cassini photo fades (and Io's shadow is covered) once it becomes a brown dwarf/star; brown-dwarf cards white; guess shown from 0.5 s; two Jupiters already flying in at frame 0; loop blends into the exact opening frame. Description adds NASA Webb Flame Nebula source (brown dwarf cores never fuse hydrogen).
## Gate v2
1080x1920, 30 fps, H.264 CRF 18, AAC 192k, 35.5 s; -15.3 LUFS, -3.8 dBTP; HF (>4 kHz) 19.9 dB below; first/last YAVG 54.7/54.8; text zones {}; spelling clean. media/jupiter-star/.
