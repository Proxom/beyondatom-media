# compass-four-worlds — for 17 Dec 2026 17:00 Europe/London (series "same experiment on 4 worlds" / Who Wins?, family Q). Run yt-0909-1512
topic key: planetary magnetic fields (compass on planets / magnetic polarity / dynamo) — not in registry (checked 85 rows + synonym groups; grep magnet/compass/aurora = 0 hits)
Title: "Same Compass on 4 Worlds: Which Points South? 🧭". 39.2 s. Chips MOON / MARS / JUPITER from frame 0; Moon crossed 14.3 s, Mars 20.9 s; Jupiter "?" cover; answer POINTS SOUTH at 28.0 s (71 %); Earth vs Jupiter magnet globes 29.6-35.3; question 35.3; follow 37.6; loop 39.0.
Facts: NASA Goddard Planetary Magnetism (Jupiter polarity opposite to Earth's, ~20,000x as central bar magnets); MGS MAG/ER (no global field on Mars, dynamo stopped >3.5 Gyr ago, strong crustal fields); NASA MAVEN aurora page 2026 (churning core; mini-magnetospheres over crust); NASA Moon 'sunburn' page (no global field, local spots); NSSDC Earth/Jupiter fact sheets.
## Build
Scene tools/p_compass-four-worlds.html (canvas 2-D, Jupiter = PIA02873). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js compass-four-worlds 0 1176 (4 ranges in parallel, ~20 s).
VO tools/compass-four-worlds.vo.py (kokoro-onnx am_michael 1.08, l1 1.14) -> vo/; bed tools/compass-four-worlds.sound.py.
Mix: mix-vo.py vo bed.wav mix0.wav 39.2 l1=0.15 l2=5.9 l3=11.5 l4=16.5 l5=24.0 l6=28.0 l7=29.7 l8=35.4; highshelf -4 @3.8k, +1.3 dB, afade in 0.06 / out 39.12, alimiter 0.63.
Encode: libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1 (superseded)
1080x1920, 30 fps, CRF 18, AAC 192k, 39.2 s; -15.0 LUFS, -3.7 dBTP; HF (>4 kHz) 29.5 dB below; first/last mean luma 49.5/49.5; text zones {}; spelling clean (names/code only).
## Review r1 (fresh subagent): avg 6.75 (hook 7, visual 7, clarity 7, payoff 6); no wrong facts (20,000x recomputed from NSSDC: 4.30 G Rj^3 vs 0.306 G Re^3 = ~19,800 as dipole moment). Misleading: "20,000 times stronger" right after "cloud tops" (cloud-top field only ~10-20x). Logic hole: some Mars patch angles pointed south. Fixed once (v2): card "ITS MAGNET: 20,000 TIMES EARTH'S", l7 "...And as a whole, it's about twenty thousand times stronger." (6.5 s; timeline +1.1 s: T_GE 36.4, l8 36.5, follow 38.7, loop 40.1, D 40.3); description adds the cloud-top 10-20x line; Mars PATCH |a| < 2.0 rad; Mars arrows 1.5x and higher; zoom capped at 1.04.
Mix v2: l1=0.15 l2=5.9 l3=11.5 l4=16.5 l5=24.0 l6=28.0 l7=29.7 l8=36.5, D 40.3 (fade out 40.22).
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 40.3 s; -15.0 LUFS, -3.8 dBTP; HF (>4 kHz) 29.8 dB below; first/last mean luma 49.3/49.3; text zones {}; spelling clean. media/compass-four-worlds/.
