# io-stand — for 14 Dec 2026 17:00 Europe/London (series "What If…?", family Q). Run yt-0911-1212
topic key: io surface conditions (standing on io / io volcanoes / io tidal heating) — not in registry (checked 82 rows + synonym groups; no Io row; jupiter size #10, fall into jupiter #42, jupiter star #79 = different object; europa ocean #26 = different moon)
Title: "What If You Stood on Io? 🌋". Guess (10 km / 100 km / 300+ km) on screen 2.4-5.2 s and 24-30 s; chips crossed at 10 km (25.9 s) and 100 km (26.7 s); answer 330 km at 28.3 s (79 %); space station line 30.3 s; loop 36.0.
Facts: NASA Io Facts (most volcanic; same face to Jupiter; surface bulges up to 100 m; Earth's highest tides 18 m); NASA Juno 12 Dec 2024 (est. 400 volcanoes; Tvashtar plume 330 km, New Horizons 2007); NSSDC Io/Jupiter/Moon (Jupiter from sub-Jovian point 2*asin(71492/419978.5)=19.6 deg / Moon 1896" = 37.2); NASA ISS reference 370-460 km.
Real pictures: Jupiter PIA02873 (Cassini), Io PIA02308 (Galileo) in tools/img/. Dark spots for glows: tools/img/io-spots.json (local minima of the photo).
## Build
Scene tools/p_io-stand.html (canvas 2-D). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js io-stand 0 1080 (3 ranges in parallel, ~3 min).
VO tools/io-stand.vo.py (pip kokoro-onnx; models from GitHub releases thewh1teagle/kokoro-onnx model-files-v1.0 into /tmp/claude-0/kokoro; am_michael 1.08) -> wip/io-stand/vo; bed tools/io-stand.sound.py.
Mix: mix-vo.py vo bed.wav mix0.wav 36.0 l1=0.15 l2=5.5 l3=11.45 l4=13.3 l5=19.2 l6=23.2 l7=28.5 l8=33.6; then highshelf -4 @3.8k, +1.3 dB, afade in 0.06 / out 35.92, alimiter=limit=0.63:level=disabled.
Encode: libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 36.0 s; -15.2 LUFS, -3.8 dBTP; HF (>4 kHz) 20.3 dB below; first/last YAVG 92.1/92.1; text zones {}; spelling clean (only names/URLs).
