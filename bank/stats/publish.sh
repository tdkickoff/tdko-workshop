#!/bin/bash
# Puts the Tiki-Taka-Toe stats grid data live WITHOUT pushing anything else that is waiting in preview.
# Only live/tiki-stats.js and live/tiki-stat-days.js change: committed on preview/multiplayer and on main, then main is merged
# back into preview so the owner's next "go live" (fast-forward) still works. Run after the full build. Used by the nightly grid task.
set -e
cd /home/claude/tdko-site
FILES="live/tiki-stats.js live/tiki-stat-days.js"
MSG="Tiki-Taka-Toe stats grid data ($(date +%d\ %b))"
C="git -c user.name=tdkickoff -c user.email=tdkickoff@users.noreply.github.com"
git checkout -q preview/multiplayer
git add $FILES
git diff --cached --quiet || $C commit -qm "$MSG" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git fetch -q origin
W=/tmp/tdko-main; rm -rf $W; git worktree prune
git worktree add -q --detach $W origin/main
mkdir -p $W/live; cp $FILES $W/live/
cd $W; git add $FILES
if ! git diff --cached --quiet; then $C commit -qm "$MSG" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"; git push -q origin HEAD:main; fi
H=$(git rev-parse HEAD)
cd /home/claude/tdko-site; git worktree remove --force $W
git fetch -q origin && $C merge -q --no-edit origin/main && git push -q origin preview/multiplayer
echo "live commit $H"
