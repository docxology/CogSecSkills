from pathlib import Path
import re,hashlib,csv,subprocess
p=Path("logs/seventh")
head="9924a353b78b2920c20fdf585ae0e302d6206451"
assert subprocess.check_output(['git','-C','../gln','rev-parse','HEAD'],text=True).strip()==head
modules=list(csv.DictReader(open('logs/fourth/rh_modules.csv')))
assert len(modules)==649
for row in modules:
    file=Path('../gln')/(row['module'].replace('.','/')+'.lean')
    assert hashlib.sha256(file.read_bytes()).hexdigest()==row['sha256'],file
names=['GrowthAudit','OrbitalAudit','SignAudit']
n=0
for name in names:
    body=Path(name+'.lean').read_text()
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b',body)
    lemmas=re.findall(r'^theorem (\w+)',body,re.M)
    n+=len(lemmas)
    log=(p/(name+'.log')).read_text()
    assert 'sorryAx' not in log and 'error:' not in log
    for x in lemmas:
        assert re.search(re.escape("'"+name+'.'+x+"' ")+r'(does not depend on any axioms|depends on axioms: \[.*?\])',log),x
    assert all(set(a.split(', '))<={'propext','Quot.sound','Classical.choice'} for a in re.findall(r'depends on axioms: \[(.*?)\]',log))
    assert (p/(name+'-replay.log')).read_text().splitlines()==['replaying '+name,'regular exit 0','replaying '+name+' with --fresh','fresh exit 0'],name
assert n==15
for line in (p/'extract-gram.log').read_text().splitlines()[:-1]:
    f,i,j,h=line.split()
    data=(Path('../gln/GaussianModel/Ramanujan')/(f+'.lean')).read_bytes()
    assert hashlib.sha256(b''.join(data.splitlines(keepends=True)[int(i)-1:int(j)])).hexdigest()==h
for x in ['esym_zero','rest_zero','rest_of_le','esym_succ','sum_rest','form_eq']:
    assert "'GramExcerpt."+x+"' depends on axioms: [propext, Classical.choice, Quot.sound]" in (p/'GramExcerpt.log').read_text()
assert (p/'GramExcerpt-replay.log').read_text().splitlines()==['replaying GramExcerpt','regular exit 0']
for module,log in [('GramExcerpt','extract-gram.log'),('OriginalBracket','extraction.log')]:
    f=Path('home/seventh')/(module+'.lean')
    assert hashlib.sha256(f.read_bytes()).hexdigest() in (p/log).read_text()
def get(name):
    return list(csv.DictReader(open(p/(name+'.csv'))))
def sums(rows,*cols):return [sum(int(row[k]) for row in rows) for k in cols]
original=Path('../gln/GaussianModel/Ramanujan/BaseChange/SpectralTheory/Moments.lean').read_bytes().splitlines(keepends=True)
part=b''.join(original[16:29])
assert hashlib.sha256(part).hexdigest() in (p/'extraction.log').read_text()
assert (p/'OriginalBracket-replay.log').read_text().splitlines()==['replaying OriginalBracket','regular exit 0']
assert "'OriginalBracket.bracket_le' depends on axioms: [propext, Classical.choice, Quot.sound]" in (p/'OriginalBracket.log').read_text()
assert 'Build completed successfully' in (p/'expbuild.log').read_text()
ob,lat,gram,meet,paths=map(get,['orbits','lattices','gram','meet','closures'])
assert len(ob)==41 and sums(ob,'cells','unit_norms','wrong_sign_fails','reduced_tests','reduced_fails')==[942525,3301,1659,3166,2475]
assert len(lat)==6 and sums(lat,'groups','steps','chains','comparisons','fibers','missing_power_fails')==[2640,25798,226150,165192,630,565]
assert len(gram)==377 and sums(gram,'negative','collision')==[320,198]
assert sum(t['residue']=='0' for t in gram)==366 and sum(t['period']!='1' for t in gram)==18
assert sum(t['negative']==t['trace_pass']=='1' for t in gram)==210
assert all(int(t['value'])<0 if t['negative']=='1' else t['value']=='Gram' for t in gram)
assert len(meet)==276 and sums(meet,'truncated_subtraction_fails')==[30] and all(t['exact_value']!='0' for t in meet)
assert len(paths)==14 and paths[0]['closure']=='6563' and paths[0]['automorphic']==paths[0]['results']=='0'
assert paths[-1]['has_ramanujan_main']==paths[-1]['has_everyplace_theorem']=='1'
html=Path('GLN-seventh-review.html').read_text()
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
print('Verified',len(modules),'historical source hashes,',len(links),'pinned line links across',len(sources),'source files, navigation, replay records for',n,'independent lemmas plus two GLN extracts and arithmetic test summaries.')

