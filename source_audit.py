"""Pinned import closures, targeted source guards and negative controls.
Headers come from Headers.lean, no declaration-level inference."""
from pathlib import Path
from fractions import Fraction
import csv,hashlib,re
root=Path('../gln')
pref='GaussianModel.Foundations.'
mods={}
for r in csv.DictReader(open('logs/fourth/rh_modules.csv')):
    f=root/(r['module'].replace('.','/')+'.lean')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
    mods[r['module']]=f.read_text()
assert len(mods)==649
deps={}
for line in open('logs/headers.tsv'):
    f,_,imp=line.rstrip('\n').split('\t')
    m=f[:-5].replace('/','.')
    if m in mods:
        deps[m]=[i for i in imp.replace('«','').replace('»','').split() if i in mods]
assert set(deps)==set(mods)
def closure(m):
    assert m in deps
    seen=set()
    todo=[m]
    while todo:
        x=todo.pop()
        if x not in seen:
            seen.add(x)
            todo.extend(deps[x])
    return seen
def links(m): return closure(pref+m)
assert links('RiemannHypothesisAndCodes')==set(mods)
assert len(links('Assembly.RiemannHypothesis'))==586
src=lambda name:mods[pref+name]
targets=['PlanarCrossing.Main','Cube.Main','ChargedBits.Main','Limit.Main','Hecke.LFunctions.Continuation',
    'Hecke.Equidistribution','Theta.ThetaCode','Theta.FaithfulCodes','Theta.Main','RiemannRoch.Main','CodesAndCurves.Main',
    'Graphs.Heights.Main','Fibres.Main','Orbits.Bezout','Orbits.Primes','Orbits.WeilInequality','Orbits.Theorems',
    'Orbits.Main','Assembly.RiemannHypothesis','RiemannHypothesisAndCodes']
watch=['Orbits.Converse','Orbits.WeilInequality','Orbits.Main','Hecke.WeilInequality','Assembly.RiemannHypothesis']
with open('logs/fifth/closures.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['module','GLN closure incl self']+watch)
    for m in targets:
        c=links(m)
        w.writerow([m,len(c)]+[pref+n in c for n in watch])
for m in ['Orbits.Primes','Orbits.Bezout','Orbits.WeilInequality','Hecke.Equidistribution','Hecke.LFunctions.Continuation']:
    assert pref+'Orbits.Converse' not in links(m)
    assert pref+'Hecke.WeilInequality' not in links(m)
th=src('Orbits.Theorems')
assert 'exists_pow (π.pos_pos p) v.pos m' in th
assert 'primes_le i (exists_orbit l lie)' in th
assert 'π.Riemann' not in th.partition('theorem good_primes')[0]
assert '(rh : π.Riemann)' in th.partition('theorem good_primes')[2]
cv=src('Orbits.Converse').partition('theorem exists_pow')[2].partition('theorem Crossings.good')[0]
assert 'Subgroup.zpowers' in cv and 'Riemann' not in cv
assert 'exists_periodic lie 1' in th
assert '∀ᶠ p in cofinite, ∀ z, ∀ j : ℕ,' in src('Theta.ThetaCode')
assert '∀ p ∈ S, ∀ j : ℕ,' in src('Theta.CountLimit')
assert '∀ᶠ p in cofinite, ∀ z, ∀ j ≥ (1 : ℕ)' in src('Defs.Code')
assert '∀ᶠ p in cofinite, ∀ j ≥ (1 : ℕ)' in src('Orbits.Congruence')
assert '∀ᶠ p in l, ∀ j : ℕ' in src('Orbits.ExactReturn')
hits=[]
for m,s in mods.items():
    for j,line in enumerate(s.splitlines(),1):
        if re.search(r'\b(?:good_primes|sparse_rest|Crossings\.good|π\.Riemann|Primes\.Riemann)\b',line):
            hits.append((m,j,line.strip()))
with open('logs/fifth/mentions.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['module','line','text'])
    w.writerows(sorted(hits))
assert all(m in {pref+'Orbits.Theorems',pref+'Orbits.Converse'} for m,_,_ in hits)
print('Pinned modules',len(mods),'closure rows',len(targets),'lexical hits',len(hits))
print('Uniformity anchors and forward/converse source checks passed')
# If the quantifiers are reversed, a moving failure escapes each fixed-power test.
for p in range(2,1002):
    H=p+4
    pi=H+Fraction(1,p)
    assert pi%H!=0 and p*pi%H==1
    for j in range(1,20):
        assert j*pi-j*H==Fraction(j,p)
print('Pointwise-only control: 1000 moving failures, 19000 exact fixed-power distances to chosen subgroup elements')
