"""Heuristic source screening only. Inspect every hit before interpreting it."""
import re,collections,csv
from pathlib import Path
S=Path('../gln/Challenge.lean').read_text()
starts=list(re.finditer(r'(?m)^(?:(?:private|noncomputable|protected|local|scoped) +)*(?:def|abbrev|structure|inductive|class|theorem|instance|lemma) +([\w₀-₉.ₐ-ₜ\'«»]+)',S))
hits=[]
for i,m in enumerate(starts):
 d=S[m.start():starts[i+1].start() if i+1<len(starts) else len(S)]
 d=d.split('\n\n')[0]
 first=S.count('\n',0,m.start())+1
 def flag(k,x,v):
  hits.append([k,first+d.count('\n',0,x.start()),m[1],v,d[x.start():x.start()+136].replace('\n',' ')])
 for x in re.finditer(r'(?:∀|∃!?|fun|^ +\w+)\s+(?:\(\s*)?([\w\'₀-₉]+)[ \t]*(?=[:,) ])',d,re.M):
  v=x[1]
  if not v or v[0]=='_' or v[0].isdecimal() or v in ['in','fun','x₀','let','if','then','else','where','by','do'] or x[0][0]==' ':continue
  if not re.search(r'(?<![\w\'])'+re.escape(v)+r'(?![\w\'])',d[x.end():]):
   flag('unused?',x,v)
 for x in re.finditer(r"(?<![.\w])([a-zA-Zα-ω][\w'.₁₂₃]*)\s*(?:=|≤|<|>|≠|≥|↔|∧|∨)\s*\1(?![\w'.₁₂₃])",d):flag('reflexive?',x,x[1])
 for x in re.finditer(r"\b((?:Finset|Set)\.univ|(?:Finset|Set)\.range|\w+[.]\w+)\s+(?:∩|⊓|⊔|\\|∪|↔|=|≤|≠|≥) \1\b",d):flag('reflexive?',x,x[1])
 for x in re.finditer(r'(?:Classical\.epsilon|[∑∏]\'|[∑∏]ᶠ|∃ᶠ|sInf |sSup |\.choose\b|\.toReal\b|⨅ |⨆ )',d):flag('choice, limit or totalization',x,x[0])
print('declaration starts',len(starts),collections.Counter(row[0] for row in hits))
with open('logs/screen.csv','w') as f:
 csv.writer(f).writerows([['kind','line','decl','candidate','excerpt']]+hits)
for r in hits:
 if r[0] in ('reflexive?','unused?'):print(r[1],r[2],r[3],r[-1][:85])
