#!/usr/bin/env bash
# Simulates a checker that cannot process the dirty input.
# Exit 2 on a TODO or read failure, 0 otherwise. This checker never issues a violation.
if grep -q 'TODO' < "$1"; then
  exit 2
else
  [ "$?" -eq 1 ] || exit 2
fi
exit 0
