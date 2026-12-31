from pathlib import Path as P
from fractions import Fraction as Q
import re,csv,subprocess as sp,hashlib
p=P('logs/twelve')
r=P('../gln')
head='9924a353b78b2920c20fdf585ae0e302d6206451'
def rows(n):return list(csv.DictReader(open(p/(n+'.csv'))))
def log(n):return (p/(n+'.log')).read_text()
src=rows('originals')+rows('cuts')
assert len({x['module'] for x in src})==34 and sum(int(x['lines']) for x in src)==4689
for x in src:
    m=x['module']
    f=m.replace('.','/')+'.lean'
    a=(r/f).read_bytes()
    assert a==sp.check_output(['git','-C',r,'show',head+':'+f])
    assert hashlib.sha256(a).hexdigest()==x['sha256'] and len(a.splitlines())==int(x['lines'])
    assert log(m.removeprefix('GaussianModel.Ramanujan.')).splitlines()[-2:]==['replaying '+m,'verified '+m]
mods={'ContinuousCut':9,'Refined':9,'Tower12':5,'Matching12':6,'Package12':4,'Curve12':2}
for m,n in mods.items():
    assert log(m+'-replay').splitlines()==['replaying '+m,'regular exit 0']
    deps=re.findall(r'depends on axioms:\s*\[([^]]+)\]',log(m))
    assert len(deps)==n and all(set(re.split(r',\s*',d))<={'propext','Classical.choice','Quot.sound'} for d in deps)
    assert not re.search(r'\b(sorry|admit|unsafe|axiom)\b',re.sub('--.*','',P(m+'.lean').read_text()))
for f in p.glob('*.log'):
    assert not re.search(r'sorryAx|error[:(]',f.read_text(),re.I),f
    if 'warning:' in f.read_text():assert f.name=='Matching12.log'
assert '\n'.join((r/'GaussianModel/Ramanujan/HardFields/FarMatrices/Defs.lean').read_text().splitlines()[2:17]) in P('Curve12.lean').read_text()
c=rows('certificates')
assert len(c)==362 and sum(int(x['orbit']) for x in c)==66066
assert sum(int(x['orbit']) for x in c if Q(x['threshold']).denominator>1)==1032
assert sum(int(x['orbit']) for x in c if Q(x['threshold'])>int(x['rectangle']))==1710
assert len(rows('covers'))==7 and len(rows('patterns'))==362
assert [sum(int(x[k]) for x in rows('jets')) for k in ('matrices','tests','constant_wrong')]==[10657,85256,29618]
s=P("GLN-twelfth-review.html").read_text()
assert all('id="'+i+'"' in s for i in re.findall('href="#([^"]+)"',s))
assert s.count('<details>')==29 and '§' not in s and 'RECORDS12' not in s
links=re.findall('constantterm/gln/blob/'+head+r'/([^#"]+)#L([0-9]+)(?:-L([0-9]+))?',s)
for f,a,b in links:assert 0<int(a)<=int(b or a)<=len((r/f).read_bytes().splitlines()),(f,a,b)
assert len(links)>=75
js=s.split('<script>')[1].split('</script>')[0]
sp.run(['node','-'],check=True,input=(js+"""
let count=0,frac=0;
for(let n=1;n<=4;n++){
 const a=build(n);
 for(let i=0;i<2**(n*n);i++){
  let r=a[i];if(!r||r[0]!==n||r[3]*r[4]!==r[5]*r[2]||!label(r).includes('ε <'))throw Error(i);
  if(r[3]%r[2])frac++;
  count++;
 }
}
if(count!==66066||frac!==1032||!label(build(4)[13740]).includes('ε < 1/6'))throw Error('lookup');
console.log('Explorer verified for',count,'masks including',frac,'fractional thresholds')
""").encode())
print('Verified',len(links),'source ranges, 34 original modules, six targeted modules, 35 axiom reports and all table totals.')
