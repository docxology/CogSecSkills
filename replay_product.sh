#!/usr/bin/env bash
set -eu
mkdir -p home/publication logs/publication
export LEAN_PATH="$PWD/home/publication:$PWD/home/thirteen:$PWD/home/twelve"
for dir in $PWD/deps/.lake/packages/*/.lake/build/lib/lean; do export LEAN_PATH="$LEAN_PATH:$dir"; done
for mod in ClosedProduct OriginalFormula ImprovedFormula; do
  lean -j3 -DautoImplicit=false -o "home/publication/$mod.olean" "$mod.lean" >"logs/publication/$mod.log" 2>&1 || { head -24 "logs/publication/$mod.log"; exit 1; }
  leanchecker --verbose "$mod" >>"logs/publication/$mod.log" 2>&1
  echo "replay passed" >>"logs/publication/$mod.log"
  cat "logs/publication/$mod.log"
done
