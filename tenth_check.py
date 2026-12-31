from pathlib import Path
import re,hashlib,csv,subprocess
p=Path('logs/tenth')
head='9924a353b78b2920c20fdf585ae0e302d6206451'
assert subprocess.check_output(['git','-C','../gln','rev-parse','HEAD'],text=True).strip()==head
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def csvrows(f):return list(csv.DictReader(open(p/(f+'.csv'))))
names={'Joint':5,'Hard':5,'Cuts':6,'Border':4,'Shift':3,'Moments':14,'Closure':6,'Arcs':2,'Degree':3,'Sharp':3,'Angle':15,'Actual':15}
for name,n in names.items():
    src=(Path('.') if name in ('Joint','Hard','Cuts','Border','Degree','Sharp') else Path('home/tenth'))/(name+'.lean')
    body=re.sub(r'--[^\n]*','',src.read_text())
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b',body),name
    log=(p/(name+'.log')).read_text()
    assert 'error:' not in log and 'sorryAx' not in log,name
    found=re.findall(r'depends on axioms:\s*\[([^]]+)\]',log)
    assert n==len(found)+log.count('does not depend on any axioms'),(name,n,len(found))
    assert all(set(re.split(r',\s*',s))<={'propext','Quot.sound','Classical.choice'} for s in found),name
    assert (p/(name+'-replay.log')).read_text().splitlines()==['replaying '+name,'regular exit 0'],name
    if src.parent!=Path('.'):
        data=(p/(name+'-source.log')).read_text().splitlines()
        for row in data[:-1]:
            f,i,j,h=row.split()
            file='GaussianModel/Ramanujan/'+f+'.lean'
            a=subprocess.check_output(['git','-C','../gln','show',head+':'+file])
            assert hashlib.sha256(b''.join(a.splitlines(keepends=True)[int(i)-1:int(j)])).hexdigest()==h
        assert data[-1]=='generated '+digest(src)
assert (p/'Border-fresh.log').read_text().splitlines()==['replaying Border with --fresh','fresh exit 0']
tables=[
    ('witness',67,[2211,134,136177,93,76,7,17,99,168,8,9]),
    ('rectangles',15,[45,30,3735,45510]),('strip',7,[2145,42,2159]),
    ('border',9,[60,60,66,66,60,45,9360,27,18]),
    ('entropy',6,[21,657150,57048,18047,66300]),
    ('glue',6,[21,1080,725,223,22680,4414,5238]),('slots',5,[15,290,44776,30,130]),
    ('correction',4,[10,35032,32159,0,13747,1900]),('shifts',10,[55,2500,1486,0,1342]),
    ('boundary',14,[161,524256,147]),('stability',106,[5312,2709,2603,443819,914960,664,42792,1378,12256]),
    ('arcs',15,[30,50,873,27867,79923,873,846]),('jets',4,[10,6240,6208,494,18752])]
for f,k,tot in tables:
    rows=list(csv.reader(open(p/(f+'.csv'))))[1:]
    assert len(rows)==k and [sum(map(int,x)) for x in zip(*rows)]==tot,f
assert {r['space'] for r in csvrows('border')}=={r['id'] for r in csvrows('witness') if r['remaining_gap']=='1'}
cert=csvrows('certificates')
assert len(cert)==67 and sum(int(r['checked_terms']) for r in cert)==520
for r,c in zip(csvrows('witness'),cert,strict=True):
    assert r['id']==c['id'] and r['rank_distance']==c['exact']
    assert len(c['letters'].split())==len(c['exact_coefficients'].split())==int(r['dim'])
    assert int(r['twice_best_vector'])==len(c['minor_rows'].split())==len(c['minor_cols'].split())==2*int(c['closure'])
    assert int(c['exact'])-int(c['closure'])==int(r['remaining_gap'])
areas=csvrows('areas')
assert sum(int(x['modules']) for x in areas)==204 and sum(int(x['lines']) for x in areas)==23801
assert len(csvrows('paths'))==20
scope=list(csv.DictReader(open('logs/ninth/scope.csv')))
assert len(scope)==1766
for r in scope:
    f=Path('../gln')/(r['module'].replace('.','/')+'.lean')
    assert digest(f)==r['sha256']
orig=csvrows('originals')
assert len(orig)==15 and sum(int(r['lines']) for r in orig)==2176
olog=(p/'originals.log').read_text()
assert not any(x in olog for x in ['error:', 'sorryAx','uses ' + chr(39)+'sorry'])
for r in orig:
    m=r['module']
    assert 'verified '+m+'\n' in olog and 'replaying '+m+'\n' in olog
    assert digest(Path('../gln')/(m.replace('.','/')+'.lean'))==r['sha256']
html=Path('GLN-tenth-review.html').read_text()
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
print('Verified',len(scope),'source hashes,',len(links),'links across',len(sources),'files,',len(orig),'original modules,',len(names),'test modules,',sum(names.values()),'axiom reports and',len(tables),'numeric tables and',len(cert),'rank certificates.')
