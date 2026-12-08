# radiation-four-worlds — for 10 Dec 2026 17:00 Europe/London (series "Who Wins?" / same day on 4 worlds + Your Body; family Q). Run yt-0910-1208
topic key: space radiation dose — not in registry (checked 78 rows + synonym groups; no radiation row; "space without suit" #35 = vacuum, different mechanism)
Test: "you + threat" title (market 7 Dec idea 1): "How Much Radiation Hits You on the Moon? ☢️" — compare after 72 h with channel totals.
Facts: Zhang et al. 2020 Sci. Adv. eaaz1334 (Moon 1369 uSv/day, ISS 731 same period); Hassler et al. 2014 Science Table 1 (Mars 0.64 mSv/day); UNSCEAR 2024 Annex B (3.0 mSv/yr natural). Counters = dose / 8.22 uSv: 1 / 89 / 78 / 167 days; 1 week Moon = 1166 d = 3.19 yr.
## Build
Scene tools/p_radiation-four-worlds.html (canvas 2-D, no images). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js radiation-four-worlds 0 996 (3 ranges in parallel, ~1 min).
VO tools/radiation-four-worlds.vo.py (python3.13, kokoro-onnx, am_michael 1.08); bed tools/radiation-four-worlds.sound.py.
Mix: mix-vo.py . bed.wav mix0.wav 33.2 l1=0.12 l2=4.9 l3=8.3 l4=12.7 l5=15.3 l6=20.6 l7=23.35 l8=28.1; then highshelf -4 @3.8k, volume +1.3 dB, afade in 0.06 / out at 33.12, alimiter=limit=0.63:level=false.
Encode: libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, H.264 CRF 18, AAC, 33.2 s; -15.4 LUFS, -3.8 dBTP; HF (>4 kHz) 20.9 dB below; first/last YAVG 60.9/60.9; text zones {}; spelling clean.
## Review r1: avg 7.25 (hook 7, visual 7, clarity 8, payoff 7); numbers correct. Fixed anyway (v2): "Nothing stops the cosmic rays" -> card "NO SHIELD FROM COSMIC RAYS", voice "Nothing shields you from the cosmic rays" (the Moon itself blocks half the sky); description DLR "200 times" removed (different baseline); clock rounds up (1 H at 0 s, matching the counters). Not done: reveal later (structure change; noted for next time: reveal at 80-90 %).
## Gate v2
1080x1920, 30 fps, H.264 CRF 18, AAC, 33.2 s; -15.4 LUFS, -3.8 dBTP; HF 20.6 dB below; first/last YAVG 60.9/60.8; text zones {}; spelling clean. media/radiation-four-worlds/.
