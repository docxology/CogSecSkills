from pathlib import Path as P
import hashlib,subprocess
pin='9924a353b78b2920c20fdf585ae0e302d6206451'
def part(m,a=1,b=None):
    f='GaussianModel/Ramanujan/'+m+'.lean'
    raw=(P('../gln')/f).read_bytes()
    assert raw==subprocess.check_output(['git','-C','../gln','show',pin+':'+f])
    s='\n'.join(raw.decode().splitlines()[a-1:b])+'\n'
    print(m,a,b,hashlib.sha256(s.encode()).hexdigest())
    return s
m=part('HardFields/Witness/Main')
s=m.split('set_option')[0].replace('Witness.Defs','FarMatrices.Defs')
s+=part('Field/Defs',3,26).replace('GaussianFoundations.Galois Maass ','')+'\nend HasChar\nend RamanujanBound\nend\n'
s+=part('HardFields/Witness/Defs',4)+'\nset_option'+m.split('set_option',1)[1]
s+='\nopen RamanujanBound.HardFields\n'
for n in ['Witness.exists_additive_le','Witness.exists_rankFun','Witness.IsRankFun.exists_space','Witness.hasWitness_of','Witness.le_of_near','IsFar.hasWitness']:
    s+='#print axioms '+n+'\n'
P('Witness13.lean').write_text(s)
