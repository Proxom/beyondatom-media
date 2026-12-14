# space-sick — for 16 Dec 2026 17:00 Europe/London (series "Your Body in Space", family Q). Run yt-0909-1412
topic key: space motion sickness (space adaptation syndrome / otoliths / vestibular) — not in registry (checked 84 rows + synonym groups; nearest: fluid shift #58, eyes #73, heart #66, bone #62, sleep #69 — different organ/mechanism)
Title: "Would You Get Sick in Space? 🤢". 39.8 s. Guess chips HOURS / DAYS / WEEKS from frame 0; answer DAYS at 30.9 s (78 %); "back on Earth some get sick again" 33.3; loop 39.6.
Facts: NTRS 20040089364 (nearly 70 %, first several days); NTRS 20110020471 (Shuttle ~40 %, 150/317); CU Boulder 2024 (60-80 %, 2-3 days, 86 % vomiting, 27 % cosmonaut readaptation); NTRS 19760005595 (otoliths sense gravity direction).
## Build
Scene tools/p_space-sick.html (canvas 2-D). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js space-sick 0 1194 (4 ranges in parallel).
VO tools/space-sick.vo.py (kokoro-onnx am_michael 1.08) -> vo/; bed tools/space-sick.sound.py.
Mix: mix-vo.py vo bed.wav mix0.wav 39.8 l1=0.15 l2=5.4 l3=9.0 l4=17.6 l5=22.6 l6=29.0 l7=33.5 l8=37.2; highshelf -4 @3.8k, +1.3 dB, afade in 0.06 / out 39.72, alimiter 0.63.
Encode: libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 39.8 s; -15.4 LUFS, -3.8 dBTP; HF (>4 kHz) 21.9 dB below; first/last mean luma 88.7/88.8; text zones {}; spelling clean.
## Review r1 (fresh subagent): avg 6.75 (hook 6, visual 7, clarity 7, payoff 7); no wrong numbers. Misleading: "NO PULL ON THEM" (gravity still ~90 % in orbit; free fall) and crystals drawn loose above the gel (BPPV look). Fixed once (v2): cards "IN ORBIT: FREE FALL / NOTHING PRESSES DOWN", lens "NOTHING PRESSES:"; l4 "they stop pressing on the hairs"; l7 "some astronauts"; hook "UP TO 7 IN 10 ASTRONAUTS / GET SICK. HOW LONG?"; astronaut smaller and clearly floating (deck lower); crystals embedded in a thicker gel layer; description source Purves NBK10792 (replaces NTRS 19760005595), CU link /2024/02/29/.
Mix v2: l4=17.6 l5=22.75 l7=33.5 l8=37.35 (others same).
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 39.8 s; -15.4 LUFS, -3.8 dBTP; HF 21.9 dB below; first/last mean luma 93.8/93.8; text zones {}; spelling clean. media/space-sick/.
