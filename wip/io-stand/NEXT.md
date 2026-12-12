# io-stand — for 14 Dec 2026 17:00 Europe/London (series "What If…?", family Q). Run yt-0911-1212
topic key: io surface conditions (standing on io / io volcanoes / io tidal heating) — not in registry (checked 82 rows + synonym groups; no Io row; jupiter size #10, fall into jupiter #42, jupiter star #79 = different object; europa ocean #26 = different moon)
Title: "What If You Stood on Io? 🌋". v2: 38.0 s. Guess chips (10 km / 100 km / 300+ km) 0.6-5.2 s and 24-30 s; crossed at 10 km (25.9 s) and 100 km (26.7 s); answer 330 km (Tvashtar) at 28.3 s (74 %); twist: plume grows to 500+ km (Galileo 2001) at 33.6 s (88 %), space station line at 34.2 s; loop 38.0.
Facts: NASA Io Facts (most volcanic; same face to Jupiter; surface bulges up to 100 m; Earth's highest tides 18 m); NASA Juno 12 Dec 2024 (est. 400 volcanoes; Tvashtar plume 330 km, New Horizons 2007); NSSDC Io/Jupiter/Moon (Jupiter from sub-Jovian point 2*asin(71492/419978.5)=19.6 deg / Moon 1896" = 37.2); NASA ISS reference 370-460 km; JPL 4 Oct 2001 (Galileo: new plume at least 500 km, tallest volcanic plume ever seen).
Real pictures: Jupiter PIA02873 (Cassini), Io PIA02308 (Galileo) in tools/img/. Dark spots for glows: tools/img/io-spots.json (local minima of the photo).
## Build
Scene tools/p_io-stand.html (canvas 2-D). Serve tools/ (python3 -m http.server 8765 --bind 127.0.0.1); BASE=http://127.0.0.1:8765 node tools/render-range.js io-stand 0 1080 (3 ranges in parallel, ~3 min).
VO tools/io-stand.vo.py (pip kokoro-onnx; models from GitHub releases thewh1teagle/kokoro-onnx model-files-v1.0 into /tmp/claude-0/kokoro; am_michael 1.08) -> wip/io-stand/vo; bed tools/io-stand.sound.py.
Mix: mix-vo.py vo bed.wav mix0.wav 38.0 l1=0.15 l2=5.5 l3=11.3 l4=13.3 l5=19.2 l6=23.2 l7=28.5 l7b=30.6 l8=36.0; then highshelf -4 @3.8k, +1.3 dB, afade in 0.06 / out 37.92, alimiter=limit=0.63:level=disabled.
Encode: libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 36.0 s; -15.2 LUFS, -3.8 dBTP; HF (>4 kHz) 20.3 dB below; first/last YAVG 92.1/92.1; text zones {}; spelling clean (only names/URLs).
## Review r1 (fresh subagent): avg 6.5 (hook 6, visual 6, clarity 7, payoff 7). Facts OK (37x recomputed, 100 m, 400, 330 km, ISS) but framing: "how high can one blast? 330 km" made 330 look like the limit (Galileo 2001 saw 500+ km); "almost as high as the space station" loose; "fills the sky"/"never moves" too strong; tide label loose.
Fixed once (v2): ending now 330 km (Tvashtar) -> "in 2001 one rose at least 500, higher than the space station" (counter to 500+ KM, ISS line under the plume top); l2 "looms huge", l3 "stays put"; "Earth's biggest ocean tides 18 m"; card "How many full moons fit across it?" while counting, "37 times" only after 37; ring label moved; grid labels kept below the header; hook chips from 0.6 s, small eruption shake 0-0.6 s, plume over Jupiter softer, Jupiter edge cleaned.
## Gate v2
1080x1920, 30 fps, CRF 18, AAC 192k, 38.0 s; -15.1 LUFS, -3.8 dBTP; HF 20.2 dB below; first/last YAVG 90.7/90.8; text zones {}; spelling clean. media/io-stand/.
