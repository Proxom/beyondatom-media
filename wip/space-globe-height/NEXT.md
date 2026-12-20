# space-globe-height — for 22 Dec 2026 17:00 Europe/London (series "How Big Is It?" / scale shock, family Q). Run yt-0909-2012
topic key: space boundary altitude (how high is space / iss altitude to scale on a desk globe) — not in registry (154 lines; grep karman/altitude/how high/globe/geostationary/polaris = 0; neighbours #20 planets between earth-moon, #29 drive to moon = moon distance, not used here; #40 baumgartner = jump)
Title: "Earth as a Desk Globe: How High Is Space? 🌍". 39.6 s.
Scale: 12,742 km / 30 cm = 424.7 km per cm. 5.5 km half the air (AMS) = 0.13 mm vs paper 0.1 mm (nano.gov); Karman 100 km (NASA JPL, FAI) = 2.35 mm (80 km = 1.9 mm in description); ISS ~400 km (NASA) = 0.94 cm; Polaris Dawn 1,400.7 km (Guinness; 1,408.1 Polaris Program) = 3.30 cm; GEO 35,786 km (NASA Earthdata) = 84.3 cm; ISS 17,500 mph = 28,000 km/h.
Texture: NASA SVS 2915 Blue Marble 2048 equirectangular (tools/img/earth-bluemarble-2048.jpg), public domain.
## Build
Scene tools/p_space-globe-height.html (canvas 2-D, per-pixel orthographic globe, world cm). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js space-globe-height 0 1188 (4 ranges in parallel, ~1.5 min).
VO tools/space-globe-height.vo.py (kokoro-onnx am_michael 1.12, l1 1.16) -> vo/; bed tools/space-globe-height.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 39.6 l1=0.15 l2=4.85 l3=11.4 l4=16.7 l5=22.3 l6=27.1 l7=32.05 ("one centimeter" at 20.84 -> ANS 20.8)
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=39.52:d=0.08,alimiter=limit=0.63:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 39.6 s; -15.3 LUFS, -3.8 dB peak; HF (>4 kHz) 26.3 dB below; text zones: 2 fixed ("HALF THE AIR" x1 946, "84 CM" during zoom) -> {}; spelling clean (names/URLs/units only); check-description OK.
## Review r1 (fresh subagent): avg 7.5 (hook 8, visual 7, clarity 8, payoff 7); all numbers recomputed, no fact errors. Applied once: "hover" -> "fixed over one spot" (screen) / "stay over one spot" (voice) + orbit-in-step note; chips fully visible at frame 0 (loop seam); Polaris 1,408.1 km note. Not done: texture blur at high zoom, paper scene texture.
## Gate v2
same specs; -15.3 LUFS, -3.8 dB peak, HF 26.3 dB below; first/last mean luma 31.1/31.1; text zones {}; check-description OK. media/space-globe-height/.
