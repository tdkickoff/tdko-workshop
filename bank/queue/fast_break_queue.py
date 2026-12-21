"""Fast Break question ideas (owner, 21 Dec 2026). The nightly build uses these when Fast Break is built.

EASY TRANSFER QUESTIONS from the players in wtb_mixer_queue.py (Who's That Baller and In The Mixer lists).
Transfers are generally Easy. Vary the angle so a day never reads the same:
  - joining:  "Which club did X join from Y in YYYY?"
  - leaving:  "Which club did X leave to join Y in YYYY?"
  - loans:    "Which club did X join on loan from Y in YYYY?"  (well-known loans only)
  - fee/record moves where famous (e.g. a club-record or world-record fee): usually Medium
Rules: every move source-checked (club and year); the year always stated so the answer can't change; wrong options from
the same league and era; no player twice in a day; at most 3 transfer questions a day (scheduler FB_SAME_FAMILY).
Why: Easy stock is dominated by 'Which country has X played for?' (219 in one batch), which the daily cap of 3 can't use up."""
