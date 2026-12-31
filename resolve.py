"""Second pass. Compare names, signatures and content on the unmatched subset only."""
from pathlib import Path
import hashlib,csv,re,collections
p=Path('logs/alignment.csv')
rows=list(csv.DictReader(p.open()))
S=Path('../gln/Challenge.lean').read_text().splitlines()
def norm(x):return ' '.join(x.split())
def body(l):
 end=l
 while end<len(S) and S[end].startswith(' '):end+=1
 b=norm('\n'.join(S[l-1:end]))
 if b.endswith('sorry'):
  return b.split(':= have :=')[0]+':=' if ':= have :=' in b else b[:-5].strip()
 return b
targets={};idx=collections.defaultdict(list)
for row in rows:
 if row['sites']!='0':continue
 l=int(row['challenge_line']);b=body(l)
 assert hashlib.sha256(b.encode()).hexdigest()==row['sha256_normalized_segment'],l
 if row['keyword']=='instance':
  t=re.sub(r'(instance (?:\(priority := \w+\) )?)inst\S+ ',r'\1',b)
  kind='anonymous instance'
 elif row['keyword']=='theorem':
  t=b.removesuffix(' :=')
  kind='alternative proof syntax'
 else:
  t=b.replace('[Integers.Large L]','[Large L]')
  kind='namespace qualification'
 if l in {1866,6764,10240,10365,15194,16432,16470,16494,36505}:
  t=(b if l in {10365,16494,36505} else t).removesuffix(' :=')+' where'
  kind='instance where syntax'
 targets[l]=(t,kind)
 idx[t[:17]].append(l)
hits=collections.defaultdict(list)
pattern=re.compile(rb'(?m)^(?:(?:noncomputable|scoped|local|protected) )*(?:instance|theorem|def (?:ScalarsExist|PointsAreZeros|ZerosArePoints)) ')
for raw in open('logs/files.txt'):
 name=raw.strip()
 if name=='Challenge.lean':continue
 buf=(Path('../gln')/name).read_bytes()
 for m in pattern.finditer(buf):
  i=m.start()
  key=norm(buf[i:i+68].decode(errors='ignore'))[:17]
  for l in idx.get(key,[]):
   t,kind=targets[l]
   text=norm(buf[i:i+len(t.encode())*2+120].decode(errors='ignore'))
   if not text.startswith(t):continue
   rest=text[len(t):]
   if kind=='alternative proof syntax' and not rest.startswith((' where',' |',' :=')):continue
   hits[l].append((name,buf.count(b'\n',0,i)+1,rest[:20]))
print('second pass',len(targets))
for row in rows:
 l=int(row['challenge_line'])
 row['rule']='whitespace'
 if l not in targets:continue
 row['rule']=targets[l][1]
 if hits[l]:
  row['sites']=len(hits[l])
  row['first_candidate'],row['line'],_=hits[l][0]
 else:print('review',l,targets[l][0][:108])
print(collections.Counter((r['type'],r['rule'],min(2,int(r['sites']))) for r in rows))
with open('logs/alignment-final.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
