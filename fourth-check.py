from pathlib import Path
import re,csv
p=Path('logs/fourth')
def rows(name):
 return list(csv.DictReader((p/(name+'.csv')).open()))
h=rows('hecke')
assert len(h)==2304 and sum(int(i['composed_terms']) for i in h)==3724900
r=rows('rh_spine')
assert len(r)==167 and sum(x['line_test']=='equal' for x in r)==115 and sum(int(x['links_in_subset']) for x in r)==234
m=rows('rh_modules')
assert len(m)==649 and sum(x['in_external_kernel_list']=='True' for x in m)==533
a=rows('eta')
assert len(a)==55 and max(float(x['ratio']) for x in a)<0.501
c=(p/'crossing.log').read_text()
assert sum(map(int,re.findall('entries (\\d+)',c)))==69888
assert sum(map(int,re.findall('detected (\\d+)',c)))==848
assert 'fresh exit 0' in (p/'init-replay.log').read_text()
assert len((p/'init-guards.log').read_text().splitlines())==6
assert 'mismatches incl manifest and toolchain 0' in (p/'rh.log').read_text()
body=Path('GLN-fourth-review.html').read_text()
assert all('id="'+i+'"' in body for i in re.findall('href="#([^"]+)"',body))
assert body.count('<details>')==29 and '{{' not in body
for file,start,end in re.findall('constantterm/gln/blob/[a-f0-9]+/([^#"]+)#L([0-9]+)(?:-L([0-9]+))?',body):
 assert 0<int(start)<=int(end or start)<=len((Path('../gln')/file).read_bytes().splitlines())
print('Fourth report totals, guard replay and internal links verified')
