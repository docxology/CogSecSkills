"""Local header reachability and verification against the ninth audit."""
from pathlib import Path
import csv,hashlib
from collections import deque
p=Path('logs/tenth')
root=Path('../gln')
R='GaussianModel.Ramanujan.'
deps={}
for line in open('logs/headers.tsv'):
    name,ok,ds=line.rstrip('\n').split('\t')
    name=name[:-5].replace('/','.')
    deps[name]=ds.replace('«','').replace('»','').split()
def closure(a):
    seen=set()
    todo=[a]
    while todo:
        m=todo.pop()
        if m not in deps or m in seen:continue
        seen.add(m)
        todo.extend(deps[m])
    return seen
S=closure(R+'Averaging.Main')
old={r['module']:r['sha256'] for r in csv.DictReader(open('logs/ninth/scope.csv'))}
assert set(old)==S and len(S)==1766
sources={}
for m in S:
    a=(root/(m.replace('.','/')+'.lean')).read_bytes()
    assert hashlib.sha256(a).hexdigest()==old[m]
    sources[m]=a.decode().splitlines()
def paths(a,b):
    q=deque([(a,[a])]);seen={a}
    while q:
        x,w=q.popleft()
        if x==b:return w
        for y in deps[x]:
            if y in S and y not in seen:
                q.append((y,w+[y]));seen.add(y)
targets=['Averaging.GridLifts','Averaging.GenericFibre.Main','Lifting.Main','Lifting.DeFinetti','Lifting.GenericFibre','Lifting.FlatLimitIntersection','Averaging.LinkedCubes.LocalDiagrams','Pigeonhole.Main','Pigeonhole.GeneralRanks','Pigeonhole.RandomBijectionVariance','Pigeonhole.BlockWidth','HardFields.Main','HardFields.WireCrossingDiagonalArgument.Main','HardFields.FarMatrices.Main','HardFields.Witness.Main','HardFields.Witness.ZariskiClosure','HardFields.Flags','Descent.CutContinuity','Descent.GenericCuts','Stability.Rank']
with open(p/'paths.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['module','local_closure','distance','shortest_header_path'])
    for t in targets:
        a=paths(R+'Averaging.Main',R+t)
        assert a,t
        w.writerow([t,len(closure(R+t)),len(a)-1,' > '.join(x.removeprefix(R) for x in a)])
with open(p/'areas.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['area','modules','lines'])
    for prefix in ['Averaging','Lifting','Pigeonhole','HardFields','Stability','Descent']:
        xs=[m for m in S if m.startswith(R+prefix+'.')]
        lines=sum(len(sources[m]) for m in xs)
        w.writerow([prefix,len(xs),lines]);print(prefix,len(xs),lines)
print('Paths',len(targets))
print('All source digests validated',len(S))
