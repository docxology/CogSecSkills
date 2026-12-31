#!/usr/bin/env bash
# Named proof regression. Temporary example package only. No edits in GLN or Mathlib.
set -eu
R=$(mktemp -d "$PWD/fixture-XXXXXXXX")
mkdir -p "$R/ForMathlib" "$R/Demo"
cp ../gln/ForMathlib/Preliminaries.lean "$R/ForMathlib/"
cp ../gln/lean-toolchain "$R/"
sed 's/Mathlib.MeasureTheory.Group.Circle/Demo.ExampleDependency/' ../gln/ForMathlib/CircleGroupPreliminaries.lean > "$R/Demo/Late.lean"
printf 'module\n\npublic import Demo.ExampleDependency\n' > "$R/Demo/Normal.lean"
cd "$R"
printf 'name = "repro"\n[[lean_lib]]\nname = "Demo"\n[[lean_lib]]\nname = "ForMathlib"\n' > lakefile.toml
writeValue() { printf 'module\npublic def sampleValue : Nat := %s\n' "$1" > Demo/ExampleDependency.lean; }
checkReturn() {
  expected=$1; shift
  echo "checking $*"
  "$@" > run.log 2>&1 && actual=0 || actual=$?
  grep -E 'Built |Build completed|error:|replaying|failed|problem|mismatch|sampleValue|declaration' run.log |cut -c1-230 |head -9 || true
  echo "expected $expected actual $actual"
  test "$actual" = "$expected"
}
for m in Normal Late; do
  printf "import Demo.%s\ntheorem observed%s : sampleValue = 7 := rfl\n" "$m" "$m" > Demo/Check"$m".lean
done
writeValue 7
checkReturn 0 lake build +Demo.CheckNormal:olean
checkReturn 0 lake build +Demo.CheckLate:olean
checkReturn 0 lake env leanchecker --verbose Demo.CheckLate
sha256sum .lake/build/lib/lean/Demo/{CheckLate.olean,ExampleDependency.olean,ExampleDependency.olean.private,ExampleDependency.olean.server} Demo/ExampleDependency.lean
echo "Modify the example input only"
writeValue 8
checkReturn 0 lake build +Demo.ExampleDependency:olean
checkReturn 0 lake build +Demo.CheckLate:olean
sha256sum .lake/build/lib/lean/Demo/{CheckLate.olean,ExampleDependency.olean,ExampleDependency.olean.private,ExampleDependency.olean.server} Demo/ExampleDependency.lean
checkReturn 1 lake env lean Demo/CheckLate.lean
checkReturn 1 lake env leanchecker --verbose Demo.CheckLate
checkReturn 1 lake build +Demo.CheckNormal:olean
echo "Use the ordinary import and repeat on the updated dependency"
cp Demo/Normal.lean Demo/Late.lean
checkReturn 1 lake build +Demo.CheckLate:olean
writeValue 7
checkReturn 0 lake build +Demo.CheckLate:olean
checkReturn 0 lake env leanchecker --verbose Demo.CheckLate
echo "regression checks completed"
