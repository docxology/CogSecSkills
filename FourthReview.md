# GLN · Riemann hypothesis and Maass forms

Fourth review · 30 December 2026 · [GLN 9924a353b78b](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) · Lean 4.34.1 · [CogSecSkills c4819775](https://github.com/docxology/CogSecSkills/tree/c4819775ed132d810701e2b60c5d38d9a8c9eff3)

## Verdict

**No new major or critical error was established.** The main new finding is a minor domain issue in the raw Maass eigenform predicate at level zero. The relevant headline requires positive level. The earlier major issue GLN-01 still concerns reproducibility when building from source. No evidence here establishes a false headline theorem.

The source revision and the installed audit skills match their respective remote heads. I used Claim-Evidence Audit, Logical Coherence Review and Reproducibility Assessment. The checks below test exact claims, their prerequisites and plausible failures. This is a partial independent review. The complete project, comparator and Riemann hypothesis proof were not replayed locally. The MIT export index returned HTTP 403 on this pass.

| Question | Evidence | Assessment |
|:--|:--|:--|
| Does the ordinary RH component target Mathlib’s proposition? | Pinned definition, namespace, proof term and import chain | Yes, high confidence at source level. |
| Could the external extraction have substituted different local modules? | All 2,016 shared module blob IDs, Lake manifest and toolchain matched. | No source mismatch detected. Verifier execution remains external. |
| Is a reported proof reference impossible under the imports? | Checked 234 edges with both endpoints in the published subset. | All reachable. Actual kernel edges require fresh extraction. |
| Is the local Hecke normalization off by a factor or character? | Integer multiplicities, prime character checks, Lean exponent identities | No discrepancy in the tested formulas. |
| Is the unrestricted eigenform predicate meaningful at level zero? | Explicit counterexample and six isolated Lean checks covering arithmetic and guards | The predicate degenerates. Named downstream results exclude this input. |

## GLN-05 · Level zero admits arbitrary coefficients

**Minor.** In [C18060–18070](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L18060-L18070), take N = 0, the trivial Dirichlet character, f identically one and eigenvalue μ = 0. Then every sequence a satisfies the raw `FiniteCoverTheory.Statement.IsMaassEigenform` predicate.

1. The constant function is smooth and nonzero, its Laplacian is zero and the growth bound holds with exponent zero.
2. [Mathlib’s Γ₀ definition](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/NumberTheory/ModularForms/CongruenceSubgroups.lean#L79-L97) makes the lower-left entry zero over ℤ at level zero. Determinant one makes the lower-right entry a unit. The trivial character on that entry is one.
3. The cusp integral runs from zero to zero. It vanishes regardless of f. Every prime divides zero, so there is no prime at which the Hecke equation is required.

The equivalence at [C24951](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24951) could not hold unconditionally on that input. Its right side requires positive level via [C20500–20504](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L20500-L20504). The actual result [C25007–25014](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L25007-L25014) supplies the equivalence only for N > 0. [C24896–24898](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24896-L24898) separately requires N > 0. At positive level the away-from-level predicate still leaves coefficients at composite indices and level primes free. The full eigenvalue assertion explicitly assumes equations at every positive index. This distinction matters when reusing a coefficient sequence.

**Suggested clarification.** Document the domain and the set of constrained indices next to the raw predicate. A positive-level wrapper would make incorrect reuse harder. The shipped Lean file proves the elementary determinant and guard implications in isolation. The smoothness, integration and character arguments above are manual.

## Exact Hecke calculations

I checked the operator in [C24892–24894](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24892-L24894) against the prime relation [C24954–24955](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24954-L24955) and the divisor weights in [C24960–24966](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24960-L24966). The test compares the actions on arbitrary period-one functions before choosing a cusp form. Period one follows from the integer translation in Γ₀(N) with lower-right entry one.

Write m = ad and n = ce. After multiplying the composite by √(mn), an outer translation b modulo d and inner translation t modulo e give

`χ(ac) f((ac z + cb + dt)/(de))`.

For a fixed u = ac, the residue v = cb + dt modulo de occurs g times if g divides v, and zero times otherwise, where g = gcd(c,d). Indeed cb ≡ v modulo d has g solutions when solvable. Each such b determines t uniquely modulo e. For a prime with valuations M,N,U,A on m,n,u,a, the possible A range from max(0,U−N) to min(M,U). The valuation of g is min(M,U)−A. It runs once over 0 through min(M,N,U,M+N−U). This is the bijection proved by `Fourth.forward` and `Fourth.backward`, with U ≤ M+N. It is exactly the divisor condition for the scaled term of index mn/g².

| Test | Result |
|:--|:--|
| All ordered pairs 1 ≤ m,n ≤ 48 | 2,304 matched, representing 3,724,900 composed terms |
| Prime outer index | 720 matched |
| Quartic character modulo 5 and its lift to level 20 | 1,440 matched, including 42 repeated ramified cases |
| Remove the divisor scaling | 881 discrepancies |
| Drop the character from the prime correction | 136 discrepancies |

For m = n = 2, the key (2,0) has multiplicity three. One copy comes from the index-four operator and two from restoring the normalization of the index-one correction. The counts overlap. The tests verify the operator algebra and do not establish the existence or algebraicity of a Maass eigenform.

## Which Riemann hypothesis is proved?

[C37634–37637](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37634-L37637) ends with `_root_.RiemannHypothesis`. [Main.lean L132–137](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L132-L137) supplies `GaussianFoundations.Main.riemann` at that position. Its [statement and proof](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/RiemannHypothesisAndCodes.lean#L9) refer to the [pinned Mathlib definition](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185-L186). The statement excludes the negative even integers and s = 1. It requires real part one half for every remaining zeta zero. The other conjuncts’ local-data guards do not govern this last conjunct.

### Source correspondence

I used [Dmitrii Fedorov’s published dependency statistics](https://github.com/dmitrii-f-q27/gln-rh-kernel-slice/blob/85545cf1159427508ee779dd97caa937cacfbdc6/rh-slice/rh_slice_stats.json) as a secondary source and independently recomputed import reachability and file sizes. The [Gaussian-core extraction](https://github.com/ghgit/gln-gaussian-core/tree/c08d50770c65ccfd1e2f41aa15e6dbf7f62e0604151fbf16cb34ebdf7bd164c1) supplied the comparison manifest.

| Set | Files | Lines |
|:--|--:|--:|
| Local imports of the RH entry point, including itself | 649 | 89,110 |
| Local imports of its assembly module, including itself | 586 | 82,180 |
| Externally reported kernel module list, measured locally | 533 | 74,861 |

All 533 reported modules are among the 649. Only the entry point lies outside the assembly set. The list of 54 assembly modules omitted by the external extraction matched exactly. All 115 supplied source-line signatures among 167 displayed nodes matched after space normalization. The other 52 had no source-line anchor. All 234 reported value references between displayed nodes are consistent with import reachability. An additional 3,150 list entries point outside this subset. I did not independently reconstruct those edges or the kernel list.

All 2,016 shared Lean files in the separate extraction matched locally recomputed Git SHA-256 blob IDs, including all 649 entry-point modules. The Lake manifest and toolchain matched too. This establishes file correspondence. Build settings, wrapper theorems and the execution of remote checkers are separate questions.

### Following the mathematical hypotheses

The route through [RiemannHypothesis.lean L14–18](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Assembly/RiemannHypothesis.lean#L14-L18) depends on several instances. I traced the eight entries at distance two that lacked external line references to candidate source declarations. They include the two instances at lines 14–16 of that assembly file, [Main.lean L85](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/RiemannRoch/Main.lean#L85), the two stages in [Main.lean L144–152](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/ChargedBits/Main.lean#L144-L152), [Main.lean L8](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Limit/Main.lean#L8), [Zeta.lean L33](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Zeta.lean#L33) and [Basic.lean L186](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/LFunctions/Basic.lean#L186). These are source identifications, subject to elaboration.

- [Main.lean L46–49](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Theta/Main.lean#L46-L49) uses the code construction. [Main.lean L11–15](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Orbits/Main.lean#L11-L15) supplies the inequality through curves and graphs. The number-field prime facts are supplied at [Equidistribution.lean L135–144](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Equidistribution.lean#L135-L144).
- [Defs.lean L12–15](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Defs.lean#L12-L15) requires a nonzero nonnegative test function for every character and tolerance, and a bound eventually in position. [WeilInequality.lean L29–48](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/WeilInequality.lean#L29-L48) absorbs the finite initial interval into a larger constant. Lines 129–135 select a test function **after** the candidate complex point is fixed. Positivity of its Mellin transform at that point suffices. A universal zero-free transform is unnecessary.
- The residue at [Poles.lean L71–83](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Poles.lean#L71-L83) is defined by choice. The next theorem supplies a witness. The residue is then identified by uniqueness on the required half-plane. The positivity assumption in [Landau.lean L80–96](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Landau.lean#L80-L96) applies to the untwisted slack before the bounded character is introduced.
- [Main.lean L16–18](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Main.lean#L16-L18) uses the real-axis result for ℚ, then the trivial character. [Zeta.lean L33–50](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Zeta.lean#L33-L50) derives the upper bound on the real part and reflects across 1−s. The proof handles s = 0 and the zeros due to the gamma factor separately. This is a trace of the argument, not an independent proof of the geometric bound.

## Analytic controls

**Mass normalization.** The step in [WeilInequality.lean L18–40](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Theta/WeilInequality.lean#L18-L40) integrates a weighted correlation. Translation invariance and multiplicativity give the product of the ordinary mass and the exponentially weighted mass. The equality of those two masses is explicitly required at [Code.lean L44–45](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Defs/Code.lean#L44-L45). Thus the square in the next bound is justified. A discrete test on the integers with weight 2ˣ checked 231 exactly balanced rational inputs. Omitting the inner weight failed on 228. Changing the balance broke the square identity in all 231. This tests the algebra, with counting measure replacing the actual group measure.

**Real-axis argument.** In [Zeta.lean L53–83](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Hecke/Zeta.lean#L53-L83), integrating over the first N intervals (log(2j+1), log(2j+2)] and multiplying by s gives the first 2N terms of the alternating Dirichlet series. For real s > 0 every pair is positive. For complex s with real part σ > 0, the absolute error from omitting all later intervals is at most |s| (2N+1)^(−σ) / σ, by comparison with the entire remaining half-line. The series agrees with (1−2^(1−s))ζ(s) first for σ > 1 and then by continuation. At 1 use the removable value log 2. For real 1/2 < s < 1 the prefactor is strictly negative, so the zeta value cannot vanish.

Using 60 decimal digits and N = 1,024, all 55 comparisons with the independent zeta evaluation fell within that bound. The maximum ratio of observed difference to bound was 0.501 rounded up. This includes real and nonreal points on both sides of σ = 1. The bound is analytic. The numerical calculations use finite precision.

## A boundary case for the planar crossing claim

The seed premise [enters the cube construction](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Cube/Main.lean#L8-L10) and has a [separate proof](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/PlanarCrossing/Main.lean#L17-L20). The quantifier in [Defs.lean L20–39](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/PlanarCrossing/Defs.lean#L20-L39) matters. `Claim` negates a construction that must succeed for every δ > 0 and every precision parameter C for all sufficiently large k.

For δ = θ = 1/2, an exact construction is possible. Split a label into two blocks of floor(k/2) bits and a possible remaining bit. Route each block of the first label to the opposite corner along a different two-edge path. Do the same for the second label. Each side carries two blocks. Use the two diagonal indices for any remaining bits. Each side has at most 2ᵏ states and each diagonal at most two, meeting the bound for k ≥ 2. Every matching pair of opposite labels determines one assignment. All other labels give zero. The singleton family containing this crossing array therefore suffices at this tolerance, at arbitrary precision.

The script checked all 69,888 label tuples at k = 2, 3, 4. Removing one equality caused 848 wrong entries. This example cannot be extended to arbitrarily small δ by the same routing, since the two side capacity exponents add to 1+2δ while the construction requires about 2. It illustrates why one successful tolerance is insufficient to refute `Claim`. I did not verify the complete planar crossing impossibility argument.

## Publication and evidence

The [build report](GitHub-issue.md) includes a reproducer for GLN-01.

The archive includes all three preceding reports. `HeckeGuards.lean` gives six independent arithmetic and logical checks. The minimal version compiled and passed regular and fresh replay. Its reported axioms are within the three permitted by GLN. It does not import the GLN proofs. `maass.py`, `analytic.py`, `crossing.py` and `rh_sources.py` implement the experiments. See `README.md` for reproduction and `logs/fourth` for data. The remaining high-value check is a fresh kernel extraction and replay of the full mathematical dependency chain on a machine with the published build prerequisites.
