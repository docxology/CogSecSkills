"""Check the pinned sources, proof transcripts, finite controls and report links."""
from pathlib import Path as P
import csv, hashlib, re, subprocess
root=P('../gln')
head='9924a353b78b2920c20fdf585ae0e302d6206451'
assert subprocess.check_output(['git','-C',root,'rev-parse','HEAD']).decode().strip()==head
p=P('logs/eleven')
def log(name):
    return (p/(name+'.log')).read_text()
def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
mods=dict(OriginalSelberg=0,Padding=7,Normalization=5,Member=4,EulerCheck=24,GammaCheck=36,Parity=3,Guards=7,GLN06=14,Batch=13)
for m,n in mods.items():
    assert log(m+'-replay').splitlines()==['replaying '+m,'regular exit 0']
    deps=re.findall(r'depends on axioms:\s*\[([^]]+)\]',log(m))
    assert len(deps)==n,(m,len(deps))
    assert all(set(re.split(r',\s*',v))<={'propext','Classical.choice','Quot.sound'} for v in deps)
    f=P(m+'.lean')
    if m in ('OriginalSelberg','EulerCheck','GammaCheck','Member'):
        f=P('home/eleven')/f
        assert m+' '+digest(f) in log('extract')
    assert not re.search(r'\b(sorry|admit|unsafe|axiom)\b', re.sub(r'--.*','',f.read_text())),m
assert log('Padding-fresh').splitlines()==['replaying Padding with --fresh','fresh exit 0']
for f in p.glob('*.log'):
    assert not re.search('sorryAx|warning:|error:|error\\(',f.read_text(),re.I),f
cat=list(csv.DictReader(open(p/'category.csv')))
assert len(cat)==6 and sum(int(r['lines']) for r in cat)==1110
for r in cat:
    m=r['module']
    f=root/(m.replace('.','/')+'.lean')
    assert digest(f)==r['sha256'] and len(f.read_bytes().splitlines())==int(r['lines'])
    for action in ['verified','replaying','compiling']:
        assert log('category').splitlines().count(action+' '+m)==1
checks={'shifts':(21,[210,74140,45110,15642,15642]),'weights':(33,[528,1717,64,132,64,960,64]),'padding':(21,[210,336,147,21,20])}
for k,(n,v) in checks.items():
    a=list(csv.reader(open(p/(k+'.csv'))))[1:]
    assert len(a)==n and [sum(map(int,c)) for c in zip(*a)]==v
    assert f'{k} {n} {v}' in log('controls')
body=P("GLN-eleventh-review.html").read_text()
assert all('id="'+i+'"' in body for i in re.findall('href="#([^"]+)"',body))
assert body.count('<details>')==29 and '{{' not in body and '§' not in body and '_SUMMARY' not in body
links=re.findall('constantterm/gln/blob/'+head+r'/([^#"]+)#L([0-9]+)(?:-L([0-9]+))?',body)
assert len(links)>80
for f,a,b in links:
    assert 0<int(a)<=int(b or a)<=len((root/f).read_bytes().splitlines()),(f,a,b)
print('Verified',len(links),'source links,',len(cat),'original category modules,',len(mods),'targeted modules,',sum(mods.values()),'axiom reports, fresh Padding and all three tables.')
