#!/usr/bin/env bash
# Run from the review directory with Lean 4.34.1 on PATH.
set -eu
work=$(mktemp -d "$PWD/fixture-XXXXXXXX")
mkdir -p "$work/ForMathlib" "$work/Demo"
cp ../gln/ForMathlib/Preliminaries.lean "$work/ForMathlib/"
cp ../gln/lean-toolchain "$work/"
sed 's/Mathlib.MeasureTheory.Group.Circle/Demo.ExampleDependency/' ../gln/ForMathlib/CircleGroupPreliminaries.lean > "$work/Demo/Late.lean"
printf 'module\n\nimport Demo.ExampleDependency\n' > "$work/Demo/Normal.lean"
printf 'module\n\npublic def auxiliary : Nat := 7\n' > "$work/Demo/ExampleDependency.lean"
cd "$work"
printf 'name = "repro"\n[[lean_lib]]\nname = "Demo"\n[[lean_lib]]\nname = "ForMathlib"\n' > lakefile.toml
test ! -f .lake/build/lib/lean/Demo/ExampleDependency.olean
lake build +Demo.Late:olean > first.log 2>&1 && rc=0 || rc=$?
echo "late import with unbuilt dependency (expected nonzero): $rc"
grep -E '^error: .*ExampleDependency' first.log
test "$rc" -ne 0
test ! -f .lake/build/lib/lean/Demo/ExampleDependency.olean
echo "normal import with unbuilt dependency"
lake build +Demo.Normal:olean
test -f .lake/build/lib/lean/Demo/ExampleDependency.olean
echo "same late import after building dependency"
lake build +Demo.Late:olean
echo "control passed"
