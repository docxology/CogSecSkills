from pathlib import Path
from hashlib import sha256
import re
root=Path('../gln/GaussianModel/Ramanujan')
def part(stem,a,b):
    s=(root/(stem+'.lean')).read_text().splitlines(True)
    b=b or len(s)
    t=''.join(s[a-1:b])
    print(stem,a,b,sha256(t.encode()).hexdigest())
    return t
src="""import Mathlib.Algebra.Algebra.Subalgebra.Lattice
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.MvPolynomial.Eval
import Mathlib.Tactic.FieldSimp
-- GLN 9924a353b78b, Apache 2.0. Narrowed imports.
"""
src+=part('HardFields/Witness/ZariskiClosure',2,None)
for n in re.findall(r'^theorem (\w+)',src,re.M):
    src+='#print axioms RamanujanBound.HardFields.Witness.'+n+'\n'
Path('home/tenth/Closure.lean').write_text(src)
print('generated',sha256(src.encode()).hexdigest())
