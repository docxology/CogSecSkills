from originals12 import add,todo,pre,r,src
from pathlib import Path as P
import subprocess as sp, hashlib,csv
head='9924a353b78b2920c20fdf585ae0e302d6206451'
out=P('home/thirteen')
p=P('logs/thirteen')
def run(m):
    f=src(m)
    a=(r/f).read_bytes()
    assert a==sp.check_output(['git','-C',r,'show',head+':'+f])
    obj=(out/f).with_suffix('.olean').resolve()
    obj.parent.mkdir(exist_ok=True,parents=True)
    with (p/(m[len(pre):]+'.log')).open('w') as log:
        sp.run(['lean','-j2','-DautoImplicit=false','-Dlinter.all=false','-o',obj,f],cwd=r,stdout=log,stderr=sp.STDOUT,check=True)
        sp.run(['leanchecker','--verbose',m],stdout=log,stderr=sp.STDOUT,check=True)
        print('verified',m,file=log)
    print('verified',m,flush=True)
    return [m,len(a.splitlines()),hashlib.sha256(a).hexdigest()]

add(pre+'Descent.GenericCuts')
prev=len(todo)
for t in ['Field.Brackets.Cokernels','Descent.RoofCube','LengthCategory.CauchyUltraproductComplete']:
    add(pre+t)
with open(p/'originals.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['module','lines','sha256'])
    for m in todo[prev:]:
        w.writerow(run(m));f.flush()

