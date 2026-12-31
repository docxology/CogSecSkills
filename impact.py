from pathlib import Path
from collections import Counter,defaultdict,deque
import tomllib,json,csv
G=defaultdict(list); allnodes=set()
for l in open('logs/headers.tsv'):
 source,kind,names=l.rstrip('\n').split('\t')
 key=source[:-5].replace('/','.')
 allnodes.add(key)
 for name in set(names.replace('«','').replace('»','').split()):
  G[name].append(key)
def reach(start):
 seen={start:0};q=deque([start])
 while q:
  a=q.popleft()
  for b in G[a]:
   if b not in seen:seen[b]=seen[a]+1;q.append(b)
 return seen
C='ForMathlib.CircleGroupPreliminaries';e=reach(C)
A=reach('Mathlib');d=reach('Mathlib.MeasureTheory.Group.Circle')
print('total project files',len(allnodes),'reverse closure incl self',len(e))
print('static direct importers',G[C],G['ForMathlib.CircleLemmas'])
print('also reaches Mathlib umbrella by static import',len(set(A)&set(e)))
print('static Circle imports from project',len(d)-1, G['Mathlib.MeasureTheory.Group.Circle'][:5])
t=tomllib.loads(Path('../gln/lakefile.toml').read_text())
roots={p['name']:p['globs'] for p in t['lean_lib'] if p['name'] in t['defaultTargets']}
print('default target distances',[(k,e.get(v[0])) for k,v in roots.items()])
assert len(roots)==8 and all(len(v)==1 for v in roots.values())
assert [k for k,v in roots.items() if v[0] in e]==['Top5','Top6','Top8']
assert len(allnodes)==129497
assert set(json.loads(Path('logs/third/CircleGroupPreliminaries.setup.json').read_text())['importArts'])=={'ForMathlib.Preliminaries'}
with open('logs/third/impact.csv','w') as f:
 w=csv.writer(f);w.writerow(['module','distance_to_shim','also_imports_Mathlib_umbrella'])
 for m in sorted(e):w.writerow([m,e[m],m in A])
print('grouped',Counter(key.split('.')[0] for key in e))
