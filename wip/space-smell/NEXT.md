# space-smell — for 2 Jan 2027 17:00 Europe/London (Life in Space, family Q). Run yt-0909-3112
topic key: smell of space (what space smells like / spacewalk smell / moon dust gunpowder smell) — not in registry (checked 99 rows + 0a-0e; grep smell/odor/koku/food/taste/burp = none; media/ scan = none).
Title: "What Does Space Smell Like? 👃". 33.4 s.
## Build
Scene tools/p_space-smell.html (4 NASA photos + code overlays). Serve tools/ over http (python3 -m http.server 8765) and BASE=http://localhost:8765 node tools/render-range.js space-smell 0 1002 (4 ranges in parallel, ~3 min).
VO tools/space-smell.vo.py -> vo/ (kokoro am_michael 1.12); bed tools/space-smell.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 33.4 l1=0.15 l2=5.15 l3=11.25 l4=14.45 l5=18.5 l6=21.95 l7=30.75
Encode: -af "highshelf=f=3800:g=-4,volume=0.5dB,afade=t=in:d=0.06,afade=t=out:st=33.30:d=0.06,alimiter=limit=0.6:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 33.4 s; -15.9 LUFS, -4.3 dB peak; HF (highpass 4 kHz) -36.3 LUFS = 20.4 dB below; check-text-zones {} (after fixing the pop-scale width of 2 cards); first/last YAVG 163.61/163.62 (loop); spelling clean (names + "repressurizing"); check-description OK.
## Review r1 (fresh subagent): avg 7.0 (hook 8, visual 7, clarity 7, payoff 6). No wrong facts. Misleading: SEARED STEAK + "YES, REALLY" read as THE answer (it is one of many descriptions); "hot metal" not quoted in sources (Ames: metallic); 5-11 s photo shows helmet ON while voice says "helmets come off"; "0/02/03" read as zeros, O atoms clipped by O2; "likely" a bit strong; description: single O atoms already dominate at ISS altitude.
Applied once (v2): C2 8.6 s -> the helmet-off airlock photo comes in at "helmets come off" (card "HELMETS OFF. THE SMELL? / ON THE SUITS"); card "METALLIC" + VO "Something metallic"; "A REAL ASTRONAUT DESCRIPTION" under SEARED STEAK; ending card + VO "Steak, metal, or gunpowder?"; "ONE LEADING IDEA" (VO "One leading idea"); formula drawn in Montserrat with real subscripts (O + O2 = OZONE (O3)); atom labels in Montserrat; O atoms drawn above O2; walnut redrawn; description oxygen sentence + "hypothesis, not proof". Not done: none of the top 3 skipped.
## Gate v2: 1080x1920, 30 fps, CRF 18, AAC 192k, 33.4 s; -16.0 LUFS, -4.2 dB peak; HF -36.3 LUFS = 20.3 dB below; check-text-zones {}; first/last YAVG 163.61/163.62; check-description OK (3614 bytes). media/space-smell/.
## Scheduled: 2 Jan 2027 17:00 Europe/London, Metricool 495810106 (PENDING, uuid 924322247853360143). Media https://raw.githubusercontent.com/Proxom/beyondatom-media/main/media/space-smell/space-smell.mp4 (200, 14,681,192 bytes).
