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
