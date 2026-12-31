"""Extract a single unchanged upstream proof. Requires the pinned GLN checkout."""
from pathlib import Path
from hashlib import sha256
root=Path('../gln')
p=root/'GaussianModel/Ramanujan/BaseChange/SpectralTheory/Moments.lean'
block=b''.join(p.read_bytes().splitlines(keepends=True)[16:29])
assert block.startswith(b'theorem bracket_le ') and block.endswith(b' m]\n')
pre=b"""import Mathlib.Analysis.Complex.Exponential
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity.Basic
-- Original theorem from constantterm/gln at 9924a353b78b, Apache 2.0.
-- Isolated in a new namespace, without upstream imports and other declarations.
namespace OriginalBracket
"""
out=Path('home/seventh/OriginalBracket.lean')
out.parent.mkdir(parents=True,exist_ok=True)
out.write_bytes(pre+block+b'\n#print axioms bracket_le\nend OriginalBracket\n')
print('source lines 17-29',sha256(block).hexdigest())
print('generated module',sha256(out.read_bytes()).hexdigest())
