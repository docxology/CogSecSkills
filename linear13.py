from pathlib import Path as P
s=P("Corner13.lean").read_text()
s="import Hall13\n"+s
s=s.replace('d * d','d').replace('obtain ⟨k₁, inj₁⟩ := ds; obtain ⟨k₂, inj₂⟩ := dt','obtain ⟨col, inj₁, inj₂⟩ := commonColour13 ds dt')
s=s.replace('(k₁ x, k₂ x)','col x').replace('Fin d × Fin d','Fin d')
assert 'k₁' not in s and 'k₂' not in s
s=s.replace('from_perms','from_linear_perms').replace('Equal-length matching and target rescaling are parameters.','Shared colouring and sharp corner. Permutation bounds and target rescaling are parameters.')
P("Linear13.lean").write_text(s)
