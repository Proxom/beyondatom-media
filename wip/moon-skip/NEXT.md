# moon-skip — for 26 Dec 2026 17:00 Europe/London (series "Life in Space" / Your Body, family Q). Run yt-0909-2412
topic key: lunar gait = walking on the moon = moon skip/lope/hop = walk-run transition in low gravity — not in registry (93 rows + 0e; grep walk/gait/skip/hop/lope = none; lunar rover 0a and jump family #25/#33 are different subjects).
Title: "Why Did Moonwalkers Skip Instead of Walk? 🌕". 32.4 s (v2).
Facts: Earth walk-run ~2 m/s ~7 km/h (Ivanenko 2011 JAP; Kram 1997 JEB Fr~0.5). Moon g 1.62 (NSSDC). Moon switch measured 1.4 m/s ~5 km/h in actual lunar gravity, parabolic flight (De Witt 2014 JEB 217:3200; theory 0.8 m/s); NASA 1966 NTRS 19660019917 ~1.5 m/s. ALSJ Lunar Gaits: A11 flat-footed, later lope, Mitchell/Cernan skip. Pavei 2015 JAP 119:93: skipping never cheaper than running; at lunar g both approach Earth walking ~2 J/kg/m.
Footage search (12 min): images.nasa.gov Apollo 11 montage / Apollo 14 doc had no usable skipping shot -> own animation over photo AS15-87-11849 (public domain).
## Build
Scene tools/p_moon-skip.html. Serve tools/ on 8765; BASE=http://127.0.0.1:8765 node tools/render-range.js moon-skip 0 932 (4 ranges, ~20 s total).
VO tools/moon-skip.vo.py -> vo/ (am_michael 1.12); bed tools/moon-skip.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 31.0 l1=0.1 l2=3.85 l3=9.95 l4=14.35 l5=18.85 l6=23.0 l7=28.7
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=30.92:d=0.08,alimiter=limit=0.63:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 31.0 s; -15.2 LUFS, -3.8 dB peak; HF (>4 kHz) -35.9 LUFS = 20.7 dB below; text zones {}; spelling clean (names/URLs only); check-description OK.
## Review r1 (fresh subagent): avg 6.75 (hook 7, visual 7, clarity 7, payoff 6). No wrong numbers (De Witt 1.42 m/s measured, theory 0.86; NASA 1966 ~1.5; ALSJ gaits OK). Overstated: "on the Moon, about as cheap as walking on Earth" (Pavei = bungee rig, "approaching"; skipping never cheaper than running).
Applied once (v2): l6 -> "So to go faster, they loped and skipped. In Moon-gravity tests, that's nearly as cheap as walking on Earth."; card -> "TO GO FASTER: SKIP / NEARLY AS CHEAP AS EARTH WALKING"; description: rig + "close to", pendulum wording; guess window 0.3 -> 1.05 s (l5 19.6, T_ANS 22.9, T_S 23.4); hook label "MOON: RUN FROM" under "? KM/H". Not done: empty bottom ground band (UI zone, no text allowed there).
Mix v2: mix-vo.py vo bed.wav mix.wav 32.4 l1=0.1 l2=3.85 l3=9.95 l4=14.35 l5=19.6 l6=23.5 l7=30.1; fade-out st=32.32.
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 32.4 s; -15.2 LUFS, -3.8 dB peak; HF (>4 kHz) -35.9 LUFS = 20.7 dB below; text zones {}; spelling clean; check-description OK. media/moon-skip/.
