"""Cross-check module reachability; these are import dependencies, not term certificates."""
from pathlib import Path
from hashlib import sha256
import csv,re
from collections import Counter
root=Path('../gln')
p=Path('logs/ninth')
deps={}
for row in open('logs/headers.tsv'):
    name,ok,imports=row.rstrip('\n').split('\t')
    deps[name[:-5].replace('/','.')]=imports.replace('«','').replace('»','').split()
def closure(m):
    seen=set()
    todo=[m]
    while todo:
        x=todo.pop()
        if x in seen or x not in deps:continue
        seen.add(x)
        todo.extend(deps[x])
    return seen
R='GaussianModel.Ramanujan.'
top=R+'Averaging.Main'
S=closure(top)
assert top in S
assert not any(x.startswith((R+'HodgeSign.',R+'GramIntersectionMatrix.','Results.')) for x in S)
rows=[]
for m in ['HardFields.Main','Lifting.Main','Averaging.LinkedCubes.Main','Averaging.DescentVariety.Main','Descent.Main','Averaging.LiftClasses','Averaging.GenericFibre','Averaging.Main','HodgeSign.Main','GramIntersectionMatrix.Main','Main']:
    c=closure(R+m)
    rows.append((m,len(c),sum(x.startswith(R+'Averaging.') for x in c),int(top in c)))
    print(*rows[-1])
assert all(r[-1]==1 for r in rows[-4:])
with (p/'reach.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['root','closure','averaging','imports_averages']);w.writerows(rows)
# Direct text checks are screening only. Record candidate lines for review.
scan=re.compile(r'(?<![\w.])(axiom|sorry|admit|native_decide|sorryAx|unsafe|implemented_by|extern|run_tac|elab|run_cmd|set_option debug.skipKernelTC)\b')
counts=Counter()
with (p/'scope.csv').open('w',newline='') as f,(p/'markers.csv').open('w',newline='') as g:
    w=csv.writer(f);h=csv.writer(g)
    w.writerow(['module','lines','declarations','sha256'])
    h.writerow(['module','line','marker'])
    for m in sorted(S):
        src=root/(m.replace('.','/')+'.lean')
        a=src.read_bytes()
        s=a.decode().splitlines()
        decl=sum(bool(re.search(r'\b(theorem|lemma)\s+',line)) for line in s)
        w.writerow([m,len(s),decl,sha256(a).hexdigest()])
        if m.startswith(R+'Averaging.'):counts.update(averaging=1,lines=len(s),declarations=decl)
        for i,line in enumerate(s,1):
            for x in scan.finditer(line.split('--')[0]):
                h.writerow([m,i,x[1]])
                counts[x[1]]+=1
print(counts)
