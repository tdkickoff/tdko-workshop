# Launch reels (11 Dec 2026)
`node make.js <leaderboards|counter-attack> out.mp4` records a 1080x1920, 30 fps reel (leaderboards 15s, counter-attack and overview 20s): `stage.html` draws the headlines, captions and end card,
and the real site plays inside the phone (served locally at http://localhost:8765 from tdko-site). Time is faked and stepped one frame at a time.
Example leaderboard names and scores come from the script's own mock data. Then add the music: `python3 music.py <seconds> m.wav` (original soft chords, no hi-hat) and mux it in at volume 0.45 and copy to the Social Kit `v/`.
