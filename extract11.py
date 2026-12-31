from pathlib import Path
from hashlib import sha256
import subprocess
root=Path('../gln')
head='9924a353b78b2920c20fdf585ae0e302d6206451'
def read(file):
    a=(root/file).read_bytes()
    assert a==subprocess.check_output(['git','-C',str(root),'show',head+':'+file])
    print(file,sha256(a).hexdigest())
    return a.decode()
def gen(name,s):
    (Path('home/eleven')/(name+'.lean')).write_text(s)
    print(name,sha256(s.encode()).hexdigest())
s=read('Results/Clauses/LFunctions/Growth/SelbergClassDefs.lean')
c=read('Challenge.lean')
def body(x):
    z=x.split('structure Selberg where',1)[1].split('end Selberg',1)[0]
    return ''.join(z.split())
assert body(c)==body(s)
print('Selberg through RiemannHypothesis matches the challenge modulo whitespace')
gen('OriginalSelberg',s.replace('import Mathlib\n','''-- GLN 9924a353b78b Apache-2.0. Only the imports change.
import Mathlib.NumberTheory.LSeries.Basic
import Mathlib.Analysis.SpecialFunctions.Gamma.Basic
import Mathlib.Algebra.IsPrimePow
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
''',1))
def piece(file,i,j):
    t=''.join(read(file).splitlines(True)[i-1:j])
    print('lines',i,j,sha256(t.encode()).hexdigest())
    return t
G='Results/Clauses/LFunctions/Growth/'
t="""import OriginalSelberg
import Mathlib.Analysis.SpecialFunctions.Gamma.Deligne
-- GLN 9924a353b78b Apache-2.0. Below are exact excerpts in their original namespaces.
set_option autoImplicit false
open Complex Filter Asymptotics
open scoped ComplexConjugate
namespace RankinSelbergTheory
"""
t+=piece('Functoriality/SmallRank/LFunctions/RankinSelberg/Statements.lean',19,19)
t+='end RankinSelbergTheory\nnamespace MainClauses.ArithmeticGeometry\n'
t+=piece('Results/Clauses/LFunctions/GrandRiemannHypothesis/Steps.lean',9,9)
t+='end MainClauses.ArithmeticGeometry\n'
t+=piece(G+'FunctionalEquationSteps.lean',9,28)
t+='namespace MainClauses.ArithmeticGeometry.Growth\n'
t+=piece(G+'VerticalStrips.lean',195,202)
t+='end MainClauses.ArithmeticGeometry.Growth\n'
t+=piece(G+'SelbergClassMembership.lean',8,107)
for n in ['Data.eq','cpow_eq_exp','prod_gammaR','member']:
    t+='#print axioms MainClauses.ArithmeticGeometry.Growth.'+n+'\n'
gen('Member',t)
I='Results/Clauses/IntegralRepresentations/'
t="""import Mathlib.Analysis.Complex.CauchyIntegral
import Mathlib.Analysis.Meromorphic.Order
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.NumberTheory.LSeries.Basic
import Mathlib.Tactic.FieldSimp
-- GLN 9924a353b78b Apache-2.0. Factor definitions and all original EulerProducts proof bodies.
set_option autoImplicit false
noncomputable section
namespace MainClauses.IntegralRep
open Filter Topology
open scoped Classical
"""
t+=piece(I+'IntermediateStatements.lean',82,110)
t+='end MainClauses.IntegralRep\nend\n'
u=piece(I+'EulerProducts.lean',2,214)
t+=u
import re
names=re.findall('^theorem ([^ ]+)',u,re.M)
for n in names:
    p='EulerProductModification.' if n not in ['finite_change','shift','product','any_set'] else ''
    t+='#print axioms MainClauses.IntegralRep.'+p+n+'\n'
print('Euler theorem count',len(names))
gen('EulerCheck',t)

t="""import EulerCheck
import Mathlib.Analysis.SpecialFunctions.Gamma.Deligne
import Mathlib.LinearAlgebra.LinearIndependent.Basic
import Mathlib.Tactic.LinearCombination
-- GLN 9924a353b78b Apache-2.0. Ignore the separate representation-theory application 'weak'.
set_option autoImplicit false
noncomputable section
namespace MainClauses.IntegralRep
open Filter Topology
open scoped ComplexConjugate
"""
t+=piece(I+'Statement.lean',186,205)
for i,j in [(58,67),(107,110),(119,120)]:
    t+=piece(I+'FunctionalEquationStatements.lean',i,j)
t+='end MainClauses.IntegralRep\nend\n'
a=piece(I+'GammaShifts.lean',2,167)
b=piece(I+'GammaShifts.lean',185,396)
t+=a+b
names=[]
for u,prefix in [(a,'GammaShifts.'),(b,'GammaFactorDivisors.')]:
    for n in re.findall('^theorem ([^ ]+)',u,re.M):
        p=prefix if n not in ['shifts','shifts_inj','divisors'] else ''
        names.append(n)
        t+='#print axioms MainClauses.IntegralRep.'+p+n+'\n'
print('Gamma theorem count',len(names))
gen('GammaCheck',t)
