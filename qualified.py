"""Static namespace check on the fixed challenge. No type elaboration."""
import csv,json,re,collections,hashlib
from pathlib import Path
p=Path('../gln'); S=(p/'Challenge.lean').read_text().splitlines()
out=Path('logs/third');out.mkdir(parents=True,exist_ok=True)
q=json.loads((p/'comparator.json').read_text())
names=set(q['theorem_names'])
assert len(names)==len(q['theorem_names'])==3858
assert q['permitted_axioms']==['propext','Quot.sound','Classical.choice']
stack=[];holes=[];eps=[];decl=None
for i,line in enumerate(S,1):
 m=re.fullmatch(r'(?:(?:noncomputable )?section|namespace)(?: (\S+))? *',line)
 if m:
  stack.extend((v,line.startswith('namespace'),i) for v in (m[1] or '').split('.'))
  continue
 m=re.fullmatch(r'end(?: (\S+))? *',line)
 if m:
  for v in reversed((m[1] or '').split('.')):
   s=stack.pop()
   if v and v!=s[0]: print('scope',i,v,s)
  continue
 m=re.match(r'^(?:@\[.*?\] )*(?:(?:protected|noncomputable|private|scoped|local) )*(def|abbrev|theorem|lemma|instance|class|structure|inductive) (?:\(priority := \w+\) )?(\S+)',line)
 if m:
  key=m[2].rstrip(':')
  name=key[7:] if key.startswith('_root_.') else '.'.join([s[0] for s in stack if s[1]]+[key])
  decl=(i,m[1],name)
 if 'sorry' in line:
  holes.append((*decl,i,decl[2] in names))
 if 'Classical.epsilon' in line:
  eps.append((*decl,i,line.strip()))
print('closed scopes',not stack,'placeholders',len(holes),'qualified',len(set(h[2] for h in holes)),'missing',sum(not h[-1] for h in holes))
print('counts',collections.Counter(h[1] for h in holes),'choices',len(eps),'declarations',len(set(h[0] for h in eps)))
for h in holes:
 if not h[-1]:print('check',h)
for kind,rows,tag in [('targets',holes,'configured'),('choices',eps,'expression')]:
 with (out/(kind+'.csv')).open('w') as f:
  w=csv.writer(f);w.writerow(['start','kind','qualified_name','line',tag]);w.writerows(rows)
assert not stack and len(holes)==len(set(h[2] for h in holes))==516
assert all(h[-1] for h in holes)
assert len(eps)==len(set(h[0] for h in eps))==55
