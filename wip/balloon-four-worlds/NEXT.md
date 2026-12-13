# balloon-four-worlds — for 15 Dec 2026 17:00 Europe/London (series "same experiment on 4 worlds" / Who Wins?, family Q). Run yt-0909-1313
topic key: balloon lift on planets (buoyancy / helium balloon size by air density) — not in registry (checked 82 rows + synonym groups; skydive/parachute family blocked and NOT used; titan human flight #77 = wing lift, different mechanism; venus surface #64 = conditions, different)
Title: "Balloon Ride on 4 Worlds: How Big on Mars? 🎈". 38.5 s. Hook: Mars astronaut hopping under a small "?" balloon (s=130 px/m), pull back to all 4 worlds; chips 5 M / 10 M / 20+ M 0.6-5.5 s and 24.8-29.6 s; crossed at 5 m (25.3) and 10 m (25.9); answer 24 m at 28.6 s (74 %); "weak gravity doesn't help, only the air counts" 31.9 s (83 %), all-four wide shot to scale; follow 37.1; deflate + loop 38.3.
Facts: lift/m3 = rho*(1-4.003/M). NSSDC Earth 1.217/28.97 -> 5.67 m; Titan 5.3 (Physics Today 2008; Huygens 1467 hPa 93.65 K)/27.4 -> 3.48 m; Venus 65/43.45 -> 1.48 m; Mars 0.016±0.006/43.49 -> 23.6 m (21-28 m). 100 kg payload, weightless envelope. 23.6/1.8 = 13x height. JPL Venus aerobot test flights 2022 (52-62 km) only in the description.
## Build
Scene tools/p_balloon-four-worlds.html (canvas 2-D, world coords in metres, one scale). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js balloon-four-worlds 0 1155 (4 ranges in parallel, ~1.5 min).
VO tools/balloon-four-worlds.vo.py (kokoro-onnx am_michael 1.08, l1 1.14) -> vo/; bed tools/balloon-four-worlds.sound.py.
Mix: mix-vo.py vo bed.wav mix0.wav 38.5 l1=0.15 l2=5.6 l3=11.8 l4=16.3 l5=21.2 l6a=25.15 l6b=25.8 l6c=26.5 l7=28.6 l8=32.0; then highshelf -4 @3.8k, +1.3 dB, afade in 0.06 / out 38.42, alimiter=limit=0.63:level=disabled.
Encode: libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 38.5 s; -15.4 LUFS, -3.8 dBTP; HF (>4 kHz) 20.8 dB below; first/last YAVG 109.5/109.5; text zones {}; spelling clean (names/URLs only).
## Review r1 (fresh subagent): avg 7.5 (hook 7, visual 7, clarity 8, payoff 8); no fact errors (all NSSDC/ESA/JPL values and diameters recomputed). Fixed anyway (v2): size labels sweep in 0.6 s (no "1.7 M" on a full 5.7 m balloon); guess chips from frame 0 (hook camera 115 px/m so chips clear the "?"); final wide shot shows 5.7 / 3.5 / 1.5 / 24 M under the names; card "VENUS SURFACE: THICK AIR"; description Titan density "about 5.2-5.3 kg/m³".
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 38.5 s; -15.4 LUFS, -3.8 dBTP; HF 20.8 dB below; first/last YAVG 109.0/109.0; text zones {}; spelling clean. media/balloon-four-worlds/.
