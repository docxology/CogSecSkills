from pathlib import Path
import re,hashlib,csv,subprocess
p=Path("logs/sixth")
head="9924a353b78b2920c20fdf585ae0e302d6206451"
assert subprocess.check_output(['git','-C','../gln','rev-parse','HEAD'],text=True).strip()==head
modules=list(csv.DictReader(open('logs/fourth/rh_modules.csv')))
assert len(modules)==649
for row in modules:
    file=Path('../gln')/(row['module'].replace('.','/')+'.lean')
    assert hashlib.sha256(file.read_bytes()).hexdigest()==row['sha256'],file
names=['SelectionAudit','HeightAudit','FiltrationAudit','CasimirAudit','PlaneAudit','PoleAudit']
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
assert n==25
def get(name):
    return list(csv.DictReader(open(p/(name+'.csv'))))
def sums(rows,*cols):return [sum(int(row[k]) for row in rows) for k in cols]
cs,hn,po=map(get,('casimir','slopes','poles'))
assert len(cs)==20 and sums(cs,'basis_vectors','matrix_entries','centrality_checks','reversal_fails')==[300,21554,31828,250]
assert len(hn)==160 and sums(hn,'thresholds','least_fails')==[7996,350]
assert len(po)==1800 and sums(po,'tail_omitted_fails')==[15] and all(int(r['lhs'])<=int(r['rhs']) for r in po)
assert [sum(int(r[k])==4 if k=='s' else int(r[k])>0 for r in po) for k in ('s','lhs','bonus')]==[450,118,90]
assert '25600 7296 13899' in (p/'slopes.log').read_text()
assert '6118 2' in (p/'poles.log').read_text()
html=Path('GLN-sixth-review.html').read_text()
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
print('Verified',len(modules),'historical source hashes,',len(links),'pinned line links across',len(sources),'source files, navigation, replay records for',n,'lemmas and arithmetic test summaries.')

