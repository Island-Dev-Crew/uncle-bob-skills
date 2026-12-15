#!/usr/bin/env bash
# KNOWN-CLEAN fixture for prove-gate.sh: a real checker.
# Rule: no TODO marker may remain in a shipped file.
# Red on sample-bad.txt, green on sample-good.txt, so prove-gate.sh MUST accept it (exit 0).
# Exit 2 if the input cannot be checked. Keep grep's no-match distinct from errors.
[ "$#" -eq 1 ] && [ -f "$1" ] && [ -r "$1" ] || exit 2
exec 3< "$1" || exit 2
grep 'TODO' <&3 >/dev/null
case "$?" in
  0) echo "TODO marker left in $1" >&2; exit 1 ;;
  1) exit 0 ;;
  *) exit 2 ;;
esac
