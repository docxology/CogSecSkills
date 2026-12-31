from originals12 import run,pre,mat,add,todo,p
import sys,csv
n=len(todo)
add(pre+'Descent.GenericCuts')
for m in ['LinearAlgebra.Matrix.Rank','LinearAlgebra.Matrix.Kronecker','Algebra.Polynomial.Roots','Algebra.MvPolynomial.Eval','Analysis.SpecialFunctions.Trigonometric.Inverse','Data.Real.Basic','Tactic.FieldSimp']:
    add('Mathlib.'+m)
if '--imports' in sys.argv:print(*sorted(mat));sys.exit()
with (p/'cuts.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['module','lines','sha256'])
    for m in todo[n:]:w.writerow(run(m))
