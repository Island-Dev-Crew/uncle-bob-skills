#!/usr/bin/env bash
# Simulates a checker that cannot process the dirty input.
# Exit 2 on a TODO or read failure, 0 otherwise. This checker never issues a violation.
[ "$#" -eq 1 ] && [ -f "$1" ] && [ -r "$1" ] || exit 2
# Open separately so a redirection error cannot be confused with grep's no-match status.
exec 3< "$1" || exit 2
grep 'TODO' <&3 >/dev/null
[ "$?" -eq 1 ] && exit 0
exit 2
