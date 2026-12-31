# GLN • Which zeros belong to the L-function?

Eleventh review of [constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) at `9924a353b78b2920c20fdf585ae0e302d6206451` · Lean 4.34.1 · Mathlib `d13f23b723b8` · CogSecSkills `c4819775ed13`.

## Verdict

**One new analytical definition issue. No new major or critical theorem error was established.** GLN’s Selberg-class test can answer differently for two presentations of the very same L-function. The first witness is the constant function one. The same construction applies to every record that passes the test. The formal result is precise enough to identify the extra condition that changes the answer.

| Candidate | Judgment | Reason |
|---|---|---|
| GLN-06 · Selberg RH depends on a freely chosen exponent | Minor in this repository, high confidence | Reproduced in Lean. The downstream membership theorem selects a normalized witness. |
| Arbitrary pole-clearing powers at odd weight | Reuse caveat | The analytic helper alone cannot recover multiplicity. The application specifies a constituent count. |
| Two different gamma decompositions | Excluded boundary | The collision requires a value ruled out by the strict Hodge inequality. |
| Euler factors with a common zero | Correctly qualified | Equality of meromorphic orders permits a pointwise discrepancy. GLN restricts where it requires pointwise equality. |
| Vanishing rank may fail to imply equality | Original quotient proofs passed replay | The quotient is the essential hypothesis. |

The earlier major finding GLN-01 concerns a clean build dependency for Circle. I did not repeat that test. No issue, fork or pull request was published in this pass.

## GLN-06 · Same Dirichlet series, opposite answers

The definitions in [SelbergClassDefs L18–40](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/LFunctions/Growth/SelbergClassDefs.lean#L18-L40) and [Challenge L23753–23778](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L23753-L23778) agree modulo whitespace. A record stores coefficients, an exponent m and an entire function E satisfying

`E(s) = (s − 1)ᵐ L(s)` for Re(s) > 1.

There is no minimality requirement on m. The functional equation uses E(s)/(s−1)ᵐ only on the open critical strip. Its reflected argument stays in that strip. The zero test instead examines E itself everywhere. It permits only real part 1/2 or a specified gamma exception.

### Smallest witness

Take a(1) = 1, all other coefficients zero, Euler logarithm zero, Q = 1, ω = 1 and the empty gamma multiset. The Dirichlet series converges everywhere to 1. Both records satisfy all of GLN’s fields, including growth, the Euler logarithm and the functional equation.

| Exponent | Stored entire function | Underlying series | GLN’s RH predicate |
|---|---|---|---|
| 0 | 1 | 1 | True |
| 1 | s − 1 | 1 | False at s = 1 |

No singular division is needed to distinguish the records. The false answer follows by evaluating the polynomial s−1 at one. Both presentations have identical coefficients, conductor, degree, gamma data and root number. `Pole.different` checks the two records directly.

### General proof and exact repair

For **any** Selberg record F, `Pole.pad` keeps the other data fixed and sends (m,E) to (m+1,(s−1)E). It proves the entire growth bound again. For x = |s| and ρ > 0, one can absorb the extra factor using `x + 1 ≤ exp(x)` and `x + x^ρ ≤ 3 + x^(ρ+2)`. On the open strip, cancellation works both at s and at 1−conj(s).

`Pole.regular` proves that every passing record must satisfy E(1) ≠ 0. A gamma exception at one would require λ + μ = −n with λ > 0, Re μ ≥ 0 and n ≥ 0, impossible by real parts. Consequently `Pole.pad_fails` applies even to positive-degree records.

Let F and G have equal series on Re(s) > 1. If mG = mF + n, then the identity theorem gives `EG(s) = (s−1)ⁿ EF(s)` on the whole plane. The proof uses an open neighbourhood of 2. It does not extend a quotient through its singularities. Three consequences were checked in Lean.

1. If both cleared values at one are nonzero, the exponents and entire functions are equal.
2. With equal gamma multisets, if F passes, G passes **exactly when** mG = mF.
3. Define a series-level test to mean that *some* record with the same series and gamma data passes. This is invariant under the stated equivalence. The original test is equivalent to that test **and** E(1) ≠ 0 for the supplied record.

The last two statements distinguish representation dependence from disagreement about genuine zeros. For an interface intended to certify exact pole clearing, document that condition and expose a normalized wrapper. For an interface about the underlying series, `Pole.intrinsic` and `Pole.characterize` give a verified alternative. This alternative holds the gamma data fixed. It makes no claim that arbitrary gamma presentations are equivalent.

### Does the problem propagate?

I traced both the creation and use of the Selberg witness.

| Step | What was checked |
|---|---|
| [FunctionalEquationSteps L11–26](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/LFunctions/Growth/FunctionalEquationSteps.lean#L11-L26) | The input includes a completion Λ, an identity linking it to f, and a critical-line restriction on the zeros of Λ. This is a conditional transfer of information. |
| [VerticalStrips L195–202](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/LFunctions/Growth/VerticalStrips.lean#L195-L202) | For positive real part the inverse gamma product can be removed. At s = 1 the resulting identity forces Λ(1) = 0 if f(1) = 0. The zero-line premise rules that out. `Guards.withoutExtraZero` verifies this independently of the membership theorem. |
| [SelbergClassMembership L24–105](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/LFunctions/Growth/SelbergClassMembership.lean#L24-L105) | GLN constructs F with F.m = m and F.entire = f. The final split sends each zero to a completed zero or a gamma exception. I replayed the original proof, including the conductor calculation. |
| [SelbergDirichletSeries L123–143](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/LFunctions/Growth/SelbergDirichletSeries.lean#L123-L143) and [SelbergStatement L17–22](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/LFunctions/Growth/SelbergStatement.lean#L17-L22) | Membership is existential for a prescribed pole multiset. The calling proof supplies the completed zero restriction and returns the chosen witness. |
| [LocalFactors L114–125](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/NumberFields/HasseWeilTransport/LocalFactors.lean#L114-L125) and [Challenge L24175–24181](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24175-L24181) | The transport proof retains the witness, exponent equality and RH proof. It does not assert that every record with the same coefficients passes. |

The last two rows were traced in source. I did not replay the full automorphic construction of the completion. The separate Mathlib proposition `_root_.RiemannHypothesis` appears in [Challenge L37634–37637](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37634-L37637). This counterexample is about a different predicate. It gives no off-line zero of the Riemann zeta function.

**Why minor?** Testing the stored entire function is a coherent reading of the literal formula. The problem arises when reading the predicate as a property of the represented series alone. No false application of that stronger interpretation was found. A universal use without the normalization would change the severity.

## What the partial L-function remembers

[IntermediateStatements L82–104](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/IntermediateStatements.lean#L82-L104) specifies a function F, weight W and exponent m. The Euler product agrees with `F(s)/(s−⌊W/2⌋−1)ᵐ` for Re(s) > W/2 + 1. On Re(s) > W/2 the numerator must be holomorphic, with zeros on the central line and a logarithmic bound on the sum of their orders in each window.

**Odd weights admit arbitrary padding in this helper.** Let W = 2k+1. Take every factor to be one and put `F(s) = (s−(k+1))ᵐ`. For every k and m, every index type and every omitted set, `Parity.oddAll` proves all the conditions. The only possible zero is precisely central. Its order is m by `Parity.at_center`. A finite set of ordinates contains zero at most once, so the bound holds with constant m/log(2). For W = 2k and m > 0, `Parity.even_reject` proves that the same example fails. The proposed zero lies half a unit to the right of the line.

This distinction matters when interpreting m as a pole order. The application in [Statement L159–184](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/Statement.lean#L159-L184) supplies m from a count of constituents. It also requires nonvanishing at the cleared point for even W and a count of zero for the relevant constituents on pure odd pieces. A mixed object of maximum weight 2k+1 can have a weight 2k Tate contribution at the center. Cancellation by another constituent is possible there. Reading an exact pole order from the helper alone would be unjustified.

The product construction in [EulerProducts L81–99](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/EulerProducts.lean#L81-L99) and [EulerProducts L171–196](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/EulerProducts.lean#L171-L196) retains contributions with w = 2⌊W/2⌋. To check this directly, a nonzero m is allowed only at even w and the point w/2+1 lies inside the open half-plane just when w > W−2. Their intersection for w ≤ W gives precisely the retained weight. In 1,717 allowed cases with 0 ≤ w ≤ W ≤ 32 and 0 ≤ m ≤ 4 the rules agreed. Keeping only w = W would lose 64 cases. I found no such loss in GLN.

## Two limits of uniqueness

### Archimedean shifts

[Statement L186–220](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/Statement.lean#L186-L220) uses real shifts 0 and 1 with multiplicities a and b. Each h in H supplies a pair (w/2−h, w/2−h+1). At w = 2k, allowing h = k would give exactly (0,1). One such pair and two real shifts yield the same multiset **and the same gamma function at every complex argument**, by `Guards.shiftCollision` and `Guards.gammaCollision`. The strict condition 2h < w excludes this example.

I independently inverted the multiset by counting down from the largest possible shift, subtracting the two entries of each identified pair. The upper entry always exceeds 1 under the strict inequality. Doubling every shift gives exact integer arithmetic. For each weight from 0 through 20 and degree at most 10 the inverse recovered all 74,140 strict triples. Of these, 45,110 also satisfy the rule excluding real factors at odd weights. All 15,642 additional triples under the relaxed inequality have collisions. See [GammaShifts L80–115](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/GammaShifts.lean#L80-L115) and [GammaShifts L149–166](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/GammaShifts.lean#L149-L166) for GLN’s argument.

### Finite Euler quotients

For every prime p compare `(1−p^(−s))/(1−p^(−s))` to the empty product. At s = 0 Lean gives the first expression value 0 because division is total. The second has value 1. Their meromorphic orders agree everywhere. Their values agree off a discrete exceptional set and pointwise on Re(s) > 0. `Guards.value`, `orders`, `agree` and `right` prove these statements.

A deduction of unrestricted pointwise equality from the divisors would fail. The original proof in [FunctionalEquationStatements L107–110](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/FunctionalEquationStatements.lean#L107-L110) and [GammaShifts L375–396](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/GammaShifts.lean#L375-L396) uses the appropriate meromorphic formulation. For w = 0 the point s = 0 is outside both pointwise uniqueness domains in [Statement L232–238](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/IntegralRepresentations/Statement.lean#L232-L238). Neither this example nor the gamma collision violates the stated uniqueness result.

## Matching, witnesses and exactness in the limit

The tenth review investigated how GLN obtains simultaneous witnesses. Here I checked the step that turns small errors into actual equations. [NullQuotient L11–19](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/LengthCategory/NullQuotient.lean#L11-L19) and [NullQuotient L79–81](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/LengthCategory/NullQuotient.lean#L79-L81) pass to a quotient killing objects of zero length. In [Ultraproduct L49–63](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/LengthCategory/Ultraproduct.lean#L49-L63) and [Ultraproduct L105–118](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/LengthCategory/Ultraproduct.lean#L105-L118), a rank tending to zero for a difference yields equality in that quotient. An isomorphism requires the corresponding isomorphism error to tend to zero.

- **Finite family.** `Batch.exactOfTotal` starts from one common family and a finite sum of nonnegative errors tending to zero. Each summand is bounded by the sum. This yields every requested isomorphism and equation in the same quotient. Independent choices at each coordinate would need a separate argument for joint compatibility.
- **Arbitrarily many colours.** In [Main L75–95](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/Main.lean#L75-L95) the comparison error stays bounded by η. Only the defect for each fixed vertex and colour is squeezed by `2|c|/(n+1)` once the colour occurs in the finite test set. `Batch.colours` verifies this weaker hypothesis suffices for the colour equations. It gives no general zero-error conclusion from a positive η.
- **Hard-field scheduling.** In [AllSizes L97–125](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/AllSizes.lean#L97-L125) each fixed j can use slot t = 2ʲ−1 once N ≥ 2ʲ, since ⌊log₂(t+1)⌋ = j. `Batch.gates` proves a common eventual statement for any finite request. `Batch.noLastGate` shows that the thresholds are unbounded. GLN takes j fixed before the eventual assertion.

I replayed the six original modules from `Defs` through `Ultraproduct` in the length-category directory, with their original imports. This covers the quotient argument. Construction of all the geometric lifts, the finite-entropy matching theorem, `Means.exists_limit` and existence of the hard-field witnesses were outside this replay. The new lemmas do not assume that separate geometric lifts can be combined.

## Assumptions and evidence

| Assumption | Role and evidence | Action |
|---|---|---|
| The stored entire function has no artificial zero at one | Required for a series interpretation. The Selberg record does not enforce it. The completion used by the membership theorem does. | Name the normalization at the interface. Retain the two-record regression test. |
| A clearing power determines a pole order | Fails for the odd-weight helper. The caller fixes the count externally. | Keep the two notions separate in downstream statements. |
| Gamma pairs are identifiable | Depends on a strict upper limit for h. Both a symbolic counterexample and the finite enumeration detect the boundary. | Preserve the strict inequality. |
| Divisor equality implies equality at a specified point | Needs regularity or a nonvanishing denominator there. | Keep the half-plane restrictions. |
| One family satisfies all finite constraints | Used by the quotient proof. Small rank errors alone cannot supply such a family. | Check joint existence before applying the limit lemma. |

## Cumulative findings by severity

The previous five entries below are carried forward from the audit archive. The evidence column identifies the original write-up. No critical finding or major error in a theorem has been established.

| ID | Severity | Scope and recommended change | Evidence |
|---|---|---|---|
| GLN-01 | Major · reproducibility | A clean source build can omit the compiled Circle dependency. Make the import visible to Lake and test with an empty cache. | `Validation.md`, `GitHub-issue.md` |
| GLN-03 | Medium · documentation | Document the verification environment, comparator procedure and dependencies between claims. | `Audit.md` |
| GLN-02 | Minor · definition | The unrestricted zero-count premise would preclude every pole of a transcendental function. Retire it or explicitly point to the restricted helper used in the genus proof. | `Audit.md`, `Boundary.lean` |
| GLN-04 | Minor · domain | A three-element set partitioned into two classes has no complementary chart. Document the equipartition guard on completion. | `DeepReview.md`, `Witnesses.lean` |
| GLN-05 | Minor · domain | At level zero the cusp integral and prime requirements are vacuous for the constant example. Document the positive-level guard. | `FourthReview.md`, `HeckeGuards.lean` |
| GLN-06 | Minor · definition | The zero predicate depends on the clearing exponent. Document the normalized witness or provide an invariant predicate. | This review, `GLN06.lean` |

## Reproduction and scope

`GLN06.lean` is the standalone test with the original definition and a verified alternative. It needs the pinned Mathlib and no GLN build. The evidence archive includes the generation scripts, transcripts and hashes. See the eleventh review instructions in `README.md`.

- `extract11.py` compares the selected source to the pinned Git objects. Four extracted modules use narrower imports. These include the original Selberg record, the membership argument and its supporting lemmas, 24 Euler product declarations and 36 gamma and divisor declarations. The latter cover lines 2–167 and 185–396 of GammaShifts, excluding the intervening application.
- `category11.py` records source hashes and checks imports for the six intact category modules. Ten further modules, including the four extracted modules, went through Lean and ordinary `leanchecker` replay. The 113 axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. They include repeat queries from the standalone reproduction and references to the original category proofs. The padding construction also passed `leanchecker --fresh Padding`, which replays its dependencies under Lean’s usual replay rules.
- `controls11.py` also checks the unit-series example at 336 right-half-line and 147 reflected open-strip real samples using rational arithmetic over exponents 0 through 20. Finite tests serve as checks on interpretations. The general counterexample is proved symbolically.
- The HTML appendix carries forward the prior comparison of the 29 headline signatures. Agreement of signatures says nothing about the proofs. This review is targeted and does not certify the full dependency graph or exclude additional errors.
