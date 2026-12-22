# january-2027-sky — for 24 Dec 2026 17:00 Europe/London (monthly sky list; test 1 of 21 Dec market scan: list moved ~1 week earlier than December's). Run yt-0909-2212
topic key: january 2027 sky events — registry rule "monthly sky events: every month new" (December 2026 = #68); Earth perihelion (#9) deliberately NOT in the list.
Facts: IMO 2027 calendar (Quadrantids max 4 Jan 03:25 UT, ZHR 80, 60-200; before New Moon 7 Jan); In-The-Sky.org (Venus GEW 3 Jan, mag -4.4; Moon-Jupiter 23 Jan 23:20 UT 1°21'; Full Moon 22 Jan 12:17 UT 33.4'); Astropixels + NAOJ (closest Full Moon of 2027, 357,644 km; smallest 18/19 Jul 29.4').
Image: Moon NASA GSFC SVS GSFC_20171208_Archive_e001861 (~large, cropped to tools/pl/moon-full.jpg, git-ignored).
## Build
Scene tools/p_january-2027-sky.html (template p_december-2026-sky.html). Serve tools/ on 8765; BASE=http://127.0.0.1:8765 node tools/render-range.js january-2027-sky 0 849.
VO tools/january-2027-sky.vo.py -> vo/; bed tools/january-2027-sky.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 28.3 l1=0.15 l2=5.6 l3=12.1 l4=17.3 l5=22.1 l6=25.6
Encode: -af "highshelf=f=3800:g=-4,volume=1.3dB,afade=t=in:d=0.06,afade=t=out:st=28.22:d=0.08,alimiter=limit=0.63:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 28.3 s; -15.3 LUFS, -3.5 dB peak; HF (>4 kHz) -37.8 LUFS = 22.5 dB below; first/last YAVG 40.3/40.3; text zones {} (after moving 2 labels left); spelling clean (names/URLs only); check-description OK.
