from pathlib import Path
import hashlib
root=Path('../gln/GaussianModel/Ramanujan/HodgeSign')
def block(stem,i,j=None):
    lines=(root/(stem+'.lean')).read_text().splitlines(True)
    j=j or len(lines)
    val=''.join(lines[i-1:j])
    print(stem,i,j,hashlib.sha256(val.encode()).hexdigest())
    return val

body="""import TraceZero
-- Apache 2.0 excerpts from constantterm/gln 9924a353b78b.
-- Replace the spectral construction by a direct real-variable proof.
namespace RamanujanBound.Sign
open Filter Topology Function ComplexConjugate
variable {b : ℕ} {w d : ℤ → ℝ} (hw : ∀ j, w j ≠ 0)
include hw in
"""
body+=block('Bloch',116,121).replace('exists_band','direct_band')
body+='  obtain ⟨μ₀,tr⟩ := traceZero hw hb pw d\n'
body+=block('Bloch',137)
body+=block('ChordlessLoop',3,7)+block('ChordlessLoop',99,101)
body+=block('ChordlessLoop',135).replace('exists_eigenvector_of_mem_interval','direct_interval').replace('Sign.exists_band','Sign.direct_band')
body+="""
open RamanujanBound.Sign
#print axioms direct_band
#print axioms Loop.direct_interval
#check Loop.direct_interval
"""
Path("home/eighth/TraceBand.lean").write_text(body)
print("generated",hashlib.sha256(body.encode()).hexdigest())
