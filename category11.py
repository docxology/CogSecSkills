"""Compile and replay the complete original GLN dependencies for Ultra."""
from pathlib import Path
import hashlib,csv,subprocess
root=Path('../gln')
head='9924a353b78b2920c20fdf585ae0e302d6206451'
out=Path('home/eleven')
p=Path('logs/eleven')
pkg='GaussianModel.Ramanujan.LengthCategory.'
seq=[pkg+n for n in ('Defs','Basic','NullQuotient','Product','Homology','Ultraproduct')]
done=set()
with open(p/'category.csv','w',newline='') as cat, open(p/'category.log','w') as log:
    w=csv.writer(cat)
    w.writerow(['module','lines','sha256'])
    for m in seq:
        file=m.replace('.','/')+'.lean'
        a=(root/file).read_bytes()
        assert a==subprocess.check_output(['git','-C',str(root),'show',head+':'+file])
        for line in a.decode().splitlines():
            if line.startswith('import '):
                dependency=line.split()[1]
                assert dependency.startswith('Mathlib.') or dependency in done
        obj=(out/file).with_suffix('.olean').resolve()
        obj.parent.mkdir(exist_ok=True,parents=True)
        print('compiling',m,file=log,flush=True)
        subprocess.run(['lean','-j4','-DautoImplicit=false','-Dlinter.all=false','-o',str(obj),file],cwd=root,stdout=log,stderr=subprocess.STDOUT,check=True)
        subprocess.run(['leanchecker','--verbose',m],stdout=log,stderr=subprocess.STDOUT,check=True)
        print('verified',m,file=log,flush=True)
        done.add(m)
        w.writerow([m,len(a.splitlines()),hashlib.sha256(a).hexdigest()])
        cat.flush()
        print('verified',m,flush=True)
