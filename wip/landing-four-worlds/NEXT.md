# landing-four-worlds — for 3 Jan 2027 17:00 Europe/London (series "Who Wins?" / same thing on 4 worlds, family Q). Run yt-0909-0101
topic key: landing time on worlds (descent duration / entry to touchdown / seven minutes of terror / huygens descent) — not in registry (checked 100 rows + 0a-0e; grep land/huygens/venera/terror/parachute/descent/re-entry/orion/splash/apollo 11/perseverance = only "ball drop / jump / starship refueling / titan surface conditions / lunar rover", different; media/ scan = none).
Title: "Landing on 4 Worlds: Which Takes Longest? 🪂". 30.2 s.
Facts: Mars Curiosity ~7 min (NASA JPL); Moon Apollo 11 PDI 102:33:05 -> 102:45:40 = 12:35 (Mission Report); Earth Orion Artemis I EI 12:20:14 -> splashdown 12:39:41 EST = 19:27 (press kit); Titan Huygens 2 h 27 min 50 s (Cassini Final Report, Huygens); Titan air 4x denser, gravity 1/7 (NASA Dragonfly).
## Build
Scene tools/p_landing-four-worlds.html (own template: 4 lanes, one shared sped-up clock = monotone cubic through the 4 landing moments). Images: moon e001861, mars PIA00407, earth SVS 2915, titan PIA14602 (new, tools/img/titan-pia14602.jpg).
Serve tools/ on 8765; BASE=http://127.0.0.1:8765 node tools/render-range.js landing-four-worlds 0 906 (4 ranges, ~4 min).
VO tools/landing-four-worlds.vo.py -> vo/ (am_michael 1.12; l1, l6 1.16); bed tools/landing-four-worlds.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 30.2 l1=0.15 l2=3.8 l3=7.45 l4=12.2 l5=15.2 l6=18.9 l7=24.5 l8=26.95
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=30.12:d=0.08,alimiter=limit=0.6:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 30.2 s; -15.8 LUFS, -4.3 dB peak; HF (highpass 4 kHz) -35.0 LUFS = 19.2 dB below; check-text-zones {}; first/last YAVG 45.49/45.58 (loop); spelling clean (names/URLs only); check-description OK (4125 bytes).
