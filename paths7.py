"""Inventory of project-local import paths. The recorded imports were parsed by Headers.lean."""
from pathlib import Path
import csv
deps={}
for row in open('logs/headers.tsv'):
    name,success,imports=row.rstrip('\n').split('\t')
    deps[name[:-5].replace('/','.')]=imports.replace('«','').replace('»','').split()
def closure(name):
    assert name in deps
    seen=set()
    todo=[name]
    while todo:
        m=todo.pop()
        if m in seen or m not in deps:continue
        seen.add(m)
        todo.extend(deps[m])
    return seen
R='GaussianModel.Ramanujan.'
A='AutomorphicForms.GeneralLinear.EveryPlace.'
targets=[R+x for x in ['Main','Automorphic.EveryRank','Automorphic.Tempered','GramIntersectionMatrix.Main','HodgeSign.Main','BaseChange.Main','BaseChange.KuznetsovComparison.Main','BaseChange.SpectralTheory.Main','BaseChange.FundamentalLemma.Main','BaseChange.ConstantTerm.Main']]+['GaussianModel.RankTwo.Main',A+'UnramifiedToEveryPlaceProof',A+'Theorem','Results.Main']
records=[]
for m in targets:
    s=closure(m)
    row=[m,len(s),sum(x.startswith(R) for x in s),sum(x.startswith('AutomorphicForms.') for x in s),sum(x.startswith('Results.') for x in s),int(R+'Main' in s),int(A+'Theorem' in s)]
    print(*row)
    records.append(row)
    if m.startswith(R) or m=='GaussianModel.RankTwo.Main':assert A+'Theorem' not in s
    if m in [A+'Theorem','Results.Main']:assert R+'Main' in s
with open('logs/seventh/closures.csv','w') as f:
    w=csv.writer(f);w.writerow('module closure ramanujan automorphic results has_ramanujan_main has_everyplace_theorem'.split());w.writerows(records)

