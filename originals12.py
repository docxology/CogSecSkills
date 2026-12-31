from pathlib import Path as P
r=P('../gln')
pre='GaussianModel.Ramanujan.'

todo=[];mat=set()
def add(m):
    if m in todo:return
    if m.startswith('Mathlib.'):mat.add(m);return
    assert m!='Mathlib'
    f=r/(m.replace('.','/')+'.lean')
    for l in f.open():
        if l.startswith('import '):add(l.split()[1])
    todo.append(m)
for m in 'Pigeonhole.EntropyOfProducts Pigeonhole.MatchingError LengthCategory.Ultraproduct Lifting.DepthLimit Lifting.NineLemma Lifting.KanExtension Lifting.TorsionSpaces LengthCategory.RankFunction LengthCategory.ColouredSpaces Stability.Rigidity Stability.Variation Stability.Mass'.split():add(pre+m)

import csv, subprocess as sp, hashlib, sys, concurrent.futures as cf
p=P('logs/twelve')
out=P('home/twelve')
head='9924a353b78b2920c20fdf585ae0e302d6206451'
def src(m):return m.replace('.','/')+'.lean'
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
if __name__=='__main__':
    if '--imports' in sys.argv:print(*sorted(mat));sys.exit()
    with cf.ThreadPoolExecutor(2) as ex:
        fut={};left=todo.copy();done={}
        while left or fut:
            for m in left.copy():
                if len(fut)>=2:break
                if all(l.split()[1] in done or l.split()[1] in mat for l in (r/src(m)).open() if l.startswith('import ')):
                    left.remove(m);fut[ex.submit(run,m)]=m
            assert fut
            for x in cf.wait(fut,return_when=cf.FIRST_COMPLETED)[0]:done[fut.pop(x)]=x.result()
    with (p/'originals.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['module','lines','sha256'])
        w.writerows(done[m] for m in todo)
