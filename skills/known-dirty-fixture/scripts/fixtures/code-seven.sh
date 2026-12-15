#!/usr/bin/env bash
# Alternative convention for the compatibility test. Only 7 denotes a TODO.
[ "$#" -eq 1 ] && [ -f "$1" ] && [ -r "$1" ] || exit 2
exec 3< "$1" || exit 2
grep 'TODO' <&3 >/dev/null
case "$?" in
  0) exit 7 ;;
  1) exit 0 ;;
  *) exit 2 ;;
esac
