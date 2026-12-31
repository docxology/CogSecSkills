from pathlib import Path
import re,hashlib,csv,subprocess
p=Path("logs/ninth")
head="9924a353b78b2920c20fdf585ae0e302d6206451"
assert subprocess.check_output(['git','-C','../gln','rev-parse','HEAD'],text=True).strip()==head
modules=list(csv.DictReader(open('logs/fourth/rh_modules.csv')))
assert len(modules)==649
for row in modules:
    file=Path('../gln')/(row['module'].replace('.','/')+'.lean')
    assert hashlib.sha256(file.read_bytes()).hexdigest()==row['sha256'],file

names={'FibreAudit':6,'Transfer':5,'Assembly':3,'Window':4,'Blocks':3,'Charts':7,'Schedule':7}
for name,count in names.items():
    f=Path(name+'.lean') if name in ('FibreAudit','Transfer','Assembly','Window') else Path('home/ninth')/(name+'.lean')
    body=re.sub(r'--[^\n]*','',f.read_text())
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b',body),name
    log=(p/(name+'.log')).read_text()
    assert 'sorryAx' not in log and 'error:' not in log and log.count('warning:')==int(name=='Blocks'),name
    assert log.count('depends on axioms:')+log.count('does not depend on any axioms')==count
    assert all(set(a.split(', '))<={'propext','Quot.sound','Classical.choice'} for a in re.findall(r'depends on axioms: \[(.*?)\]',log))
    replay=['replaying '+name,'regular exit 0']
    if name=='FibreAudit':replay+=['replaying FibreAudit with --fresh','fresh exit 0']
    assert (p/(name+'-replay.log')).read_text().splitlines()==replay
for module,log in [('Blocks','blocks'),('Charts','charts'),('Schedule','schedule')]:
    lines=(p/(log+'-source.log')).read_text().splitlines()
    for line in lines[:-1]:
        f,i,j,h=line.split()
        file='GaussianModel/Ramanujan/'+f+'.lean'
        data=subprocess.check_output(['git','-C','../gln','show',head+':'+file])
        assert hashlib.sha256(b''.join(data.splitlines(keepends=True)[int(i)-1:int(j)])).hexdigest()==h
    assert hashlib.sha256((Path('home/ninth')/(module+'.lean')).read_bytes()).hexdigest()==lines[-1].split()[1]
for f,k,tot in [
    ('charts',24,[102,84,4217,14613,13549,77,7014,14026]),('collision',20,[85,60,120,612,8]),
    ('blocks',8,[28,4822,4361,3786,461,275]),('weights',2184,[9846,396396,19692,12030,9846]),
    ('cuts',183,[5673,7625,61]),('charges',7,[28,97655,10370,94960]),('twist',9,[45,630,347])]:
    rows=list(csv.reader(open(p/(f+'.csv'))))[1:]
    assert len(rows)==k and [sum(map(int,x)) for x in zip(*rows)]==tot,f
scope=list(csv.DictReader(open(p/'scope.csv')))
assert len(scope)==len(set(r['module'] for r in scope))==1766
for r in scope:
    file=Path('../gln')/(r['module'].replace('.','/')+'.lean')
    assert hashlib.sha256(file.read_bytes()).hexdigest()==r['sha256'],file
av=[r for r in scope if r['module'].startswith('GaussianModel.Ramanujan.Averaging.')]
assert len(av)==68 and sum(int(r['lines']) for r in av)==7669
assert not list(csv.DictReader(open(p/'markers.csv')))
assert (p/'cold-deps.log').read_text().splitlines()[-1]=='exit 0'
cold=(p/'cold-olean.log').read_text()
assert 'Mathlib.MeasureTheory.Group.Circle does not exist' in cold and cold.splitlines()[-1]=='exit 1'
html=Path('GLN-ninth-review.html').read_text()
assert html.count('<details>')==29 and '{{' not in html and '§' not in html
assert all('id="'+i+'"' in html for i in re.findall('href="#([^"]+)"',html))
links=re.findall('constantterm/gln/blob/([a-f0-9]+)/([^#"]+)#L([0-9]+)(?:-L([0-9]+))?',html)
sources={}
for pin,file,start,end in links:
    assert pin==head
    if file not in sources:
        data=(Path('../gln')/file).read_bytes()
        assert data==subprocess.check_output(['git','-C','../gln','show',head+':'+file])
        sources[file]=data.splitlines()
    assert 0<int(start)<=int(end or start)<=len(sources[file]),(file,end,len(sources[file]))
print('Verified',len(scope),'module hashes,',len(links),'source links across',len(sources),'files, 7 replay records, 1 fresh replay, 7 arithmetic tables, 3 source extracts and the cold build logs.')
