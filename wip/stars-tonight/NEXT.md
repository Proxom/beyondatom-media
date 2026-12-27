# stars-tonight — for 29 Dec 2026 17:00 Europe/London (series "How Big Is It?" / scale shock, family Q). Run yt-0909-2712
topic key: naked-eye star count / light pollution — not in registry (95 rows + 0e; andromeda size in sky #74 and monthly sky lists are different subjects).
Title: "How Many Stars Can You See Tonight? ✨". 40.6 s.
Facts: ~2,000 at once from a dark site (Sci Am; ~2,350 AAS 2001 model, mag 6.0); whole sky ~9,000 (Yale BSC 9,110); Kyba et al. 2023 Science: 9.6%/yr brighter, 250 -> 100 visible stars over 18 years, 51,351 Globe at Night reports; Falchi 2016: Milky Way hidden from >1/3 of humanity.
## Build
Scene tools/p_stars-tonight.html (all drawn in code: random star field with 3.1x/mag magnitudes, Milky Way band, skyline, silhouettes). Serve tools/ on 8765; BASE=http://127.0.0.1:8765 node tools/render-range.js stars-tonight 0 1218 (4 ranges in parallel, ~2 min).
VO tools/stars-tonight.vo.py -> vo/ (am_michael 1.2); bed tools/stars-tonight.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 40.6 l1=0.15 l2=6.45 l3=9.6 l4=15.55 l5=20.4 l6=27.2 l7=34.35
Encode: -af "highshelf=f=3800:g=-4,volume=0.9dB,afade=t=in:d=0.06,afade=t=out:st=40.52:d=0.08,alimiter=limit=0.6:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 40.6 s; -15.5 LUFS, -4.2 dBTP; HF (>4 kHz) -38.8 LUFS = 23.3 dB below; text zones {} (after moving the AGE label); spelling clean (names/URLs only); check-description OK; first/last frame not black (luma 26).
## Review r1 (fresh subagent): avg 6.25 (hook 6, visual 6, clarity 7, payoff 6). No wrong facts; 2 misleading: card "HALF THE SKY IS BELOW YOU" as the reason for 9,000; unsourced counter values (city drop, rising end count).
Applied once (v2): card -> "NEVER 20,000 / ABOUT 9,000 IN THE WHOLE SKY", box -> "HALF IS ALWAYS BELOW YOU"; counter labels "EXAMPLE: CITY-LIT SKY" and "EXAMPLE FROM THE STUDY"; end shows "? STARS / COUNT YOURS TONIGHT" instead of a rising number; all 3 guess chips within 1 s; credit line moved off the hand (y 1428); description: Sci Am source paraphrase corrected.
## Gate v2: 1080x1920, 30 fps, CRF 18, 40.6 s; -15.5 LUFS, -4.2 dBTP; HF -38.8 LUFS = 23.3 dB below; text zones {}; check-description OK (3603 bytes).
