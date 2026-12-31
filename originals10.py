"""Compile the full local dependency closure in topological order, using unmodified sources."""
from pathlib import Path
import csv,subprocess,re,hashlib,os,sys
p=Path('logs/tenth')
root=Path('../gln')
R='GaussianModel.Ramanujan.'
out=Path('home/tenth')
old={r['module']:r['sha256'] for r in csv.DictReader(open('logs/ninth/scope.csv'))}
deps={}
for line in open('logs/headers.tsv'):
    name,ok,ds=line.rstrip('\n').split('\t')
    name=name[:-5].replace('/','.')
    deps[name]=ds.replace('«','').replace('»','').split()
order=[]
def visit(x):
    if x in order or x not in deps:return
    for y in deps[x]:visit(y)
    order.append(x)
visit(R+'Descent.DiagramMassCost')
assert len(order)==15
names=['Stability.rk_le₁','Stability.integral_rk','Stability.mass_lo_ext','Stability.proj_eq_integral',
       'Descent.ext_defect','Descent.defect_le','Descent.integral_defect','Descent.exists_grid','Descent.exists_slices',
       'Descent.exists_cut','Descent.IsWeightedConeMassSumCost.of_narrow']
src='import '+R+'Descent.DiagramMassCost\n-- GLN 9924a353b78b Apache-2.0. Only the first cut lemmas need this smaller import.\n'
body=(root/'GaussianModel/Ramanujan/Descent/CutContinuity.lean').read_text().splitlines(True)
t=''.join(body[3:45])
src+=t.replace(' Slicing Axes',' Slicing')+'\nend\nend RamanujanBound.Descent\nend\n'
for n in names+['Descent.exists_low','Descent.exists_low_cut','Descent.mass_lo_third','Descent.mass_lo_square']:
    src+='#print axioms RamanujanBound.'+n+'\n'
(out/'Actual.lean').write_text(src)
(p/'Actual-source.log').write_text('Descent/CutContinuity 4 45 '+hashlib.sha256(t.encode()).hexdigest()+'\ngenerated '+hashlib.sha256(src.encode()).hexdigest()+'\n')
with (p/'originals.csv').open('w',newline='') as file:
    w=csv.writer(file);w.writerow(['module','lines','sha256'])
    for m in order:
        f=Path(m.replace('.','/')+'.lean')
        data=(root/f).read_bytes()
        assert hashlib.sha256(data).hexdigest()==old[m]
        w.writerow([m,len(data.splitlines()),old[m]])
        print(m,flush=True)
        if '--list' in sys.argv:continue
        obj=(out/f).with_suffix('.olean').resolve()
        obj.parent.mkdir(exist_ok=True,parents=True)
        with (p/'originals.log').open('a') as log:
            print('compiling',m,file=log,flush=True)
            subprocess.run(['lean','-j4','-DautoImplicit=false','-Dlinter.all=false','-o',str(obj),str(f)],cwd=root,stdout=log,stderr=subprocess.STDOUT,check=True)
            subprocess.run(['leanchecker','--verbose',m],stdout=log,stderr=subprocess.STDOUT,check=True)
            print('verified',m,file=log,flush=True)
