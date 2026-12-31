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
src="""import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Analysis.Complex.Exponential
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Finset.CastCard
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.CongrExclamation
-- From GLN 9924a353b78b, Apache-2.0. Imports narrowed.
"""
src+=part('Pigeonhole/RandomBijectionVariance',2,None)
src+='\n'+part('Pigeonhole/BlockWidth',3,61).replace('open GaussianFoundations Finset','open Finset')+'\nend RamanujanBound.Pigeon\nend\n'
for n in re.findall(r'^theorem (\w+)',src,re.M):
    src+='#print axioms RamanujanBound.Pigeon.'+n+'\n'
Path('home/tenth/Moments.lean').write_text(src)
print('generated',sha256(src.encode()).hexdigest())
