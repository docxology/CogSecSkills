from pathlib import Path
import re,csv
p=Path("logs/fifth")
names=['ReturnAudit','WeilAudit','OrbitAudit','DiagonalAudit']
n=0
for name in names:
    body=Path(name+'.lean').read_text()
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b',body)
    n+=len(re.findall('^theorem ',body,re.M))
    log=(p/(name+'.log')).read_text()
    assert 'sorryAx' not in log and 'error:' not in log
    printed=re.findall(r'depends on axioms: \[(.*?)\]',log)
    assert printed and all(set(a.split(', '))<={'propext','Quot.sound','Classical.choice'} for a in printed)
    assert (p/(name+'-replay.log')).read_text().splitlines()==['replaying '+name,'regular exit 0','replaying '+name+' with --fresh','fresh exit 0']
assert n==16
rank=(p/'rank.log').read_text()
assert '20151121 equalities 1962571' in rank and '10050 equalities 1788' in rank and '2154720 equalities 778074' in rank
assert '2292346' in rank and rank.count('310732')==2 and '655' in rank
rows=list(csv.DictReader(open(p/'bumps.csv')))
assert len(rows)==88 and sum(r['one_loss_fails']=='True' for r in rows)==56
assert max(float(r['correlation_absolute_difference']) for r in rows)<4.08e-56
assert min(float(r['inequality_slack']) for r in rows)>-1e-56
assert len(list(csv.DictReader(open(p/'closures.csv'))))==20
assert len(list(csv.DictReader(open(p/'mentions.csv'))))==5
html=Path('GLN-fifth-review.html').read_text()
assert html.count('<details>')==29 and '{{' not in html and '§' not in html
assert all('id="'+i+'"' in html for i in re.findall('href="#([^"]+)"',html))
links=re.findall('constantterm/gln/blob/[a-f0-9]+/([^#"]+)#L([0-9]+)(?:-L([0-9]+))?',html)
for file,start,end in links:
    assert 0<int(start)<=int(end or start)<=len((Path('../gln')/file).read_bytes().splitlines()),file
print('Verified',len(links),'pinned line links, navigation, replay records for',n,'lemmas, rank, source and numerical summaries.')
