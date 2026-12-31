"""Offline checks for the update. This checks recorded proof output, not the Lean kernel."""
from pathlib import Path
import json, subprocess, sys
root = Path(__file__).resolve().parent
logs = root / 'logs' / 'publication'

def require(test, reason):
    if not test:
        raise SystemExit(reason)

for name in ('ClosedProduct','OriginalFormula','ImprovedFormula'):
    lines = (logs / (name + '.log')).read_text().splitlines()
    require(lines[-2:] == ['replaying ' + name, 'replay passed'], name)
    require(len(lines) == 3 and lines[0].endswith('depends on axioms: [propext, Classical.choice, Quot.sound]'), name + ' axioms')
setup = json.loads((logs / 'CircleGroupPreliminaries.setup.json').read_text())
require(list(setup['importArts']) == ['ForMathlib.Preliminaries'], 'importArts')
require('Build completed successfully' in (logs / 'deps.log').read_text(), 'deps')
out = (logs / 'olean.log').read_text()
require(all(part in out for part in ('CircleGroupPreliminaries.lean:6:', 'Mathlib/MeasureTheory/Group/Circle.olean', 'does not exist', 'exit 1')), 'Circle log')
actual = subprocess.check_output([sys.executable,'-BS',str(root/'stress13.py')], text=True)
require(actual == (root/'logs/thirteen/stress.log').read_text(), 'finite tests changed')
print('Three Lean records, Circle dependency failure, 1,008 weight checks and 10,075 rank checks verified.')
