"""Observed local storage and sampling, not a project-wide size lower bound."""
from pathlib import Path
import shutil
D=Path("deps");B=D/'.lake/build'
print("Processor quota and memory limit",*[Path('/sys/fs/cgroup/'+p).read_text().strip() for p in ('cpu.max','memory.max')])
print("Disk",shutil.disk_usage(D))
files=list(B.rglob('*'));total=source=0; n=0
for m in Path("logs/available.txt").read_text().splitlines():
 path=m.replace('.','/')
 size=sum(x.stat().st_size for x in files if '/'+path+'.' in str(x) and x.is_file())
 slen=(D/(path+'.lean')).stat().st_size
 print(m,slen,size)
 total+=size;source+=slen;n+=1
print("sample source bytes",source,"build bytes",total,"mean per sampled module",total//n)
print("remaining bytes per unsampled module before Mathlib finishes",shutil.disk_usage(D).free//(129496-n))
print("compiled Mathlib objects",sum(1 for _ in (D/'.lake/packages/mathlib/.lake/build/lib/lean/Mathlib').rglob('*.olean')))
print('default log built lines',sum(" Built " in x for x in open("logs/build.log")))
print('default log last line',Path("logs/build.log").read_text().splitlines()[-1])
