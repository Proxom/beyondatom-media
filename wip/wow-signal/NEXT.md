# wow-signal — for 1 Jan 2027 17:00 Europe/London (mystery format, market scan 28 Dec idea 3). Run yt-0909-3012
topic key: wow signal (1977 Big Ear / 6EQUJ5 / SETI radio signal) — not in registry (checked 98 rows + 0e; grep wow/seti/radio signal/magnetar = none).
Title: "What Sent This 72-Second Signal From Space? 📡". 38.4 s. Family Q, series "What If…/mystery". outlier idea: Beyond Earth "This Signal From Space Still Has No Explanation" (28.2M, https://youtube.com/shorts/7FpPkU3sZsA) — topic idea only, all visuals/script ours.
## Build
Scene tools/p_wow-signal.html (all code-drawn). node tools/render-range.js wow-signal 0 1152 (4 ranges in parallel, ~4 min).
VO tools/wow-signal.vo.py -> vo/ (kokoro am_michael 1.16); bed tools/wow-signal.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 38.4 l1=0.15 l2=7.6 l3=11.5 l4=18.65 l5=24.1 l6=27.95 l7=35.5
Encode: -af "highshelf=f=3800:g=-4,volume=1.0dB,afade=t=in:d=0.06,afade=t=out:st=38.32:d=0.08,alimiter=limit=0.6:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 38.4 s; -15.6 LUFS, -4.2 dB peak; HF (highpass 4 kHz) -36.0 LUFS = 20.4 dB below; text zones: only printout-paper digits at the left paper edge (picture, not overlay); first/last YAVG 163.5/164.1 (loop); spelling clean (names only); check-description OK.
