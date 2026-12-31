"""GLN inventory. Run with Python 3.12 in review folder next to gln and deps."""
from pathlib import Path
import json,tomllib,csv,subprocess,graphlib,collections,re,sys,hashlib
R=Path('../gln'); D=Path('deps');B=Path('logs'); B.mkdir(exist_ok=True)
def git(*a,cwd=R):return subprocess.check_output(['git','-C',cwd,*a]).decode().strip()
def write(name,rows):
 with open(B/name,'w') as f:csv.writer(f,lineterminator='\n').writerows(rows)
def mod(p):return str(p)[:-5].replace('/','.')
files=[p for p in git('ls-files').splitlines() if p.endswith('.lean')]
by={mod(p):p for p in files}
roots={k.split('.')[0] for k in by}
manifest=json.loads((R/'lake-manifest.json').read_text())
libpaths={pkg['name']:D/'.lake/packages'/pkg['name'] for pkg in manifest['packages']}
assert all(git('rev-parse','HEAD',cwd=libpaths[p['name']])==p['rev'] for p in manifest['packages'])
print('Repository',git('rev-parse','HEAD'),'package pins match',len(libpaths))
tom=tomllib.loads((R/'lakefile.toml').read_text())
targets=[m for t in tom['lean_lib'] if t['name'] in tom['defaultTargets'] for m in t['globs']]
cfg=json.loads((R/'comparator.json').read_text())
names=cfg['theorem_names']
print('comparator',cfg['solution_module'],len(names),'distinct',len(set(names)),cfg['permitted_axioms'])
print('targets',targets)
patterns=re.compile(rb'(?m)^(?:(?:public|private|meta|all|noncomputable) +)*(?:import|newer_import) +(?:all +)?([^\n\r ]+)')
red=re.compile(rb'\b(?:sorryAx|sorry|admit|axiom|unsafe|native_decide|ofReduceBool|ofReduceNat|mkSorry|addDecl|addAndCompile|implemented_by|extern|opaque|setEnv|modifyEnv|trustCompiler|addAxiom|mkAx|run_cmd|run_meta|run_tac|initialize|builtin_initialize|evalExpr|elab|unreachable)\b')
g={}; counts={}; misses=collections.Counter(); external=collections.Counter(); unusual=[];bad=[]; rootCounts=collections.Counter()
for m,p in by.items():
 data=(R/p).read_bytes()
 if (D/p).read_bytes()!=data:bad.append(p)
 imports=[x.decode().replace('«','').replace('»','') for x in patterns.findall(data)]
 g[m]=set(x for x in imports if x in by)
 for x in imports:
  if x not in by:
   if x.split('.')[0] in roots:misses[x]+=1
   else:external[x]+=1
 for hit in red.finditer(data):
  unusual.append([p,data.count(b'\n',0,hit.start())+1,hit.group().decode()])
 counts[m]=(len(data),data.count(b'\n'),len(imports))
 rootCounts[m.split('.')[0]]+=1
print('source copy differences',len(bad),'files',len(g),'bytes, LF, import lines',list(map(sum,zip(*counts.values()))))
print('possible missing',len(misses),misses.most_common(8))
print('external',len(external),collections.Counter(x.split('.')[0] for x in external))
print('challenge tokens',collections.Counter(x[2] for x in unusual if x[0]=='Challenge.lean'))
print('other tokens',collections.Counter(x[2] for x in unusual if x[0]!='Challenge.lean'))
write('inspection.csv',[['file','line','token']]+unusual)
write('external.csv',[['module','count']]+sorted(external.items()))
order=list(graphlib.TopologicalSorter(g).static_order())
height={}
for m in order:height[m]=1+max([height[j] for j in g[m]],default=0)
def walk(ms):
 todo=list(ms);seen=set()
 while todo:
  x=todo.pop()
  if x in seen:continue
  seen.add(x);todo.extend(g[x])
 return seen
sol=walk([cfg['solution_module']]); default=walk(targets)
print('solution',len(sol),'default',len(default),'solution outside default',len(sol-default),'default outside solution',len(default-sol),'uncovered',len(by.keys()-default),'imports Challenge',('Challenge' in sol))
print('longest chain',max(height.values()),'roots without local imports',sum(not g[x] for x in sol))
critical=[];m='Results.All'
while True:
 critical.append(m)
 if not g[m]:break
 m=max(sorted(g[m]),key=height.get)
write('depth.csv',[['module','level']]+[[m,height[m]] for m in critical])
data=[['module','local closure','longest chain','LF in local closure']]
for m in targets+['GaussianModel.Foundations.RiemannHypothesisAndCodes','GaussianModel.Foundations.Hecke.Zeta','ForMathlib.Preliminaries']:
 c=walk([m])
 data.append([m,len(c),height[m],sum(counts[x][1] for x in c)])
print(data[-5:]);write('closures.csv',data)
write('modules.csv',[['module','bytes','LF','imports','direct local','level','in Results.All','in default']]+[[m,*counts[m],len(g[m]),height[m],int(m in sol),int(m in default)] for m in sorted(g)])
print('solution subtotal by source tree',collections.Counter(m.split('.')[0] for m in sol))
print('outside default',sorted(by.keys()-default)[:9])

