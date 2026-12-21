# snow-four-worlds — for 23 Dec 2026 17:00 Europe/London (series "same thing on several worlds" / Who Wins, family Q; timely: Christmas week). Run yt-0909-2112
topic key: snow on other planets (snow / frost / hail made of what on Earth, Mars, Jupiter, Venus) — not in registry (157 lines; grep snow/frost/hail/mushball/diamond/weather/rain/metal = 0; wind #88 = drag, different)
Title: "Snow on 4 Worlds: Which One Is Metal? ❄️". 41.7 s.
Facts: Earth 6 sides (NOAA NESDIS, Met Office); Mars CO2 snow, cube-shaped, < hair width, poles/clouds/night (NASA JPL 22 Dec 2022); Jupiter mushballs = water-ammonia slush + ice under water-ice crust, fall and evaporate (NASA JPL 5 Aug 2020, theory), no true surface (NASA Jupiter Facts); Venus 464 C (NSSDC), heavy metal snow a few mm, lead + bismuth sulfide, Maxwell Montes, Magellan radar (WashU 2004; hypothesis, ScienceDaily 2014 debate).
Images (public domain): earth-disk-1200 from SVS 2915 Blue Marble; PIA00407 Mars; PIA02873 Jupiter; PIA00271 Venus; PIA00241 Maxwell radar (tools/img/).
## Build
Scene tools/p_snow-four-worlds.html. Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js snow-four-worlds 0 1251 (4 ranges).
VO tools/snow-four-worlds.vo.py -> vo/; bed tools/snow-four-worlds.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 41.7 l1=0.15 l2=4.75 l3=9.95 l4=15.95 l5=18.95 l6=24.85 l7=28.05 l8=38.45 ("heavy metals" ~34.95 = ANS)
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=41.62:d=0.08,alimiter=limit=0.63:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC, 41.7 s; -15.2 LUFS, -3.8 dB peak; HF (>4 kHz) -35.5 LUFS = 20.3 dB below; first/last YAVG 45.9/45.9; text zones {}; spelling clean (names only); check-description OK.
## Review r1 (fresh subagent): avg 6.25 (hook 6, visual 6, clarity 7, payoff 6). Fact issues: Venus metal frost stated as fact (it's a hypothesis; lead/bismuth SULFIDES = metal compounds; frost, not falling snow); radar label over Lakshmi plains; Mars cubes as big as the hair. Applied once (v2): voice "probably", "should be tiny cubes", "heavy-metal compounds", end "the frost is probably heavy metal"; screen hook "ONE MAY HAVE METAL FROST", end "VENUS: PROBABLY METAL FROST", "METAL?" on the Venus disk, VENUS! chip; title "Snow on 4 Worlds: Which One Could Be Metal? ❄️"; label "EDGE OF MAXWELL MONTES (RADAR)"; radar image covers the frame (fy 960); cubes <= 1/3 of hair width + "PREDICTED SHAPE"; white VENUS ghost removed; no Venus sparkles in the hook; less zoom on the 464 C shot (Rc 2400). Not done: hook first frame is still a static grid with empty thirds.
## v2 timing: D 44.0; mix l1=0.15 l2=5.6 l3=10.8 l4=17.05 l5=20.05 l6=25.95 l7=29.2 l8=40.25; ANS 36.1.
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 44.0 s; -15.3 LUFS, -3.7 dB peak; HF (>4 kHz) -35.0 LUFS = 19.7 dB below; first/last YAVG 46.0/46.1; text zones {}; spelling clean (names only); check-description OK. media/snow-four-worlds/.
