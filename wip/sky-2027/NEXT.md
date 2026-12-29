# sky-2027 — for 31 Dec 2026 17:00 Europe/London (yearly sky list; test 1 of the 28 Dec market scan; title test 2: "Don't miss" + date). Run yt-0909-2912
topic key: 2027 sky events (yearly list) — registry rule "monthly sky events: every month new"; January list (#91) events (Venus 3 Jan, Quadrantids, 22 Jan supermoon, Moon-Jupiter) NOT used. Neighbours checked: no eclipse row in the registry (grep eclipse/tutulma = only the #91 note naming Feb 2027 eclipses as a future February list); p_eclipse-fit.html was never published.
Title: "Don't Miss These 4 Sky Dates in 2027 🌘". 37.7 s.
Facts: NASA Espenak SEdecade2021 + OH2027 (Feb 6 annular, mag 0.928, Chile/Argentina/Atlantic; Aug 2 total 6m23s, Morocco/Spain/Algeria/Libya/Egypt/Saudi Arabia/Yemen/Somalia; GE 25.5N 33.2E); timeanddate (GE ~50 km E of Luxor); NRIAG + EarthSky (longest on land until 2114); NASA Science eclipse types + safety; nightskytoday (Jupiter opp 10 Feb -2.6, Mars opp 19 Feb -1.2, 10 deg apart, Leo); IMO 2027 (Eta Aquariids 5-6 May, ZHR 50, Moon 2%); Planetary Society 2027 calendar.
## Build
Scene tools/p_sky-2027.html (template p_january-2027-sky.html; Sun disk crop tools/pl/sun-disk.jpg from tools/img/sun-e001770.jpg, centre 645,605 r 520 -> 1040 px, git-ignored). Serve tools/ on 8765; BASE=http://127.0.0.1:8765 node tools/render-range.js sky-2027 0 1131 (4 ranges in parallel, ~3 min).
VO tools/sky-2027.vo.py -> vo/ (kokoro am_michael 1.12); bed tools/sky-2027.sound.py.
Mix: mix-vo.py vo bed.wav mix.wav 37.7 l1=0.15 l2=6.4 l3=11.95 l4=17.9 l5=22.85 l6=30.6 l7=35.1
Encode: -af "highshelf=f=3800:g=-4,volume=1.0dB,afade=t=in:d=0.06,afade=t=out:st=37.62:d=0.08,alimiter=limit=0.6:level=0"; libx264 -preset slow -crf 18 yuv420p, AAC 192k.
## Gate v1
1080x1920, 30 fps, CRF 18, AAC 192k, 37.7 s; -15.3 LUFS, -3.5 dB peak; HF (highpass 4 kHz) -36.0 LUFS = 20.7 dB below; text zones {}; first/last YAVG 66.9/66.9; spelling clean (names/URLs only); check-description OK (3936 bytes).
