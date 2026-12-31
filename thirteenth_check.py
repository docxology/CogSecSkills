from pathlib import Path as P
import hashlib, re, csv, subprocess as sp
root=P('../gln')
p=P('logs/thirteen')
head='9924a353b78b2920c20fdf585ae0e302d6206451'
def log(n):return (p/(n+'.log')).read_text()
def rows(n):return list(csv.DictReader(open(p/(n+'.csv'))))
def src(f):
    a=(root/f).read_bytes()
    assert a==sp.check_output(['git','-C',root,'show',head+':'+f])
    return a
def digest(a):return hashlib.sha256(a).hexdigest()
records=rows('hard')+rows('originals')
assert len({r['module'] for r in records})==28 and sum(int(r['lines']) for r in records)==3841
assert sum(r['original']!=r['checked'] for r in rows('hard'))==9
for r in records:
    m=r['module']
    f=m.replace('.','/')+'.lean'
    a=src(f)
    assert digest(a)==r.get('original',r.get('sha256')) and len(a.splitlines())==int(r['lines'])
    if 'checked' in r:
        b=(P('home/thirteen')/f).read_bytes()
        assert digest(b)==r['checked']
        def body(data):return [l for l in data.splitlines() if not l.startswith(b'import ')]
        assert body(a)==body(b)
        l=log(m.removeprefix('GaussianModel.'))
    else:l=log(m.removeprefix('GaussianModel.Ramanujan.'))
    assert l.splitlines()[-2:]==['replaying '+m,'verified '+m]
for path in p.glob('*-src.log'):
    for line in path.read_text().splitlines():
        m,a,b,h=line.split()
        lines=src('GaussianModel/Ramanujan/'+m+'.lean').decode().splitlines()
        assert digest(('\n'.join(lines[int(a)-1:None if b=='None' else int(b)])+'\n').encode())==h
mods={'Grid13':2,'Actions13':8,'Better13':1,'Corner13':6,'Endpoint13':1,'Hall13':1,'Linear13':6,'Ranks13':4,'Roof13':5,'Witness13':6}
for m,n in mods.items():
    assert log(m+'-replay').splitlines()==['replaying '+m,'regular exit 0']
    deps=re.findall(r'depends on axioms:\s*\[([^]]+)\]',log(m))
    assert len(deps)==n and all(set(re.split(r',\s*',d))<={'propext','Classical.choice','Quot.sound'} for d in deps)
    assert not re.search(r'\b(sorry|admit|unsafe|axiom)\b',re.sub('--.*','',P(m+'.lean').read_text()))
for f in p.glob('*.log'):
    assert not re.search(r'sorryAx|error[:(]',f.read_text(),re.I),f
    for line in f.read_text().splitlines():
        if 'warning:' in line:assert 'automatically included section variable' in line,line
assert log('stress')==sp.check_output(['python3','-BS','stress13.py']).decode()
assert '10075 sharp positive defect cases 2714' in log('stress')
assert 'exact recursion comparisons 1008' in log('stress')
s=P('GLN-thirteenth-review.html').read_text()
assert all('id="'+i+'"' in s for i in re.findall('href="#([^"]+)"',s))
assert s.count('<details>')==29 and '§' not in s and '{{' not in s
links=re.findall('constantterm/gln/blob/'+head+r'/([^#"]+)#L([0-9]+)(?:-L([0-9]+))?',s)
for f,a,b in links:assert 0<int(a)<=int(b or a)<=len((root/f).read_bytes().splitlines()),(f,a,b)
assert len(links)>=77
print('Verified',len(links),'source links, 28 source modules, 10 audit modules,',sum(mods.values()),'axiom reports and exact experiments.')
