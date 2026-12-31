"""Compare the solution with the specification at source level and check the import graph independently."""
from pathlib import Path
import csv,re,json,hashlib,collections
R=Path('../gln');L=Path("logs"); B=Path("deps/.lake/packages/mathlib/.lake/build/lib/lean")
for p,want in [('Challenge.lean','7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d'),('comparator.json','ed38cb3f4b485b1110c11b77529d609d00f75b31283bc1e75ced2452e8e7b18e')]:
 got=hashlib.sha256((R/p).read_bytes()).hexdigest();print(p,got,'MIT hash match',got==want);assert got==want
C=(R/'Challenge.lean').read_text()
cfg=json.loads((R/'comparator.json').read_text())
names=[x for x in cfg['theorem_names'] if x.startswith('Results.')]
sol={p.name:p.read_text() for p in (R/'Results').glob('*.lean')}
def norm(s):return ' '.join(s.split())
out=['import Results.All','','theorem auditRH : _root_.RiemannHypothesis :=','  Results.riemann_hypothesis_standard_and_pairs.2.2.2.2','','#print axioms auditRH']
rows=[];guards=[]
for full in names:
 n=full.split('.')[-1];pat=r'(?m)^theorem '+re.escape(n)+r'(?=\s|:)'
 m,=[x for x in re.finditer(pat,C) if C.count('\n',0,x.start())>=37618]
 end=C.index(':= sorry',m.start());typ=norm(C[m.start():end+2])
 (f,x),=[(p,x) for p,T in sol.items() for x in re.finditer(pat,T)]
 same=norm(sol[f][x.start():]).startswith(typ)
 if not same:print('DIFF',n,typ[:95],norm(sol[f][x.start():])[:95])
 guards.append(typ.count('LocalCorrespondence.IsLocalLanglandsData'))
 rows.append([full,C.count('\n',0,m.start())+1,'Results/'+f,sol[f].count('\n',0,x.start())+1,same,guards[-1],typ])
 out.append('#print axioms '+full)
print('Results targets',len(names),'whitespace-normalized header matches',sum(r[4] for r in rows),'local-data references',sum(guards),'in',sum(bool(x) for x in guards))
with open(L/'headlines.csv','w') as f:csv.writer(f).writerows([['target','challenge line','solution file','solution line','same text modulo spaces','direct local guards','challenge header']]+rows)
Path('AuditTargets.lean').write_text('\n'.join(out)+'\n')
g={};mods=0
for line in open(L/'headers.tsv'):
 p,kind,raw=line.rstrip('\n').split('\t');m=p[:-5].replace('/','.')
 g[m]=set(x for x in raw.replace('«','').replace('»','').split() if x!='Init');mods+=kind=='true'
old={r['module']:int(r['direct local']) for r in csv.DictReader(open(L/'modules.csv'))}
assert old.keys()==g.keys()
print('Lean parser modules',len(g),'module mode',mods,'disagreements in local edge counts',sum(len([i for i in g[m] if i in g])!=old[m] for m in g))
def walk(k):
 todo=[k];seen=set();ext=set()
 while todo:
  x=todo.pop()
  if x in seen:continue
  if x not in g:ext.add(x);continue
  seen.add(x);todo.extend(g[x])
 print(k,len(seen),'local modules',len(ext),'external','Mathlib umbrella directly imported by',sum('Mathlib' in g[x] for x in seen),'Challenge' in seen)
 return seen
s=walk('Results.All')
assert s==g.keys()-{'Challenge'}
for k in ['GaussianModel.Foundations.RiemannHypothesisAndCodes','GaussianModel.Foundations.Hecke.Zeta','Results.Beyond']:walk(k)
print('Abc and ZilberPink transitive',*[sum(m.startswith(x+'.') for m in s) for x in ['AbcConjecture','ZilberPink']])
# Exclude the compatibility import shim unless the extra module exists
g['ForMathlib.CircleGroupPreliminaries'].add('Mathlib.MeasureTheory.Group.Circle')
built={str(x.relative_to(B))[:-6].replace('/','.') for x in B.rglob('*.olean')}|{'Lean','Lean.Elab.Command'}
ready=set()
while True:
 prev=len(ready);a=built|ready;ready.update(m for m in s if g[m]<=a)
 if len(ready)==prev:break
print('available for targeted replay',len(ready),'sample',sorted(ready)[:4])
(L/'available.txt').write_text(''.join(m+'\n' for m in sorted(ready)))
