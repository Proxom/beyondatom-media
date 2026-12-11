# solar-four-worlds — for 13 Dec 2026 17:00 Europe/London (series "Who Wins?" / same experiment on 4 worlds, family Q). Run yt-0910-1112
topic key: solar power on planets (sunlight strength / solar irradiance by distance) — not in registry (checked 81 rows + synonym groups; "sunlight travel time" #2 = light delay, different mechanism; "space radiation dose" #78 = cosmic rays, different)
Title: "Same Solar Panel on 4 Worlds: How Long on Pluto? 🔋". Guess (week / month / 2 months) 14.7-18.4 s; chips crossed out at 1 week (19.4 s) and 1 month (21.3 s); answer card at 23.4 s (66 %); 1,500x weaker 26.9 s; New Horizons on nuclear power 30.2 s (86 %); loop 35.0.
Facts: NSSDC fact sheets solar irradiance Earth 1361.0, Mars 586.2, Jupiter 50.26, Pluto 0.873 W/m2. 1 h near Earth -> Mars 2.32 h (2 h 19 min), Jupiter 27.08 h, Pluto 1559 h = 64.96 d. NASA Science solar power page (Jupiter 25x less light, Juno 3x 30 ft panels, 500 W); JPL Juno record (14 kW at 1 AU, 500 W at Jupiter); NASA RPS missions (New Horizons single RTG).
## Build
Scene tools/p_solar-four-worlds.html (canvas 2-D, no images). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js solar-four-worlds 0 1056 (3 ranges in parallel, ~2 min).
VO tools/solar-four-worlds.vo.py (kokoro-onnx, am_michael 1.08, l1 1.16); bed tools/solar-four-worlds.sound.py.
Mix: mix-vo.py vo bed.wav mix0.wav 35.2 l1=0.06 l2=4.9 l3=7.55 l4=11.4 l5=14.7 l6=19.3 l7=21.25 l8=23.5 l9=27.0 l10=30.3; then highshelf -4 @3.8k, +1.3 dB, afade in 0.06 / out 35.12, alimiter=limit=0.63:level=disabled.
Encode: libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 35.2 s; -15.0 LUFS, -3.8 dBTP; HF (>4 kHz) 29.9 dB below; first/last YAVG 44.3/44.2; text zones {}; spelling clean.
## Review r1 (fresh subagent): avg 7.25 (hook 6, visual 7, clarity 8, payoff 8); no fact errors (NSSDC values and arithmetic re-checked). Fixed anyway (v2): hook card + l1 ask "How long on Pluto?" from frame 0; "FULL IN ? DAYS" -> "FULL IN ?". Not done: bigger cells / less empty space (safe zones limit width; layout kept).
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 35.2 s; -15.1 LUFS, -3.8 dBTP; HF 29.9 dB below; first/last YAVG 44.1/44.0; text zones {}; spelling clean. media/solar-four-worlds/.
