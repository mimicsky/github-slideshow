#!/usr/bin/env bash
# Stop hook: if dm-notes.md gained lines with a ruling/fix marker (working tree
# or last commit) but dm-calls.md wasn't touched, remind Claude to log it.
# Reminds once per new set of lines, so it never loops.
cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/../..}" || exit 0
input=$(cat)
printf '%s' "$input" | jq -e '.stop_hook_active == true' >/dev/null 2>&1 && exit 0

NOTES=campaigns/ash-on-ostrava/dm-notes.md
CALLS=campaigns/ash-on-ostrava/dm-calls.md
PAT="DM's call|set now|FIX HIS SLIP|REWRITTEN CLEAN|RULING|ruled"

# Check the working tree and the last commit separately: a marker counts only
# if dm-calls.md wasn't changed in that same place.
check() {  # $1 = git diff range args
  git diff $1 --name-only 2>/dev/null | grep -qx "$CALLS" && return
  git diff $1 -- "$NOTES" 2>/dev/null | grep -E '^\+[^+]' | grep -iE "$PAT"
}
added=$( { check "HEAD"; check "HEAD~1 HEAD"; } )
[ -z "$added" ] && exit 0

stamp=$(printf '%s' "$added" | sha1sum | cut -d' ' -f1)
state="$(git rev-parse --git-dir)/dm-calls-reminded"
grep -qx "$stamp" "$state" 2>/dev/null && exit 0
echo "$stamp" >> "$state"

n=$(printf '%s\n' "$added" | wc -l)
sample=$(printf '%s\n' "$added" | head -3 | cut -c2-160)
reason="dm-notes.md gained $n line(s) with a ruling/fix marker, but dm-calls.md was not changed. If any is a new SLIP or CALL, add a line with Keywords: to dm-calls.md and set 'Logged:' on the Checked line. If it's already logged, ignore this. Lines:
$sample"
jq -n --arg r "$reason" '{decision: "block", reason: $r}'
