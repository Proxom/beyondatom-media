# wind-mars-venus — for 21 Dec 2026 17:00 Europe/London (series "same experiment on several worlds" / Who Wins?, family Q). Run yt-0909-1912
topic key: wind force on planets (mars dust storm vs venus wind; dynamic pressure / drag = density x speed^2) — not in registry (151 lines; grep wind/storm/dust/breeze/weather = 0; neighbour #83 balloon = buoyancy by air density, different mechanism/question; #17 mars sunset, #64 venus surface conditions different)
Title: "Mars Storm vs Venus Breeze: Which Hits Harder? 🌪️". 40.9 s.
Numbers: feels-like = v*sqrt(rho/1.217). Earth 97 km/h storm (60 mph) ref. Mars: strongest storms ~60 mph (NASA 2015) at rho 0.016±0.006 (NSSDC) -> 11.1 km/h (8.8-13.0). Venus: surface wind 0.3-1.0 m/s (NSSDC), 1.0 m/s = 3.6 km/h at rho 65 -> 26.3 km/h; 65/1.217 = 53 (over 50x). At 0.3 m/s Venus = 7.9 km/h (< Mars), break-even ~0.42 m/s: stated in the description. Drag ∝ rho V^2 (NASA Glenn drag equation).
## Build
Scene tools/p_wind-mars-venus.html (canvas 2-D, world coords in m). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js wind-mars-venus 0 1227 (4 ranges in parallel, ~2.5 min).
VO tools/wind-mars-venus.vo.py (kokoro-onnx am_michael 1.12, l1 1.16) -> vo/; bed tools/wind-mars-venus.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 40.9 l1=0.15 l2=5.55 l3=10.2 l4=16.7 l5=20.5 l6=26.15 l7=29.0 l8=34.4
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=40.82:d=0.08,alimiter=limit=0.63:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 40.9 s; -15.0 LUFS, -3.7 dB peak; HF (>4 kHz) 29.5 dB below; first/last YAVG 106.8/106.8; text zones {}; spelling clean (names/code/units only); check-description OK.
## Review r1 (fresh subagent): avg 6.5 (hook 5, visual 7, clarity 7, payoff 7); all numbers recomputed, no fact errors. Fixes (v2, once): hook push-in + pulsing chips + subtitle only in the final wide; gauge "FEELS LIKE: ?" centred, labels off the ticks; Venus astronaut leans a little (Earth most, Mars barely); green flash + "PASSES MARS!" when the Venus fill passes the Mars tick; end labels "FEELS 26 KM/H"; voice says "three point six" like the screen; card width 820; description adds the 0.3 m/s caveat.
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 40.9 s; -15.0 LUFS, -3.7 dB peak; HF 29.5 dB below; first/last YAVG 105.9/105.8; text zones {}; spelling clean; check-description OK. media/wind-mars-venus/.
