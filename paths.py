"""Compute shortest source-import paths. These are not proof-term dependencies."""
from collections import deque
from pathlib import Path
import json,csv
g={}
for line in open('logs/headers.tsv'):
 p,k,imports=line.strip('\n').split('\t')
 g[p[:-5].replace('/','.')]=imports.replace('«','').replace('»','').split()
target='ForMathlib.CircleGroupPreliminaries'
assert 'Mathlib.MeasureTheory.Group.Circle' not in g[target]
print('Lean import header',target,g[target])
p=Path('logs/CircleGroupPreliminaries.setup.json')
if p.exists():print('Lake importArts',list(json.loads(p.read_text())['importArts']))
def path(root):
 q=deque([root]);parent={root:None}
 while q:
  x=q.popleft()
  if x==target:
   a=[]
   while x:a.append(x);x=parent[x]
   return a[::-1]
  for m in g[x]:
   if m in g and m not in parent:parent[m]=x;q.append(m)
 return []
for root in [r[0] for r in list(csv.reader(open('logs/closures.csv')))[1:]]:
 pp=path(root)
 print(root, len(pp)-1 if pp else 'no path')
 if root=='Results.All':print('\n'.join('  '+m for m in pp))
print('lean file count',len(g))
