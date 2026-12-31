from pathlib import Path
import csv,re,hashlib,sys,zipfile
def rows(name):
    return list(csv.DictReader(open("logs/"+name+".csv")))
a=rows("alignment-final")
assert len(a)==5230 and all(int(x['sites'])>0 for x in a)
for typ,n,m in [('hole',516,23),('other',4714,220)]:
    z=[r for r in a if r['type']==typ]
    assert len(z)==n and sum(int(r['sites'])>1 for r in z)==m
assert all((Path('../gln')/r['first_candidate']).exists() for r in a)
c=rows("curvature")
d=rows("nonlinear")
assert sum(int(x['systems']) for x in c)+len(d)==35044
assert sum(int(x['vanishing']) for x in c+d)==949
assert sum(int(x['p'])<=int(x['rank']) for x in d)==108
assert len(set(Path("logs/ready2.txt").read_text().splitlines()))==16
s=Path("logs/recheck.log").read_text()
checks=re.findall('expected (.) actual (.)',s)
assert len(checks)==11 and all(x==y for x,y in checks)
assert 'kernel' in s and 'regression checks completed' in s
for suffix,count in [('CheckLate.olean',1),('ExampleDependency.olean',1),('ExampleDependency.olean.private',2)]:
    values=[x.split()[0] for x in s.splitlines() if x.endswith('/'+suffix)]
    assert len(values)==2 and len(set(values))==count
body=Path("GLN-deep-review.html").read_text()
assert all('id="'+i+'"' in body for i in re.findall('href="#([^"]+)"',body))
assert body.count('<details>')==29 and '{{' not in body
for file,start,end in re.findall('constantterm/gln/blob/[a-f0-9]+/([^#"]+)#L([0-9]+)(?:-L([0-9]+))?',body):
    assert 0<int(start)<=int(end or start)<=len((Path('../gln')/file).read_bytes().splitlines())
print("Source links, tables, checksums for dependency test and report counts verified.")
if len(sys.argv)>1:
    with zipfile.ZipFile(sys.argv[1]) as z:
        assert z.testzip() is None
        sums=dict(line.split('  ',1)[::-1] for line in z.read("SHA256SUMS").decode().splitlines())
        assert set(sums)=={n for n in z.namelist() if n!='SHA256SUMS' and not n.endswith('/')}
        assert all(hashlib.sha256(z.read(n)).hexdigest()==v for n,v in sums.items())
        print(len(sums),"file digests verified.")
