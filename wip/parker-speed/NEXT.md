# parker-speed — for 27 Dec 2026 17:00 Europe/London (series "Who Wins? / race", family Q). Run yt-0909-2512
topic key: parker solar probe speed = fastest human-made object = "london to new york race" — not in registry (93 rows + 0e; grep parker/fastest/probe/comet = none; planet orbital speeds #28, voyager #18, sunlight travel #2 are different subjects).
Title: "How Fast Is the Fastest Thing Ever Built? 🚀". 38.8 s.
Facts: London-NYC 5,570 km (haversine, R 6,371). Parker 430,000 mph = 692,018 km/h = 192.2 km/s (NASA, 24 Dec 2024, 3.8 million mi = 6.1 million km above surface) -> 29.0 s. ISS 17,500 mph = 28,164 km/h (NASA) -> 11.9 min; 227 km in 29 s. SR-71 2,193.167 mph = 3,529.6 km/h (USAF museum; FAI) -> 1 h 35 min; 28 km in 29 s.
Apollo 10 dropped on purpose (Artemis II reentry may have changed "fastest humans"; not verified).
## Build
Scene tools/p_parker-speed.html (SDO Sun GSFC_20171208_Archive_e001770 masked + screen blend; orthographic Blue Marble globe, lat0 47 lon0 -37, GR 870). Serve tools/ on 8765; BASE=http://127.0.0.1:8765 node tools/render-range.js parker-speed 0 1164 (4 ranges in parallel, ~3 min).
VO tools/parker-speed.vo.py -> vo/ (am_michael 1.15); bed tools/parker-speed.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 38.8 l1=0.1 l2=5.0 l3=10.5 l4=13.0 l5=22.2 l6=27.8 l7=36.0
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=38.72:d=0.08,alimiter=limit=0.63:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1/v2
1080x1920, 30 fps, CRF 18, AAC 192k, 38.8 s; -15.9 LUFS, -3.7 dB peak; HF (>4 kHz) -37.0 LUFS = 21.1 dB below; text zones {}; spelling clean (names/code only); check-description OK.
## Review r1 (fresh subagent): avg 7.0 (hook 7, visual 6, clarity 8, payoff 7). No wrong facts; Parker record matched (not beaten) on later passes through 2026.
Applied once (v2): date card -> "DEC 24, 2024: 6.1 MILLION KM UP / RECORD MATCHED ON LATER PASSES"; Parker lane tapers onto the NYC dot + finish ring; description: every-three-months passes matched the record, mph conversion note, "up" = above surface.
Not done: shorter Sun tail (needs new VO timing), all three guess options at once.
