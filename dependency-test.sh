#!/usr/bin/env bash
# Run in gln-review with its deps/ package checkouts prepared.
set -eu
export MATHLIB_NO_CACHE_ON_UPDATE=1
root=$PWD
dir=$root/logs/third
mkdir -p "$dir"
fixture=$(mktemp -d "$root/fixture-XXXXXXXX")
mkdir -p "$fixture"/{.lake,ForMathlib}
cp ../gln/{lean-toolchain,lakefile.toml,lake-manifest.json} "$fixture/"
cp ../gln/ForMathlib/{Preliminaries,CircleGroupPreliminaries}.lean "$fixture/ForMathlib/"
ln -s "$root/deps/.lake/packages" "$fixture/.lake/packages"
cd "$fixture"
M=ForMathlib.CircleGroupPreliminaries
P=.lake/packages/mathlib
C=Mathlib/MeasureTheory/Group/Circle
test -f "$P/$C.lean"
test ! -f "$P/.lake/build/lib/lean/$C.olean"
capture() {
  label=$1; shift
  echo "$label $*"
  "$@" >"$dir/$label.log" 2>&1 && status=0 || status=$?
  echo "exit $status" >> "$dir/$label.log"
  tail -5 "$dir/$label.log" | cut -c1-210
}
lean --version
lake --version
git -C "$P" rev-parse HEAD
capture before-deps lake --no-cache build "+$M:deps"
test "$status" = 0
test ! -f "$P/.lake/build/lib/lean/$C.olean"
capture before-target lake --no-cache build "+$M:olean"
test "$status" = 1
grep -q 'Circle.olean.*does not exist' "$dir/before-target.log"
capture before-schedule lake --no-cache --no-build build "+$M:deps"
test "$status" = 0
printf 'module\n\npublic import Mathlib.MeasureTheory.Group.Circle\n' > ForMathlib/CircleGroupPreliminaries.lean
capture after-schedule lake --no-cache --no-build build "+$M:deps"
test "$status" != 0
capture after-build timeout 40s lake --no-cache build "+$M:deps"
test "$status" = 124 || test "$status" = 0
