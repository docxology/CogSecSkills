import Lean.Elab.ParseImportsFast

def main (args : List String) : IO Unit := do
  let files ← IO.FS.lines (args.headD "files.txt")
  for file in files do
    let header ← Lean.parseImports' (← IO.FS.readFile file) file
    let names := header.imports.map (fun i => i.module.toString)
    IO.println s!"{file}\t{header.isModule}\t{String.intercalate " " names.toList}"
