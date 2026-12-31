# GLN · Build validation and further mathematical checks

30 December 2026 · [constantterm/gln 9924a353b78b](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) · [CogSecSkills c4819775](https://github.com/docxology/CogSecSkills/tree/c4819775ed132d810701e2b60c5d38d9a8c9eff3) · Third review

## Verdict

**GLN-01 remains a major reproducibility issue for a source build.** The dependency step succeeded while the very next compilation failed on a missing object. The measured impact is narrower than the number of import paths suggests. I found no new major mathematical defect or critical issue. The earlier documentation and helper findings remain below the submission threshold.

The current GLN HEAD matched the earlier review. I used Claim-Evidence Audit, Reproducibility Assessment and Logical Coherence Review. The tests below separate direct failures, controls and mathematical interpretation. The earlier full local build stopped during Mathlib. These additional checks do not supply a complete comparator run or a local proof of the 29 headline results.

## GLN-01 · Reproduction and severity

On Lean 4.34.1 and Mathlib `d13f23b723b8`, I confirmed that the Circle source was present and its compiled object absent. The real GLN target failed again. I also tested an isolated copy of the original Lake configuration, pinned packages and two unmodified GLN files.

| Step | Observed result |
|:--|:--|
| `lake --no-cache build +ForMathlib.CircleGroupPreliminaries:deps` | Exit 0, three jobs |
| `lake --no-cache build +ForMathlib.CircleGroupPreliminaries:olean` | Exit 1, missing `Circle.olean` at [CircleGroupPreliminaries.lean L6](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ForMathlib/CircleGroupPreliminaries.lean#L6) |
| Repeat the dependency check with `--no-build` | Exit 0, all targets reported up to date |
| Replace the shim invocation with a public header import in the isolated copy and repeat the check | Exit 3, missing Mathlib prerequisites recognized |
| Allow that dependency build to proceed for 40 seconds | Lake compiled Mathlib prerequisites until timeout, exit 124 |

The custom command at [Preliminaries.lean L10–19](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ForMathlib/Preliminaries.lean#L10-L19) loads Circle during elaboration. The original Lake setup lists only `ForMathlib.Preliminaries` in `importArts`. I reproduced the earlier controlled incremental failure as well. All 11 expected exit codes matched. The kernel rejected the stale fixture proof. I have no evidence that a stale GLN theorem was accepted.

**Reachability.** I traversed the reverse import graph for all 129,497 source files. The affected path reaches `Top5`, `Top6` and `Top8` in 9, 14 and 10 edges respectively. These are the default targets for `Results.Main`, `Results.Definitions` and `Results.All`. Among the 1,811 modules including the shim, **1,809 also reach the Mathlib umbrella**. It [imports Circle directly](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib.lean#L5620). Only the shim and [CircleLemmas.lean L3–5](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ForMathlib/CircleLemmas.lean#L3-L5) lack that alternate route. The alternate path can mask the omission if Circle builds first. It supplies no ordering guarantee for the shim. The counts describe imports, not failed modules or invalid proofs.

**Recommendation.** Use an ordinary import on this toolchain. Validate the empty-cache build, then change a controlled dependency and confirm that downstream artifacts rebuild. The observed scheduling change is high-confidence evidence. Whether the entire patched project builds successfully remains open.

The [build report](GitHub-issue.md) includes a reproducer for GLN-01.

## Comparator and witness checks

I reconstructed qualified names by tracking nested namespaces, section boundaries and dotted end commands. All **516 distinct placeholder names** (419 theorems, 10 lemmas, 87 instances) occur in the comparator’s 3,858 distinct configured targets. The scopes closed and the permitted axiom list is exactly `propext`, `Quot.sound` and `Classical.choice`. This check resolves source-name coverage only. It does not prove equality of elaborated declarations. See `logs/third/targets.csv`.

The separate inventory found 55 definitions containing `Classical.epsilon`. The inventory is a review queue. I checked several candidates for vacuous assertions.

- **Haar measures.** [C81–85](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L81-L85) cannot normalize an empty set to mass one. The uses at [C199](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L199), [C930](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L930) and [C948](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L948) normalize integral balls or the whole compact group. The empty-set objection misses those inputs.
- **Weil degree.** [C1123–1131](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L1123-L1131) permits arbitrary group elements. [C2350–2355](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L2350-L2355) identifies the Weil subgroup with existence of a degree and specifies the value when it exists. This addresses on-subgroup applications. A degree outside that domain needs separate justification.
- **Local roots and exponents.** [C19793–19799](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L19793-L19799) uses choices. [C19801–19811](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L19801-L19811) includes nonempty components, factor and epsilon equivalences, and a characterization of the exponents. [C19848–19850](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L19848-L19850) supplies the invariant clause. For the constructions from roots, [C19880–19884](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L19880-L19884) and [C19904–19906](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L19904-L19906) give explicit Satake properties under their stated hypotheses.
- **Frames.** [C28257–28265](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L28257-L28265) chooses a frame at a minimum exponent. The `Small` condition at [C28292–28298](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L28292-L28298) gives eventual existence for a common exponent. The [proof of frames](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Frames.lean#L254-L260) uses this to obtain the eventual property. It does not guarantee a frame at every exceptional index.
- **Height.** The possibility of identically zero height in [issue 238](https://github.com/constantterm/gln/issues/238) remains unresolved here. Simply setting it to zero preserves several elementary bounds but still requires equality with extended height at [C29249–29250](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L29249-L29250). A proof would have to handle that embedding and the rest of [C37222–37223](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37222-L37223). I found no basis to report a contradiction.

## Three proposed mathematical failures

### Smooth proper versus projective

[Issue 235](https://github.com/constantterm/gln/issues/235) correctly distinguishes the projective condition at [C9620–9621](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L9620-L9621) from smoothness and properness at [C26086](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L26086). The full headline has a second route. [C37692–37697](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37692-L37697) includes `Complete.Result`, which includes `Twists` at [C26884–26885](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L26884-L26885). That clause quantifies over **every** morphism satisfying `IsSmoothProper d f` and every integral twist [C26858–26863](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L26858-L26863).

Set the twist to zero. The Tate character is one by [C21827–21828](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L21827-L21828) and [C24171](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24171). Thus [C26828–26829](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L26828-L26829) specializes to ordinary cohomology. The conclusion supplies `Field.IsLFunction`, including isobaric automorphy [C24241–24245](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24241-L24245), and `Field.IsGaloisSide` for the corresponding representations [C24258–24264](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24258-L24264). The isobaric predicate unfolds through [C23577](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L23577) to [C8833–8834](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8833-L8834). The local-data existence clause is in [C8289](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8289) and [C37621](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37621). This defeats the specific objection that the headline reaches only projective varieties for automorphy. The degree d must be uniform. I did not derive every assertion of the separate projective clause for all proper schemes.

### Reversing local factors

The standalone rank guard at [C8225–8230](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8225-L8230) says nothing when the second rank is larger. For two positive ranks, apply [C8251–8252](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8251-L8252) in decreasing order. In [C8081–8083](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8081-L8083) the flipped bilinear map sends (b,a) to t(a,b). Its image is the same, its monodromy summands commute and the Weil action agrees. Transport across n × m = m × n keeps the same output and dual, hence the same factor expressions at [C8115–8120](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8115-L8120). The central character exists by [C27568–27571](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L27568-L27571) and [C37625](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37625). Measures and degree −1 elements are supplied at [C8268–8271](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8268-L8271) and [C8289](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8289). The separate JPSS formulation [C979–981](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L979-L981) explicitly orders the two inputs, with existence at [C1599–1601](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L1599-L1601).

`Bridge.lean` proves the flip identities and the dependent rank-order implication, assuming the stated symmetry of the admissible inputs. Bilinearity of the flip and identification with the original GLN objects are manual steps. This analysis establishes the active ordered branch for eligible inputs. It does not assert that both raw orderings impose independent functional equations.

### Can the completed function be identically zero?

[C24158–24162](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24158-L24162) in isolation does not establish all the desired analytic properties. Under [C24241–24245](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24241-L24245), the `finite` field of [C24175–24180](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24175-L24180) gives the same Euler product a nonzero value on Re(s) > 1, since f is nonzero there and s − 1 is nonzero. In [C9833–9836](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L9833-L9836) the expression for the completed function would be zero at any point in that half-plane where its shifted value vanishes. Uniqueness of `HasProd` rules this out. `Bridge.lean` verifies the abstract implication assuming product uniqueness, the nonzero value and preservation of zero in the right-hand expression. This argument uses the full conjunction.

## Exact tensor and Asai tests

I tested [C19907–19913](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L19907-L19913) using integer diagonal data. I computed traces by following individual tensor basis vectors through the weighted permutation, independently of the gcd formula. The 232 profiles include all partitions of degrees 1 through 6, ranks 0 through 3, all-one and seeded signed inputs. Powers range from 0 through 12.

| Test | Comparisons | Disagreements |
|:--|--:|--:|
| Tensor induction | 3,016 | 0 |
| Quadratic split | 1,573 | 0 |
| Inert weighted swap with both signs | 3,146 | 0 |
| Ramified symmetric and alternating multisets | 242 | 0 |
| Ramified traces via the projector (1 ± swap)/2 | 3,146 | 0 |
| **Total** | **11,123** | **0** |

For the quadratic tests I used all tuples of lengths 0 through 4 from {−2,1,2}, retaining multiplicities. Removing the gcd correction caused 585 discrepancies, reversing the inert sign caused 1,338 and dropping repeated ramified roots caused 215. These counts concern algebraic identities and include related cases. They cannot establish the existence of a global automorphic lift.

## Evidence and reproduction

The archive includes both preceding reports, all scripts, the public issue draft and recorded results. Follow `README.md` for setup. The third review uses `qualified.py`, `impact.py`, `tensor.py`, `Bridge.lean`, `dependency-test.sh` and `recheck.sh`. Source references are pinned. The graph and namespace checks are static. The new Lean checks are isolated implications.
