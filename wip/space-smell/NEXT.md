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
