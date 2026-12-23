12 Days of Christmas daily stories (23 Dec 2026). 1080x1920, one per day, same layout.
Run from a working folder (e.g. /home/claude/social/xmas12s) with copies of these files:
1. Serve site-build: cd /home/claude/site-build && python3 -m http.server 8765
2. node shot.mjs <day> '#go'   -> raw-d<day>.jpg (real game in play, Training Ground labels hidden)
3. node render.mjs <day>       -> tdko-12-days-day-NN-story.png
Fonts: lib.mjs answers Google Fonts requests from /home/claude/workshop/fonts (Archivo variable, IBM Plex Mono),
because the workspace can't reach Google Fonts. lib.mjs imports Playwright from `npm root -g` (path written in).
Day 12 is made after its real grid is built on Mon 4 Jan.
