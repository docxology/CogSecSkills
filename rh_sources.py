"""Compare secondary proof-slice claims to the project import graph and exact sources."""
from pathlib import Path
import csv,json,collections,hashlib,functools
src=Path('../gln')
stats=Path('home/rh-source-stats.json')
assert hashlib.sha256(stats.read_bytes()).hexdigest()=='18282d9ad33b8d22874b79ca677ce76fce65773a871d0fb3e40db04b6100eca4'
data=json.loads(stats.read_bytes())
H={}
for line in open('logs/headers.tsv'):
 f,_,imports=line.rstrip('\n').split('\t')
 H[f[:-5].replace('/','.')]=imports.replace('«','').replace('»','').split()
assert len(H)==129497
@functools.cache
def ancestors(k):
 r={k}
 for m in H[k]:
  if m in H:r.update(ancestors(m))
 return frozenset(r)
def filename(m):
 assert m in H
 return m.replace('.','/')+'.lean'
@functools.cache
def content(m):return (src/filename(m)).read_text().splitlines()
K=set(data['all_kernel_referenced_gln_modules'])
root='GaussianModel.Foundations.RiemannHypothesisAndCodes'
asm='GaussianModel.Foundations.Assembly.RiemannHypothesis'
assert K<=ancestors(root)
assert K-ancestors(asm)=={root}
for key,mods in [(root,ancestors(root)),(asm,ancestors(asm)),('kernel_referenced_gln_modules',K)]:
 z=data['module_cones'][key]
 lines=sum(len(content(m)) for m in mods)
 print(key,len(mods),lines)
 assert (len(mods),lines)==(z['files'],z['lines'])
assert set(data['module_cones']['kernel_referenced_gln_modules']['unused_assembly_module_list'])==ancestors(asm)-K
with open('logs/fourth/rh_modules.csv','w') as f:
 w=csv.writer(f);w.writerow(['module','lines','in_assembly','in_external_kernel_list','sha256'])
 for k in sorted(ancestors(root)):
  w.writerow([k,len(content(k)),k in ancestors(asm),k in K,hashlib.sha256((src/filename(k)).read_bytes()).hexdigest()])
# Source link and necessary import-path checks for published spine nodes.
nodes=[n for a in data['top_spine_layers'].values() for n in a]
byname={n['name']:n for n in nodes}
assert len(nodes)==len(byname)
c=collections.Counter()
with open('logs/fourth/rh_spine.csv','w') as f:
 w=csv.writer(f);w.writerow(['name','file','line','line_test','links_in_subset','outside_subset'])
 for n in nodes:
  m=n['module'];assert m in K and n['rel']==filename(m)
  l=n['line'];sig=n['source_sig']
  if l:
   a=' '.join(content(m)[l-1].split());b=' '.join(sig.split())
   match='equal' if a==b else 'prefix' if a.startswith(b) or b.startswith(a) else 'inspect'
   if match=='inspect':print('inspect',n['name'],a[:42],b[:42])
  else:match='no anchor'
  c[match]+=1
  e=0
  for v in n['val_gln_deps']:
   if v not in byname:continue
   dep=byname[v]['module']
   assert dep in ancestors(m),(m,dep)
   e+=1
  w.writerow([n['name'],filename(m),l,match,e,len(n['val_gln_deps'])-e])
  c['edges']+=e;c['outside']+=len(n['val_gln_deps'])-e
print('spine',len(nodes),dict(c))
print('Assembly omitted',len(ancestors(asm)-K),'root omitted',len(ancestors(root)-K))

# Extracted library cross-check. Blob IDs use Git SHA-256 in the extraction.
manifest={p:(h,int(n)) for p,h,n in csv.reader(open('logs/fourth/core.tsv'),delimiter='\t')}
modules={p for p in manifest if p.startswith(('GaussianModel/','Results/'))}
assert len(modules)==2016
failure=[]
for p in sorted(modules|{'lean-toolchain','lake-manifest.json'}):
 b=(src/p).read_bytes()
 ok=(hashlib.sha256(b'blob %d\0'%len(b)+b).hexdigest(),len(b))==manifest[p]
 if not ok:failure.append(p)
print('extracted modules',len(modules),'mismatches incl manifest and toolchain',len(failure),failure[:3])
for key,mods in [('root',ancestors(root)),('kernel',K)]:
 mis={filename(m) for m in mods}-modules
 print('missing in extraction',key,len(mis))
 assert not mis
assert not (set(failure)&modules)
# Entry-level paths from the reported proof metadata with no line given.
for n in nodes:
 if n['full_dag_dist']>2 or n['line']:continue
 print(n['name'],filename(n['module']))

