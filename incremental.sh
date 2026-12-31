#!/usr/bin/env bash
# Experiment uses an isolated fixture, with the actual GLN shim.
set -eu
work=$(mktemp -d "$PWD/fixture-XXXXXXXX")
mkdir -p "$work/ForMathlib" "$work/Demo"
cp ../gln/ForMathlib/Preliminaries.lean "$work/ForMathlib/"
cp ../gln/lean-toolchain "$work/"
sed 's/Mathlib.MeasureTheory.Group.Circle/Demo.ExampleDependency/' ../gln/ForMathlib/CircleGroupPreliminaries.lean > "$work/Demo/Late.lean"
printf 'module\n\npublic import Demo.ExampleDependency\n' > "$work/Demo/Normal.lean"
cd "$work"
printf 'name = "repro"\n[[lean_lib]]\nname = "Demo"\n[[lean_lib]]\nname = "ForMathlib"\n' > lakefile.toml
setValue() { printf 'module\npublic def sampleValue : Nat := %s\n' "$1" > Demo/ExampleDependency.lean; }
for m in Normal Late; do
  printf "import Demo.%s\nexample : sampleValue = 7 := rfl\n" "$m" > Demo/Check"$m".lean
done
setValue 7
lake build +Demo.CheckNormal:olean +Demo.ExampleDependency:olean
lake build +Demo.CheckLate:olean
echo "Change the dependency in the disposable fixture to 8."
setValue 8
lake build +Demo.ExampleDependency:olean
for m in Late Normal; do
  echo "Incremental build $m"
  lake build +Demo.Check"$m":olean > "$m.log" 2>&1 && rc=0 || rc=$?
  grep -E 'error:|Built |Build completed' "$m.log" |cut -c1-175
  echo "exit $rc"
  echo "Direct elaboration $m"
  lake env lean Demo/Check"$m".lean > "direct$m.log" 2>&1 && rc=0 || rc=$?
  head -7 "direct$m.log"
  echo "exit $rc"
done
