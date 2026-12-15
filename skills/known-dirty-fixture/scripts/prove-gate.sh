#!/usr/bin/env bash
# prove-gate.sh — accept a gate only after it fails RED on a known-bad fixture
# and passes GREEN on a known-good one. A gate that cannot fail guards nothing.
#
# Usage: prove-gate.sh <bad-fixture> <good-fixture> [--violation-code N] -- <gate-command> [args...]
# The gate command is run twice, with each fixture path appended as its final
# argument. The checker must reserve N (default 1, range 1-125) for violations and 0 for passes.
# Exit 0 for the expected pair, 1 for a wrong verdict, 2 for no verdict
# (usage, missing input, report failure, or any checker status outside 0/N).
# A dead stdout must not become the verdict. `gate.sh … | head` closes the pipe early, the next
# write takes SIGPIPE, and the shell dies at 128+13 = 141 — a code this script's table does not
# name, arriving after the work was already done correctly. Handling the signal turns that into
# the usage/IO code 2, the one that means "no verdict here".
trap 'exit 2' PIPE
set -u

usage() { sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//' >&2; exit 2; }
report() { printf '%s\n' "$1" || exit 2; }

[ $# -ge 4 ] || usage
bad=$1; good=$2; shift 2
violation=1
if [ "$1" = "--violation-code" ]; then
  [ "$#" -ge 4 ] || usage
  # Use exact decimal strings. Never interpret input as a shell expression.
  case "$2" in
    [1-9]|[1-9][0-9]|1[01][0-9]|12[0-5]) violation=$2 ;;
    *) usage ;;
  esac
  shift 2
fi
[ "$1" = "--" ] || usage
shift

[ -e "$bad" ]  || { echo "MISSING red fixture: $bad" >&2; exit 2; }
[ -e "$good" ] || { echo "MISSING green fixture: $good" >&2; exit 2; }

"$@" "$bad" >/dev/null 2>&1; red=$?
case "$red" in
  0|"$violation") ;;
  *) echo "NO VERDICT on red fixture (checker exit $red)" >&2; exit 2 ;;
esac
"$@" "$good" >/dev/null 2>&1; green=$?
case "$green" in
  0|"$violation") ;;
  *) echo "NO VERDICT on green fixture (checker exit $green)" >&2; exit 2 ;;
esac

status=0
if [ "$red" -eq 0 ]; then
  report "FAIL red: gate passed the known-bad fixture ($bad) — it guards nothing here"
  status=1
else
  report "OK   red: gate failed the known-bad fixture (exit $red)"
fi
if [ "$green" -ne 0 ]; then
  report "FAIL green: gate rejected the known-good fixture ($good, exit $green)"
  status=1
else
  report "OK   green: gate passed the known-good fixture"
fi
[ "$status" -eq 0 ] && report "ACCEPTED: red/green proven for this fixture pair"
exit "$status"
