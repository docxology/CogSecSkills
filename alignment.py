"""Lexical provenance of specification holes and non-hole blocks. Never used for kernel equality."""
from pathlib import Path
import collections,re,csv,hashlib,sys
root=Path('../gln')
C=(root/'Challenge.lean').read_bytes()
head=re.compile(rb'(?m)^(?:@\[[^\n]*?\] +)*(?:(?:scoped|private|protected|local|noncomputable|partial) +)*(theorem|lemma|instance|def|structure|abbrev|class|inductive) +')
def norm(x):return b' '.join(x.split())
hits=collections.defaultdict(list);groups=collections.defaultdict(set)
targets={}
for m in head.finditer(C):
 a=m.start(); l=C.count(b'\n',0,a)+1
 end=re.search(rb'\n(?=[^ \t])',C[m.end():])
 body=C[a:m.end()+end.start() if end else len(C)].strip()
 kind=m[1].decode()
 if b'sorry' in body:
  assert body.endswith(b'sorry')
  # Three synthetic instance stubs retain extra section assumptions in their body.
  part=body.split(b':= have :=')[0]+b':=' if b':= have :=' in body else body[:-5]
  cat='hole'
 else:
  cat='other'
  part=body
 signature=norm(part)
 if not signature:continue
 targets[l]=(cat,kind,signature)
 groups[signature[:24]].add(l)
print('specification blocks',collections.Counter(t[0] for t in targets.values()))
assert sum(k=='hole' for k,_,_ in targets.values())==516
lengths=sorted({len(t) for t in groups})
print('key lengths',lengths)
for raw in open('logs/files.txt'):
 name=raw.strip()
 if name=='Challenge.lean':continue
 b=(root/name).read_bytes()
 for m in head.finditer(b):
  a=m.start()
  prefix=norm(b[a:a+110])[:24]
  for length in lengths:
   match=groups.get(prefix[:length])
   if not match:continue
   # Avoid materializing long files and simplify indentation.
   for l in match:
    cat,kind,want=targets[l]
    if not norm(b[a:a+2*len(want)+250]).startswith(want):continue
    hits[l].append((name,b.count(b'\n',0,a)+1))
def matchcount(x):return 'none' if not x else 'unique' if len(x)==1 else 'multiple'
print('matches',collections.Counter((cat,matchcount(hits[l])) for l,(cat,_,_) in targets.items()))
with open('logs/alignment.csv','w') as f:
 w=csv.writer(f);w.writerow(['challenge_line','type','keyword','sites','first_candidate','line','prefix','sha256_normalized_segment'])
 for l,(cat,kind,want) in sorted(targets.items()):
  match=hits[l]
  w.writerow([l,cat,kind,len(match),*(match[0] if match else ['','']),want.decode()[:110],hashlib.sha256(want).hexdigest()])
  if cat=='hole' and len(match)!=1:print('inspect',l,len(match),want.decode()[:105])
print('placeholder kinds',collections.Counter(kind for cat,kind,_ in targets.values() if cat=='hole'))
