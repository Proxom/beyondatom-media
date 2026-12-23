# horizon-four-worlds — for 25 Dec 2026 17:00 Europe/London (series "same thing on 4 worlds", family Q; market-scan TEST 2: 22-26 s 4-world Short). Run yt-0909-2312
topic key: horizon distance on worlds — not in registry (92 rows + 0e; grep horizon/curv/bennu/asteroid = only "event horizon" (black hole fall), different)
Title: "Stand on 4 Worlds: How Close Is the Horizon? 🌍". 24.8 s.
Facts: d = sqrt(2Rh + h^2), h 1.7 m (NASA Goddard Shorizon; NASA Space Math 3Page19); R NSSDC Earth 6371, Mars 3389.5, Moon 1737.4 km; Bennu mean diameter 492 m (NASA Why Bennu). Earth 4.65 km, Mars 3.39, Moon 2.43, Bennu 29.0 m; NBA court 94 ft = 28.65 m (NBA Rule 1).
Images (public domain): earth-disk-1200 (SVS 2915), mars-pia00407, moon-gsfc-e001861 (new, cropped 1200), bennu-dec2018.png (new, NASA science.nasa.gov/resource/bennu-mosaic, background cut to alpha; drawn rotated 1.6 rad so the outline follows the tangent circle).
## Build
Scene tools/p_horizon-four-worlds.html (own template). Serve tools/ on 8765; BASE=http://127.0.0.1:8765 node tools/render-range.js horizon-four-worlds 0 744 (4 ranges, ~2 min each).
VO tools/horizon-four-worlds.vo.py -> vo/ (am_michael 1.12, l1 1.16); bed tools/horizon-four-worlds.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 24.8 l1=0.15 l2=4.2 l3=8.6 l4=12.7 l5=15.8 l6=18.5 l7=21.8
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=24.72:d=0.08,alimiter=limit=0.63:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 24.8 s; -15.1 LUFS, -3.6 dB peak; HF (>4 kHz) -36.0 LUFS = 20.9 dB below; first/last YAVG 36.1/36.1; text zones {} (after moving the Earth label to x<=815); spelling clean (names/URLs only); check-description OK.
## Review r1 (fresh subagent): avg 7.25 (hook 7, visual 7, clarity 7, payoff 8). No wrong numbers (recomputed 4.65 / 3.39 / 2.43 km, 28.97 m; NBA 28.65 m). Wording: Bennu "246 m across the middle to the edge" -> "radius ... from the center to the surface".
Applied once (v2): sight line fades during each morph instead of vanishing (Moon at 14.9 s); labels moved off the dashed line (Bennu right of the dot, others below-left); headline cards without numbers before the counter lands ("ABOUT 3 MILES AWAY", "THE MOON / EVEN CLOSER"); legend "STRIP = 1 BASKETBALL COURT". Not done: hook frame is static apart from the pulsing dot and stars.
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 24.8 s; -15.1 LUFS, -3.6 dB peak; HF (>4 kHz) -36.0 LUFS = 20.9 dB below; first/last YAVG 36.1/36.2; text zones {}; spelling clean; check-description OK. media/horizon-four-worlds/.
