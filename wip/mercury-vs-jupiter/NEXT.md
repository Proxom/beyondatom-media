# mercury-vs-jupiter — for 28 Dec 2026 17:00 Europe/London (series "What If / Why", family Q). Run yt-0909-2612
topic key: travel time to planets = "mercury vs jupiter" = why mercury is hard to reach (BepiColombo 8.1 yr vs Juno 4.9 yr) — not in registry (94 rows + 0e; mercury day #1, mercury surface #70, ganymede vs mercury #21, parker speed #94 are different subjects).
Title: "Mercury or Jupiter: Which Takes Longer to Reach? 🚀". 39.0 s.
Facts: NSSDC min distance Mercury 77.3, Jupiter 588.5 million km (7.6x). BepiColombo 20 Oct 2018 -> MOI 21 Nov 2026 (8.1 yr), 9 flybys (E1 V2 M6). Juno 5 Aug 2011 -> JOI 4 Jul 2016 (4.9 yr), Earth flyby 9 Oct 2013. MESSENGER 3 Aug 2004 -> 18 Mar 2011 (6.6 yr), 6 flybys, 15.2 solar loops. Why: ESA "downhill" explainer.
## Build
Scene tools/p_mercury-vs-jupiter.html (SDO Sun e001770, Jupiter PIA02873, Earth disk; schematic paths). Serve tools/ on 8765; BASE=http://127.0.0.1:8765 node tools/render-range.js mercury-vs-jupiter 0 1170 (4 ranges in parallel, ~3 min).
VO tools/mercury-vs-jupiter.vo.py -> vo/ (am_michael 1.2); bed tools/mercury-vs-jupiter.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 39.0 l1=0.15 l2=5.8 l3=9.95 l4=16.6 l5=19.75 l6=23.3 l7=29.7 l8=34.7
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=38.92:d=0.08,alimiter=limit=0.63:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 39.0 s; -15.1 LUFS, -2.3 dBTP; HF (>4 kHz) -37.6 LUFS = 22.5 dB below; text zones {}; spelling clean (names/URLs only); check-description OK; first/last frame not black (luma 22).
