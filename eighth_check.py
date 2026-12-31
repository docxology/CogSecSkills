from pathlib import Path
import re,hashlib,csv,subprocess
p=Path("logs/eighth")
head="9924a353b78b2920c20fdf585ae0e302d6206451"
assert subprocess.check_output(['git','-C','../gln','rev-parse','HEAD'],text=True).strip()==head
modules=list(csv.DictReader(open('logs/fourth/rh_modules.csv')))
assert len(modules)==649
for row in modules:
    file=Path('../gln')/(row['module'].replace('.','/')+'.lean')
    assert hashlib.sha256(file.read_bytes()).hexdigest()==row['sha256'],file

names={'TraceZero':1,'LoopCheck':21,'TraceBand':2,'SignBridge':6,'OperatorCheck':8}
for name,count in names.items():
    f=Path(name+'.lean') if name in ('TraceZero','SignBridge') else Path('home/eighth')/(name+'.lean')
    body=re.sub(r'--[^\n]*','',f.read_text())
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b',body),name
    log=(p/(name+'.log')).read_text()
    assert 'sorryAx' not in log and 'error:' not in log and 'warning:' not in log
    assert log.count('depends on axioms:')+log.count('does not depend on any axioms')==count
    assert all(set(a.split(', '))<={'propext','Quot.sound','Classical.choice'} for a in re.findall(r'depends on axioms: \[(.*?)\]',log))
    replay=['replaying '+name,'regular exit 0']
    if name=='SignBridge':replay+=['replaying SignBridge with --fresh','fresh exit 0']
    assert (p/(name+'-replay.log')).read_text().splitlines()==replay
assert (p/'TraceBand-fresh.log').read_text().splitlines()==['replaying TraceBand with --fresh','fresh exit 0']
assert 'FiniteInput' in (p/'LoopCheck.log').read_text() and 'FiniteInput' not in (p/'TraceBand.log').read_text()
def signature(name,marker):
    s=(p/(name+'.log')).read_text().split('RamanujanBound.Sign.Loop.'+marker+' {Γ')[1]
    return ''.join(s.replace(' (aux : FiniteInput)','').split())
assert signature('LoopCheck','exists_eigenvector_of_mem_interval')==signature('TraceBand','direct_interval')
for module,log in [('LoopCheck','loop'),('TraceBand','band'),('OperatorCheck','ops')]:
    lines=(p/(log+'-source.log')).read_text().splitlines()
    for line in lines[:-1]:
        f,i,j,h=line.split()
        file='GaussianModel/Ramanujan/HodgeSign/'+f+'.lean'
        data=subprocess.check_output(['git','-C','../gln','show',head+':'+file])
        assert hashlib.sha256(b''.join(data.splitlines(keepends=True)[int(i)-1:int(j)])).hexdigest()==h
    assert hashlib.sha256((Path('home/eighth')/(module+'.lean')).read_bytes()).hexdigest()==lines[-1].split()[1]
for f,k,tot in [
    ('bands',12,[78,5435,5027,5249,5435,5435]),
    ('phases',864,[4176,3228,89856,43588,39456]),
    ('moving',15,[120,65534,65519,15,15]),
    ('string',1024,[15872,16896,32,1024,1024]),
    ('normal',756,[3780,2268,2016,1890,3773,3017,1677]),
    ('operator',36,[975,1011,17,975])]:
    rows=list(csv.reader(open(p/(f+'.csv'))))[1:]
    assert len(rows)==k and [sum(map(int,x)) for x in zip(*rows)]==tot,f
html=Path('GLN-eighth-review.html').read_text()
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
print('Verified',len(modules),'historical hashes,',len(links),'source links across',len(sources),'files, 5 replay records, 2 fresh replays, matching loop conclusion, 6 arithmetic tables and 3 source extracts.')
