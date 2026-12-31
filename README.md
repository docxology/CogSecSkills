# Independent review of GLN

[Read the mathematical review](ThirteenthReview.md) · [Findings by severity](EleventhReview.md#cumulative-findings-by-severity) · [Build reproducer](GitHub-issue.md) · [Latest proof logs](logs/publication)

This branch collects thirteen rounds of review of [constantterm/gln at 9924a353b78b](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451). The work is independent of the GLN authors. It uses [CogSecSkills](https://github.com/docxology/CogSecSkills/tree/c4819775ed132d810701e2b60c5d38d9a8c9eff3) to track assumptions and distinguish a failed build, a counterexample to a stronger statement, and an error in a theorem.

**The review confirmed one major build reproducibility issue. It found no major or critical mathematical error in the arguments checked.** Coverage is partial. A full clean build, complete comparator run and independent replay of the entire proof export remain open in this review.

| Question | Evidence and conclusion |
|---|---|
| Can the Circle target build when its Mathlib object is absent? | [GLN-01](Validation.md) reproduced again on Lean 4.34.1. The [dependency step](logs/publication/deps.log) passed. [Compilation](logs/publication/olean.log) failed at line 6. Only `ForMathlib.Preliminaries` appears under [importArts](logs/publication/CircleGroupPreliminaries.setup.json). Other dependencies were cached. |
| Can the matching bound improve? | [Common colouring](Hall13.lean) and a [sharper rank estimate](Corner13.lean) reduce 6d² + 14 to **6d + 8** [under the stated permutation and category hypotheses](Linear13.lean). |
| How large are the recursive stability weights? | [The refined descent](Roof13.lean) uses 84 in place of 96. The original and refined closed products now both have Lean proofs, detailed below. |
| What does the hard-field proof need? | [Witness13](Witness13.lean) derives the witness from the stated separation hypothesis for every nonempty finite amplification. This does not establish that hypothesis for every relevant family. |
| Do different grid points have to be jointly independent? | [Grid13](Grid13.lean) exhibits a four-point relation. GLN uses independence along each transversal. [Actions13](Actions13.lean) checks assembly into one functor given suitable local actions. |

## Additional proof and build checks

The [thirteenth report](ThirteenthReview.md#solving-the-recursion) derived the finite product by hand after verifying the maximizing endpoint. The publication update verifies the product itself in Lean. For positive t at most one and D at least one, unfold each step at t/D and shift the remaining product by one index. The induction gives

```text
W(n,t) = (D U)^n / t × ∏ (1 + A D^j / t)    for j = 0, …, n−1.
D = 4(1+c)(R+1)    U = B(1+C c)^R(1+c)    c ≥ 0.
```

[ClosedProduct](ClosedProduct.lean) proves the abstract identity. [OriginalFormula](OriginalFormula.lean) uses (A,B,C) = (96,39,13) and [ImprovedFormula](ImprovedFormula.lean) uses (84,33,11). The latter depends on the slightly wider cut interval explained in the report. The two variants share declaration names and are checked separately. The three additional modules bring the latest round and its update to **41 module replays and 43 axiom reports**. Earlier rounds overlap and are excluded from this count.

The build failure concerns a dynamic import. A prebuilt Circle object can mask it. The [issue text](GitHub-issue.md) describes a candidate fix. Verifying an entire project build with that change remains outstanding. The reports capture the scope at each round. Their earlier publication notes are historical.

## Quick verification

Use a fresh directory for the following commands. The checks need Git, Python 3 and GNU sha256sum. They verify the evidence snapshot, compare three new replay records, and rerun the exact finite tests without a Lean installation.

```bash
git clone --single-branch --branch audit/gln-9924a353b78b https://github.com/docxology/CogSecSkills.git gln-review
cd gln-review
sha256sum --check --quiet SHA256SUMS
python3 -BS check_publication.py
```

To compile the new proofs, first follow the reproduction instructions through the [thirteenth review](#thirteenth-review) with sibling GLN sources. From the audit root run `bash replay_product.sh`. Build output varies across machines. Verify the downloaded checksums before regenerating logs. The public history contains the reports, source extracts, tests and logs. It excludes local dependency trees, credentials and compiled artifacts.

GLN extracts follow the [upstream Apache 2.0 license](GLN-LICENSE). The audit modules include adaptations for focused imports, explicit parameters and revised estimates. Consult the corresponding generator scripts and reports for these changes.

## Review archive


**Latest report** — open GLN-thirteenth-review.html or ThirteenthReview.md.

**Twelfth review** — open GLN-twelfth-review.html or TwelfthReview.md. See ContinuousCut.lean for the stronger stability estimate.

**Eleventh review** — open GLN-eleventh-review.html or EleventhReview.md. GLN06.lean is the standalone reproducer.

**Tenth review** — open GLN-tenth-review.html or TenthReview.md for simultaneous lifts, entropy matching, hard fields and categorical stability.

**Ninth review** — open GLN-ninth-review.html or NinthReview.md for the geometric averaging construction.

**Eighth review** — open GLN-eighth-review.html or EighthReview.md for the loop interval, coefficient sequences, averaging and geometric sign.

**Seventh review** — open GLN-seventh-review.html or SeventhReview.md for the Ramanujan induction, Gram form and local transfer.

**Sixth review** — open GLN-sixth-review.html or SixthReview.md for limits, slopes, Riemann–Roch, Laplacians and gamma poles.

**Fifth review** — open GLN-fifth-review.html or FifthReview.md for the independent proof checks.

**Fourth review** — open GLN-fourth-review.html or FourthReview.md for the fourth review. Start with GLN-validation.html for the validated build failure. GitHub-issue.md is the unsent draft.
**Third review** — open GLN-validation.html or Validation.md for the third review. GitHub-issue.md is the standalone unsent submission. See the third review instructions below.
Start with **GLN-deep-review.html** for the extended review. DeepReview.md contains its text. The first report below preserves the earlier 13-module snapshot. The follow-up adds three modules and two new mathematical test suites.
Open GLN-review.html locally for the report and expandable comparison of all 29 headline theorem signatures. Audit.md contains the narrative. See logs/headlines.csv for the same index as data. No network is needed to read the report. Links to primary sources require a connection.

## Reproduction

Use a working copy of this archive in a new directory named gln-review. The checked original belongs in a sibling named gln. The scripts write outputs to logs in the working copy, so keep the original zip for reference. The full build and export need substantial disk and memory. The setup below assumes git, Bash, Python 3.12, Lean 4.34.1 and its Lake on PATH. Pandoc is needed only for the HTML.

From gln-review, obtain the sources and a separate build tree.

```sh
git init -q ../gln
git -C ../gln fetch --depth=1 https://github.com/constantterm/gln.git 9924a353b78b2920c20fdf585ae0e302d6206451
git -C ../gln checkout --detach FETCH_HEAD
mkdir deps
git -C ../gln archive HEAD | tar -x -C deps
export LEAN_NUM_THREADS=3
lean --version
```

### Cold dependency test

Resolve the pinned packages without downloading compiled Mathlib objects. Start with an unbuilt Circle module. A prepopulated cache can mask GLN-01. The next target was run twice, both with exit 1. Keep the setup JSON if you wish to compare the Lake dependency list.

```sh
(cd deps && MATHLIB_NO_CACHE_ON_UPDATE=1 lake build +ForMathlib.CircleGroupPreliminaries:olean)
cp deps/.lake/build/ir/ForMathlib/CircleGroupPreliminaries.setup.json logs/
bash fixture.sh
```

The fixture creates a fresh subdirectory. It retains the real import shim and substitutes a small local dependency. It checks for cold failure, ordinary import success and late import success after the ordinary build. This reproduces the mechanism without requiring a Mathlib build.

### Source and statement checks

```sh
git -C ../gln ls-files '*.lean' > logs/files.txt
(cd deps && lean --run ../Headers.lean ../logs/files.txt) > logs/headers.tsv
python3 -BS inventory.py
python3 -BS compare.py
python3 -BS paths.py
python3 -BS probes.py
python3 -BS render.py
```

The inventory uses a text pattern for file imports, including the custom newer_import. Headers.lean uses Lean.parseImports' independently and sees only actual header imports. The paths script uses this second graph. The available subset changes with Mathlib build progress. logs/available.txt in the original archive contains the final 13-module sample. The 37 MB header listing and tools are omitted from the archive and regenerated by the commands above.

### Targeted Lean checks

The controls include an intentional missing proof. It is isolated from the project. For the sample, use the original logs/available.txt before overwriting it by a new run of compare.py. Lake can compile any missing prerequisites.

```sh
(cd deps && lean ../Controls.lean)
(
  cd deps
  mapfile -t targets < ../logs/available.txt
  test "${#targets[@]}" -gt 0 || exit 1
  lake build "${targets[@]/#/+}" || exit 1
  for m in "${targets[@]}"; do lake env leanchecker "$m" || exit 1; done
  lake env leanchecker --verbose --fresh Results.AllFields.MackeyObstruction.MultisetPairs
  lake env lean ../Boundary.lean
)
python3 -BS footprint.py
```

### End-to-end follow-up

Only run on a suitably provisioned machine. The local attempt stopped during the default build. Both cache endpoints denied access here. With no cache, build the Circle dependency before the full project. AuditTargets.lean is a prepared follow-up, unexecuted here. It projects the ordinary RH clause and requests axiom lists, and cannot replace an independent comparator.

```sh
cd deps
lake exe cache get
lake build +Mathlib.MeasureTheory.Group.Circle:olean
lake build
lake env lean ../AuditTargets.lean
```

For the separate challenge comparison and export checks, follow the [published procedure and logs](https://math.mit.edu/~drew/gln/). The report describes the change in allocator setting. The archive does not contain those exports or assert a local comparator pass.

## Log guide

- inventory.log, comparison logs, revisions.json, modules.csv, closures.csv, depth.csv, inspection.csv and external.csv give revision, graph and source evidence. LF is a newline count.
- build.log is the incomplete default build. footprint.log records the final snapshot. The denominator in Lake output changes as jobs are discovered.
- targeted*.log and replay*.log cover the two batches of 5 and 8 project modules. fresh.log records the extra replay from an empty environment. checker-negative.log is a deliberate invalid-module test.
- control.log includes import failures before project prerequisites existed. circle1.log, circle2.log, the setup JSON, paths.log and fixture.log isolate the distinct scheduling defect.
- boundary.log and probes.log cover the abstract order argument and deterministic arithmetic tests. The former validates an implication in ordered algebra and the latter tests selected examples. Neither imports Results.All.
- The checksum list covers files in the archive apart from itself. Build logs contain local paths. No credentials, raw cache diagnostics, compiler installation, Git database or third-party binary exports are bundled.

## Extended review reproduction

Use the checkout, toolchain and generated logs/files.txt described above. NumPy 2.3.5 and SymPy 1.14.0 were used with Python 3.12. Use a copy for reruns. Scripts regenerate the CSV files. Keep the shipped logs for comparison.

```sh
bash recheck.sh > logs/recheck.log
python3 -BS alignment.py > logs/alignment.log
python3 -BS resolve.py > logs/resolve.log
python3 -B curvature.py > logs/curvature.log
python3 -B nonlinear.py > logs/nonlinear.log
(
  cd deps
  lake build +Mathlib.Data.Fin.VecNotation:olean +Mathlib.Data.Setoid.Basic:olean
  lake env lean ../Witnesses.lean
  mapfile -t targets < ../logs/extra.txt
  lake build "${targets[@]/#/+}" || exit 1
  lake env leanchecker --verbose "${targets[@]}"
)
python3 -BS render_deep.py
python3 -BS verify_review.py
```

The fixture creates a new local package under fixture-* each time. The checksums can vary with compiler versions. The key comparison is within one run. The second alignment pass uses nine manually selected instance lines specific to this commit. The CSV records the first text candidate for each recognized block. The review does not assume uniqueness for repeated signatures.

The optional earlier incremental.sh experiment uses a simpler control. logs/parent.log records the 180-second bounded build of +ForMathlib.CircleLemmas:olean, which exited 124 during Mathlib. logs/ready2.txt records all 16 targeted modules and logs/extra.txt the third batch. The exploratory scopecheck.py output in logs/screen.* is a lexical aid with false positives, excluded from issue counts. To validate the original archive from its extracted directory, use sha256sum -c SHA256SUMS.

## Third review

Run the dependency test before building Mathlib Circle. Start with the pinned sources and package directories in deps/.lake/packages. This test shares the package build cache, creates an isolated local project, and caps the final build at 40 seconds. The test exits early if Circle has already been built. Run the following from the audit directory with Lean on PATH and logs/headers.tsv generated as described above.

```sh
mkdir -p logs/third
bash dependency-test.sh
bash recheck.sh
python3 -BS qualified.py
python3 -BS impact.py
python3 -BS tensor.py
lean Bridge.lean
python3 -BS render_validation.py
```

The initial real-target rerun is recorded in logs/third/cold.log with its original setup JSON. The before and after files capture the separate fixture with the same Lake configuration. The standalone draft includes a title. Its body is recorded in logs/third/issue.md. Publication was blocked. No issue number was assigned.

## Fourth review

Use the same GLN checkout, Lean 4.34.1, and Python 3.12. The analytic script needs mpmath 1.3.0. The initial variant used import Lean. The supplied version uses import Init. The two runs have the same arithmetic proof bodies. The unprefixed guards and replay logs record the initial variant. The init-prefixed logs record the supplied version. Replay tests the audit lemmas only.

```sh
mkdir -p home/minimal logs/fourth
export LEAN_PATH="$PWD/home/minimal"
lean -o home/minimal/HeckeGuards.olean HeckeGuards.lean
leanchecker --verbose HeckeGuards
leanchecker --fresh --verbose HeckeGuards
python3 -BS maass.py
python3 -BS crossing.py
python3 -B analytic.py
```

For the metadata comparison, first generate logs/headers.tsv with Headers.lean as above. The external statistics are data from Dmitrii Fedorov's [public RH dependency analysis](https://github.com/dmitrii-f-q27/gln-rh-kernel-slice/blob/85545cf1159427508ee779dd97caa937cacfbdc6/rh-slice/rh_slice_stats.json). The local script checks their SHA-256 before use. The package contains the derived comparison data and a Git manifest for [ghgit/gln-gaussian-core](https://github.com/ghgit/gln-gaussian-core/tree/c08d50770c65ccfd1e2f41aa15e6dbf7f62e0604151fbf16cb34ebdf7bd164c1). No third-party code is run.

```sh
gh api repos/dmitrii-f-q27/gln-rh-kernel-slice/contents/rh-slice/rh_slice_stats.json?ref=85545cf1159427508ee779dd97caa937cacfbdc6 --jq '.content' | base64 -d > home/rh-source-stats.json
gh api 'repos/ghgit/gln-gaussian-core/git/trees/c08d50770c65ccfd1e2f41aa15e6dbf7f62e0604151fbf16cb34ebdf7bd164c1?recursive=1' --jq '.tree[]|select(.type=="blob" and ((.path|endswith(".lean")) or .path=="lean-toolchain" or .path=="lake-manifest.json"))|[.path,.sha,.size]|@tsv' > logs/fourth/core.tsv
python3 -BS rh_sources.py
python3 -BS render_fourth.py
python3 -BS fourth-check.py
```

The final validation script checks the archived reports and logs, including the recorded exit status. It is not a replacement for replay. The extraction uses Git SHA-256 blob names. These differ from bare SHA-256 hashes of file contents in rh_modules.csv.

## Fifth review

The fifth review uses the original checkout, the same pinned Mathlib packages in deps and Lean 4.34.1. Use Bash from gln-review. Generate logs/headers.tsv with Headers.lean as above for the import comparison. The Lean lemmas are independent of GLN. The three files with Mathlib imports use only the listed subset of its modules. The replay outputs are under logs/fifth. The numeric comparison uses mpmath 1.3.0. Run these steps in a working copy.

```sh
set -eu
mkdir -p home/fifth logs/fifth
(cd deps && lake --no-cache build Mathlib.Algebra.Group.Subgroup.ZPowers.Basic Mathlib.Algebra.Order.Field.Basic Mathlib.Tactic.FieldSimp Mathlib.Tactic.Linarith Mathlib.Tactic.Ring Mathlib.Data.Finset.Card)
export LEAN_PATH="$PWD/home/fifth"
for dir in "$PWD"/deps/.lake/packages/*/.lake/build/lib/lean; do export LEAN_PATH="$LEAN_PATH:$dir"; done
for mod in ReturnAudit WeilAudit OrbitAudit DiagonalAudit; do
  lean -o home/fifth/$mod.olean $mod.lean > logs/fifth/$mod.log 2>&1
  leanchecker --verbose "$mod" > logs/fifth/$mod-replay.log 2>&1
  echo 'regular exit 0' >> logs/fifth/$mod-replay.log
  leanchecker --verbose --fresh "$mod" >> logs/fifth/$mod-replay.log 2>&1
  echo 'fresh exit 0' >> logs/fifth/$mod-replay.log
done
python3 -BS source_audit.py > logs/fifth/sources.log
python3 -BS rank_audit.py > logs/fifth/rank.log
python3 -B bump_audit.py > logs/fifth/bumps.log
python3 -BS render_fifth.py
python3 -BS fifth_check.py
```

The final check inspects saved records. The Lean commands above perform the actual replay. The first audit's SHA checks and the later checks can be run on the unmodified archive using verify_review.py with the path to the zip as its argument.

## Sixth review

Use Bash, Lean 4.34.1 and the pinned checkout and dependency sources above. These independent modules can be built from the listed Mathlib prerequisites without building GLN. The included build.log records the incremental filter build in the existing working copy. The complete prerequisite list for this round is generated from the six imports below. Run from gln-review with the audit logs and previous signature table in place. Python tests require only the standard library. Leave Python assertions enabled.

```sh
set -eu
mkdir -p home/sixth logs/sixth
mods=(SelectionAudit HeightAudit FiltrationAudit CasimirAudit PlaneAudit PoleAudit)
mapfile -t imports < <(awk '$1=="import" && $2 ~ /^Mathlib\./ {print $2}' "${mods[@]/%/.lean}" | sort -u)
(cd deps && lake --no-cache build "${imports[@]}")
export LEAN_PATH="$PWD/home/sixth"
for dir in "$PWD"/deps/.lake/packages/*/.lake/build/lib/lean; do export LEAN_PATH="$LEAN_PATH:$dir"; done
for mod in "${mods[@]}"; do
  lean -o home/sixth/$mod.olean $mod.lean > logs/sixth/$mod.log 2>&1
  leanchecker --verbose "$mod" > logs/sixth/$mod-replay.log 2>&1
  echo 'regular exit 0' >> logs/sixth/$mod-replay.log
  leanchecker --verbose --fresh "$mod" >> logs/sixth/$mod-replay.log 2>&1
  echo 'fresh exit 0' >> logs/sixth/$mod-replay.log
done
for script in casimir slopes poles; do
  python3 -BS "$script.py" > "logs/sixth/$script.log"
done
python3 -BS render_sixth.py
python3 -BS sixth_check.py
```

In slopes.csv a subspace is a bit set of its vectors including zero. Flags are subspace and coefficient pairs. Spectrum entries pair each rational slope with its mass. In poles.csv the real coordinates u, v, z and s are expressed in eighths. The angular indices m and n are integers. The final column flags failures after deliberately omitting the filtered correction term. In casimir.csv the final column counts basis words where reversed order failed. The replay logs cover only the independent lemmas. Run verify_review.py on the supplied zip to verify file digests.

## Seventh review

Use Bash and Lean 4.34.1 with pinned Mathlib and the sibling gln source checkout described above. Generate logs/headers.tsv using the Source and statement checks section for paths7.py. The extracts are generated locally from GLN (Apache 2.0, see ../gln/LICENSE). Their hashes and exact line ranges appear in the two extraction logs. The original GLN checkout is read only. The modules each have their own namespace and no GLN imports. Build logs from a rerun can differ when the dependency cache is warm.

```sh
set -eu
mkdir -p logs/seventh home/seventh
python3 -BS extract7.py > logs/seventh/extraction.log
python3 -BS extract_gram7.py > logs/seventh/extract-gram.log
mapfile -t imports < <(awk '$1=="import" && $2 ~ /^Mathlib\./ {print $2}' GrowthAudit.lean OrbitalAudit.lean SignAudit.lean home/seventh/{OriginalBracket,GramExcerpt}.lean | sort -u)
(cd deps && lake --no-cache build "${imports[@]}") > logs/seventh/expbuild.log 2>&1
export LEAN_PATH="$PWD/home/seventh"
for dir in "$PWD"/deps/.lake/packages/*/.lake/build/lib/lean; do export LEAN_PATH="$LEAN_PATH:$dir"; done
for mod in GrowthAudit OrbitalAudit SignAudit OriginalBracket GramExcerpt; do
  src="$mod.lean"
  case "$mod" in OriginalBracket|GramExcerpt) src=home/seventh/$mod.lean ;; esac
  lean -o home/seventh/$mod.olean "$src" > logs/seventh/$mod.log 2>&1
  leanchecker --verbose "$mod" > logs/seventh/$mod-replay.log 2>&1
  echo 'regular exit 0' >> logs/seventh/$mod-replay.log
  case "$mod" in OriginalBracket|GramExcerpt) continue ;; esac
  leanchecker --verbose --fresh "$mod" >> logs/seventh/$mod-replay.log 2>&1
  echo 'fresh exit 0' >> logs/seventh/$mod-replay.log
done
python3 -BS paths7.py
python3 -BS lattices7.py > logs/seventh/lattices.log
python3 -BS meet7.py > logs/seventh/meet.log
python3 -BS gram7.py > logs/seventh/gram.log
python3 -BS orbital7.py > logs/seventh/orbits.log
python3 -BS render_seventh.py
python3 -BS seventh_check.py
```

The exact arithmetic programs require only Python's standard library with assertions enabled. Each pair in gram.csv is the real and imaginary part of a Gaussian rational. The negative column marks a verified negative value on the indicated residue block. The trace_pass column tests the weaker trace condition. In meet.csv the three cases are constant, alternating rational and positive integral weights. The wrong-sign and reduced-character columns of orbits.csv are deliberate changes to the local comparison. Run verify_review.py on the original archive for file integrity before regenerating logs.

### Eighth review

Use the separate pinned deps tree described above, with package sources available, Lean 4.34.1 and Lake on PATH. Start in gln-review. These commands regenerate the excerpts from the sibling checkout, build the minimal Mathlib imports and run the checks. Allow several minutes for fresh replay. GLN-LICENSE is the upstream license. The scripts record changes to imports, namespaces, parameters and proof substitutions. The two original Lean files for this review are TraceZero.lean and SignBridge.lean.

```sh
set -eu
mkdir -p home/eighth logs/eighth
python3 -BS extract_loop8.py >logs/eighth/loop-source.log
python3 -BS extract_band8.py >logs/eighth/band-source.log
python3 -BS extract_ops8.py >logs/eighth/ops-source.log
mapfile -t imports < <(awk '$1=="import" && $2 ~ /^Mathlib\./ {print $2}' TraceZero.lean SignBridge.lean home/eighth/{LoopCheck,TraceBand,OperatorCheck}.lean | sort -u)
(cd deps && lake --no-cache build "${imports[@]}")
export LEAN_PATH="$PWD/home/eighth"
for dir in "$PWD"/deps/.lake/packages/*/.lake/build/lib/lean; do export LEAN_PATH="$LEAN_PATH:$dir"; done
for mod in LoopCheck TraceZero TraceBand SignBridge OperatorCheck; do
  src="home/eighth/$mod.lean"
  case "$mod" in TraceZero|SignBridge) src=$mod.lean ;; esac
  lean -o home/eighth/$mod.olean "$src" >logs/eighth/$mod.log 2>&1
  leanchecker --verbose "$mod" >logs/eighth/$mod-replay.log 2>&1
  echo 'regular exit 0' >>logs/eighth/$mod-replay.log
done
for mod in TraceBand SignBridge; do
  file=logs/eighth/TraceBand-fresh.log
  if test "$mod" = SignBridge; then file=logs/eighth/SignBridge-replay.log; else : >"$file"; fi
  leanchecker --verbose --fresh "$mod" >>"$file" 2>&1
  echo 'fresh exit 0' >>"$file"
done
python3 -BS bands8.py >logs/eighth/bands.log
python3 -BS operators8.py >logs/eighth/operators.log
python3 -BS render_eighth.py
python3 -BS eighth_check.py
```

The two arithmetic scripts use only the standard library. Run with assertions enabled. Table summaries include all numeric columns in header order. Each source log lists original file stem, inclusive range and SHA-256 followed by the generated file digest. The build logs in the archive record incremental dependency preparation. The reproduction above combines the same imports in one build.

### Ninth review

Use Bash from gln-review with the pinned sibling checkout, Lean 4.34.1 and its Lake on PATH, Python with assertions enabled, and Pandoc. Generate logs/headers.tsv as described in Source and statement checks. The first subshell uses the separate deps tree with package sources available. Run it before building Circle. The expected exit codes are 0 for deps and 1 for olean. Leave an existing Circle build intact and use a separate fresh deps tree for the cold test if needed.

```sh
set -eu
mkdir -p logs/ninth home/ninth
(
cd deps
test ! -e .lake/packages/mathlib/.lake/build/lib/lean/Mathlib/MeasureTheory/Group/Circle.olean
for f in ForMathlib/{CircleGroupPreliminaries,Preliminaries}.lean; do cmp "$f" "../../gln/$f"; done
for t in deps olean; do
  ret=0
  lake --no-cache build "+ForMathlib.CircleGroupPreliminaries:$t" >"../logs/ninth/cold-$t.log" 2>&1 || ret=$?
  echo "exit $ret" >>"../logs/ninth/cold-$t.log"
  tail -6 "../logs/ninth/cold-$t.log"
done
)
for m in blocks charts schedule; do python3 -BS "${m}9.py" >logs/ninth/$m-source.log; done
mapfile -t imports < <(awk '$1=="import" && $2 ~ /^Mathlib\./ {print $2}' FibreAudit.lean Transfer.lean Assembly.lean Window.lean home/ninth/{Blocks,Charts,Schedule}.lean | sort -u)
(cd deps && lake --no-cache build "${imports[@]}")
export LEAN_PATH="$PWD/home/ninth"
for dir in "$PWD"/deps/.lake/packages/*/.lake/build/lib/lean; do export LEAN_PATH="$LEAN_PATH:$dir"; done
for mod in Blocks Charts Schedule FibreAudit Transfer Assembly Window; do
  src="$mod.lean"
  case "$mod" in Blocks|Charts|Schedule) src=home/ninth/$mod.lean ;; esac
  lean -o home/ninth/$mod.olean "$src" >logs/ninth/$mod.log 2>&1
  leanchecker --verbose "$mod" >logs/ninth/$mod-replay.log 2>&1
  echo 'regular exit 0' >>logs/ninth/$mod-replay.log
done
leanchecker --verbose --fresh FibreAudit >>logs/ninth/FibreAudit-replay.log 2>&1
echo 'fresh exit 0' >>logs/ninth/FibreAudit-replay.log
for n in geometry bounds scope; do python3 -BS "${n}9.py" >logs/ninth/$n.log; done
python3 -BS render_ninth.py
python3 -BS ninth_check.py
```

The upstream extracts contain the original proof bodies under local namespaces with smaller imports. GLN-LICENSE covers these extracts. Source logs record inclusive line ranges and digests. The remaining four modules are independent proofs. The arithmetic tests use Python's standard library. Table summaries sum each column in order. The scope inventory covers local header imports and records the hash of every file in the closure. Run verify_review.py against the original ZIP for archive integrity.

### Tenth review

Use Bash from gln-review with the sibling GLN checkout pinned above, Python 3.12 with assertions enabled, Pandoc, Lean 4.34.1 and its Lake on PATH. The separate deps tree needs the pinned package sources. Reuse the supplied logs/ninth/scope.csv and logs/headlines.csv. Generate logs/headers.tsv as in Source and statement checks. The following consolidates the incremental dependency builds. Replaying these modules does not require a fresh Circle test.

```bash
set -eu
mkdir -p logs/tenth home/tenth
python3 -BS moments10.py >logs/tenth/Moments-source.log
python3 -BS shift10.py >logs/tenth/Shift-source.log
python3 -BS closure10.py >logs/tenth/Closure-source.log
python3 -BS arclemma10.py >logs/tenth/Arcs-source.log
python3 -BS angle10.py >logs/tenth/Angle-source.log
mapfile -t imports < <(awk '$1=="import" && $2 ~ /^Mathlib\./ {print $2}' Joint.lean Hard.lean Border.lean Cuts.lean home/tenth/{Moments,Closure,Shift,Arcs,Angle}.lean | sort -u)
(cd deps && lake --no-cache build "${imports[@]}" Mathlib.CategoryTheory.Triangulated.Subcategory Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds Mathlib.Topology.EMetricSpace.BoundedVariation Mathlib.MeasureTheory.Measure.Haar.Unique)
export LEAN_PATH="$PWD/home/tenth"
for dir in "$PWD"/deps/.lake/packages/*/.lake/build/lib/lean; do
  export LEAN_PATH="$LEAN_PATH:$dir"
done
: >logs/tenth/originals.log
python3 -BS originals10.py
for mod in Moments Shift Closure Hard Border Joint Degree Cuts Arcs Angle Sharp Actual; do
  src=home/tenth/$mod.lean
  case "$mod" in Border|Joint|Hard|Cuts|Sharp|Degree) src=$mod.lean ;; esac
  lean -o home/tenth/$mod.olean "$src" >logs/tenth/$mod.log 2>&1
  leanchecker --verbose "$mod" >logs/tenth/$mod-replay.log 2>&1
  echo 'regular exit 0' >>logs/tenth/$mod-replay.log
done
leanchecker --verbose --fresh Border >logs/tenth/Border-fresh.log 2>&1
echo "fresh exit 0" >>logs/tenth/Border-fresh.log
python3 -BS models10.py >logs/tenth/hard.log
for n in arcs border certificates cells matching stability scope; do
  python3 -BS "${n}10.py" >logs/tenth/$n.log
done
python3 -BS render_tenth.py
python3 -BS tenth_check.py
```

The generators use pinned upstream excerpts under GLN-LICENSE. The home/tenth directory and compiled objects are regenerated locally. logs/tenth/originals.csv lists complete upstream modules in build order. The other source logs give SHA-256 digests for the excerpts and for each generated module. The checker reads 13 numerical tables and a separate table of explicit matrix certificates. In certificates.csv each list contains space-separated little-endian integers. Bit 2i+j represents the entry in row i, column j of a 2 by 2 binary matrix. The compression minor indices are zero-based. Use verify_review.py on the unmodified ZIP to verify archive integrity.

## Eleventh review

Open GLN-eleventh-review.html for the cumulative findings and this round’s tests. GLN06-issue.md is an unsent clarification draft. The source of the original Selberg definition is attributed in GLN06.lean and the original license is in GLN-LICENSE. To check that example alone, use `lake env lean GLN06.lean` from a Lean 4.34.1 project with the pinned Mathlib imports built and the file in the project root.

Run the following from the audit directory in Bash with the pinned GLN checkout in ../gln. Use Python 3.12 with assertions enabled, Pandoc, Lean 4.34.1 and its Lake on PATH. The separate deps package needs the pinned sources as described above. The consolidated dependency command replaces the incremental dependency builds in the logs. The fresh check can take considerably longer than ordinary replay. The HTML uses the archived logs/headlines.csv.

```bash
set -eu
mkdir -p logs/eleven home/eleven
python3 -BS extract11.py >logs/eleven/extract.log
python3 -BS standalone11.py
mapfile -t imports < <(awk '$1=="import" && $2 ~ /^Mathlib\./ {print $2}' GLN06.lean Batch.lean home/eleven/{OriginalSelberg,Member,EulerCheck,GammaCheck}.lean |sort -u)
(cd deps && lake --no-cache build "${imports[@]}" Mathlib.Algebra.Homology.HomologySequence Mathlib.Algebra.Homology.ShortComplex.ExactFunctor Mathlib.Algebra.Order.Field.Power Mathlib.CategoryTheory.Abelian.Refinements Mathlib.CategoryTheory.Abelian.SerreClass.Basic Mathlib.CategoryTheory.Abelian.SerreClass.Localization Mathlib.CategoryTheory.Abelian.Subcategory Mathlib.CategoryTheory.Limits.Preserves.Shapes.AbelianImages Mathlib.CategoryTheory.Linear.LinearFunctor Mathlib.CategoryTheory.Localization.Linear Mathlib.CategoryTheory.Pi.Basic Mathlib.CategoryTheory.Triangulated.HomologicalFunctor Mathlib.Data.Int.SuccPred Mathlib.MeasureTheory.Measure.Typeclasses.Probability Mathlib.Order.BooleanSubalgebra Mathlib.Tactic.LinearCombination)
export LEAN_PATH="$PWD/home/eleven"
for dir in "$PWD"/deps/.lake/packages/*/.lake/build/lib/lean; do
  export LEAN_PATH="$LEAN_PATH:$dir"
done
python3 -BS category11.py
for mod in OriginalSelberg Padding Normalization Member EulerCheck GammaCheck Parity Guards GLN06 Batch; do
  src="$mod.lean"
  case "$mod" in
    OriginalSelberg|Member|EulerCheck|GammaCheck) src="home/eleven/$mod.lean" ;;
  esac
  lean -j4 -DautoImplicit=false -o "home/eleven/$mod.olean" "$src" >"logs/eleven/$mod.log" 2>&1
  leanchecker --verbose "$mod" >"logs/eleven/$mod-replay.log" 2>&1
  echo 'regular exit 0' >>"logs/eleven/$mod-replay.log"
done
leanchecker --verbose --fresh Padding >logs/eleven/Padding-fresh.log 2>&1
echo 'fresh exit 0' >>logs/eleven/Padding-fresh.log
cat logs/eleven/Padding-fresh.log
python3 -BS controls11.py >logs/eleven/controls.log
python3 -BS render_eleventh.py
python3 -BS eleven_check.py
```

## Twelfth review

Open GLN-twelfth-review.html locally in a browser to use the offline matrix-unit explorer. The article also works with scripting disabled. TwelfthReview.md contains the static text. ContinuousCut.lean and Refined.lean import the original GenericCuts module. Tower12.lean imports the original DepthLimit module. Package12.lean and Matching12.lean deliberately make external results parameters. Read them as separate modules because the extracted declarations share original names. Curve12.lean only needs the listed Mathlib imports. The GLN sources are licensed as stated in GLN-LICENSE.

Use Bash from the audit directory with Python 3.12, Pandoc, Node, Lean 4.34.1 and its Lake on PATH. The pinned sibling checkout is ../gln. Set up the separate deps package tree as described above. Keep Python assertions enabled. The original replay scripts use two worker threads and write compiled modules exclusively under home/twelve. The two build commands below can be combined using the import list produced by cuts12.py. Run each command in the displayed order.

```bash
set -eu
mkdir -p home/twelve logs/twelve
imports=$(python3 -BS originals12.py --imports)
(cd deps && lake --no-cache build $imports) >logs/twelve/build.log 2>&1
export LEAN_PATH="$PWD/home/twelve"
for dir in "$PWD"/deps/.lake/packages/*/.lake/build/lib/lean; do
  export LEAN_PATH="$LEAN_PATH:$dir"
done
python3 -BS originals12.py >logs/twelve/originals.log
imports=$(python3 -BS cuts12.py --imports)
(cd deps && lake --no-cache build $imports) >logs/twelve/cutsbuild.log 2>&1
python3 -BS cuts12.py
python3 -BS matching12.py >logs/twelve/extract.log
python3 -BS package12.py >logs/twelve/package-src.log
for mod in Matching12 Package12 Tower12 Curve12 Refined ContinuousCut; do
  lean -j3 -DautoImplicit=false -o "home/twelve/$mod.olean" "$mod.lean" >"logs/twelve/$mod.log" 2>&1
  leanchecker --verbose "$mod" >"logs/twelve/$mod-replay.log" 2>&1
  echo 'regular exit 0' >>"logs/twelve/$mod-replay.log"
done
python3 -BS jets12.py >logs/twelve/jets.log
python3 -BS patterns12.py >logs/twelve/patterns.log
python3 -BS covers12.py
python3 -BS certify12.py >logs/twelve/certify.log
python3 -BS render_twelfth.py
python3 -BS twelfth_check.py
```

The first search logs show nine candidate gaps. The amplified covers close seven. The two remaining patterns use parallel lines in certify12.py. Use logs/twelve/certificates.csv for the final results. Masks are row-major, least significant bit first. A set bit identifies a missing matrix unit. To index the amplification copies, assign each occurrence of a block to its next unused copy in the displayed group order. Each record covers the orbit under independent row and column permutations. The values in the threshold column give the normalized residual rank per copy. Divide the threshold by the square of the size to get the boundary for epsilon. The HTML appendix reuses logs/headlines.csv.

## Thirteenth review

Open GLN-thirteenth-review.html locally or read ThirteenthReview.md. Use the twelfth review setup above through the Lean replay loop, with the same pinned sibling sources, working directory and package builds. Start with a new home/thirteen directory. The focused build in hard13.py reuses previously verified files on a retry. After changing a dependency, use a fresh build directory. No compiled dependencies are included in the ZIP.

The original GLN source is covered by GLN-LICENSE. Read variants separately because several redeclare the same names. Linear13.lean imports Hall13.lean. Better13.lean imports Roof13.lean. The two endpoint proofs differ only in import and constants. See the generated declarations for parameter types, especially LocalActions, PermInput and Rescale. The source hash tables record original source line counts. To verify the checked hard-field bodies thirteenth_check.py needs the locally generated home/thirteen tree. For archive integrity alone, use SHA256SUMS.

```bash
set -eu
mkdir -p home/thirteen/GaussianModel logs/thirteen
cp -Rn home/twelve/GaussianModel/. home/thirteen/GaussianModel/
imports="Mathlib.Analysis.Subadditive Mathlib.Algebra.Order.AbsoluteValue.Basic Mathlib.Algebra.MonoidAlgebra.Basic Mathlib.Analysis.SpecialFunctions.Log.Basic Mathlib.LinearAlgebra.Matrix.Rank Mathlib.Data.Matrix.Block Mathlib.LinearAlgebra.Matrix.Block Mathlib.LinearAlgebra.Matrix.Kronecker Mathlib.LinearAlgebra.Finsupp.LinearCombination Mathlib.Algebra.TrivSqZeroExt.Basic Mathlib.Analysis.Convex.Basic Mathlib.Algebra.BigOperators.Field Mathlib.Algebra.Polynomial.Roots Mathlib.Algebra.MvPolynomial.Eval Mathlib.Tactic.FieldSimp Mathlib.Tactic.LinearCombination Mathlib.Tactic.FinCases Mathlib.Tactic.GCongr Mathlib.Tactic.Positivity Mathlib.Tactic.Linarith Mathlib.Tactic.Abel Mathlib.Tactic.Ring Mathlib.Data.Matrix.ColumnRowPartitioned Mathlib.Analysis.SpecialFunctions.Integrals.Basic Mathlib.Analysis.SpecialFunctions.Pow.Real Mathlib.Combinatorics.Hall.Finite Mathlib.Logic.Equiv.Fintype"
imports="$imports $(awk '/^import Mathlib\./{print $2}' Grid13.lean Actions13.lean Roof13.lean)"
(cd deps && lake --no-cache build $imports) >logs/thirteen/build.log 2>&1
export LEAN_PATH="$PWD/home/thirteen:$PWD/home/twelve"
for dir in "$PWD"/deps/.lake/packages/*/.lake/build/lib/lean; do
  export LEAN_PATH="$LEAN_PATH:$dir"
done
python3 -BS originals13.py
python3 -BS hard13.py
for mod in Grid13 Actions13 Ranks13 Corner13 Hall13 Linear13 Witness13 Roof13 Endpoint13 Better13; do
  if test -f "${mod,,}.py"; then
    python3 -BS "${mod,,}.py" >"logs/thirteen/$mod-src.log"
  fi
  lean -j3 -DautoImplicit=false -o "home/thirteen/$mod.olean" "$mod.lean" >"logs/thirteen/$mod.log" 2>&1
  leanchecker --verbose "$mod" >"logs/thirteen/$mod-replay.log" 2>&1
  echo 'regular exit 0' >>"logs/thirteen/$mod-replay.log"
done
python3 -BS stress13.py >logs/thirteen/stress.log
python3 -BS render_thirteenth.py
python3 -BS thirteenth_check.py
```
