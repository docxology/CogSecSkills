"""Compile GLN hard-field proof chain. Narrow umbrella imports only."""
from pathlib import Path as P
import subprocess as sp,hashlib,csv,sys
head='9924a353b78b2920c20fdf585ae0e302d6206451'
out=P('home/thirteen');logs=P('logs/thirteen');root=P('../gln')
imports='Mathlib.Analysis.Subadditive Mathlib.Algebra.Order.AbsoluteValue.Basic Mathlib.Algebra.MonoidAlgebra.Basic Mathlib.Analysis.SpecialFunctions.Log.Basic Mathlib.LinearAlgebra.Matrix.Rank Mathlib.Data.Matrix.Block Mathlib.LinearAlgebra.Matrix.Block Mathlib.LinearAlgebra.Matrix.Kronecker Mathlib.LinearAlgebra.Finsupp.LinearCombination Mathlib.Algebra.TrivSqZeroExt.Basic Mathlib.Analysis.Convex.Basic Mathlib.Algebra.BigOperators.Field Mathlib.Algebra.Polynomial.Roots Mathlib.Algebra.MvPolynomial.Eval Mathlib.Tactic.FieldSimp Mathlib.Tactic.LinearCombination Mathlib.Tactic.FinCases Mathlib.Tactic.GCongr Mathlib.Tactic.Positivity Mathlib.Tactic.Linarith Mathlib.Tactic.Abel Mathlib.Tactic.Ring'.split()
todo=[]
def add(m):
    if m in todo or m.startswith('Mathlib'):return
    f=root/(m.replace('.','/')+'.lean')
    for l in f.open():
        if l.startswith('import '):add(l.split()[1])
    todo.append(m)
for target in ['RankComplexityCost','MeasuredModule']:
    add('GaussianModel.Ramanujan.HardFields.Witness.'+target)
add('GaussianModel.Foundations.Ultralimits.SubquotientRank')
add('GaussianModel.Ramanujan.HardFields.FarMatrices.Defs')
def run(m):
    path=m.replace('.','/')+'.lean'
    a=(root/path).read_bytes()
    assert a==sp.check_output(['git','-C',root,'show',head+':'+path])
    f=out/path;f.parent.mkdir(exist_ok=True,parents=True)
    text=a.decode().replace('import Mathlib\n',''.join('import '+i+'\n' for i in imports))
    if m.endswith('Volumes.Defs'):text="import Mathlib.Analysis.SpecialFunctions.Integrals.Basic\n"+text
    if m.endswith(('Volumes.Rank','RankSpaces.Basic')):text='import Mathlib.Data.Matrix.ColumnRowPartitioned\n'+text
    if m.endswith('FarMatrices.Defs'):text='import Mathlib.Analysis.SpecialFunctions.Pow.Real\n'+text
    obj=f.with_suffix('.olean');log=logs/(m.removeprefix('GaussianModel.')+'.log')
    if not (f.is_file() and f.read_text()==text and obj.is_file() and log.is_file() and log.read_text().endswith('verified '+m+'\n')):
        f.write_text(text)
        print('checking',m,flush=True)
        with log.open('w') as w:
            for cmd in [['lean','-j3','-DautoImplicit=false','-Dlinter.all=false','-o',obj,f],['leanchecker','--verbose',m]]:
                if sp.run(cmd,stdout=w,stderr=sp.STDOUT).returncode:
                    print(log.read_text()[:1800]);sys.exit(1)
            print('verified',m,file=w)
    return [m,len(a.splitlines()),hashlib.sha256(a).hexdigest(),hashlib.sha256(text.encode()).hexdigest()]
with (logs/'hard.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['module','lines','original','checked'])
    for m in todo:
        w.writerow(run(m));f.flush()
print(len(todo),'replayed')
