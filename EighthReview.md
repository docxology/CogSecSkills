# GLN • Does the geometric sign argument hold?

Eighth review of [constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) at `9924a353b78b2920c20fdf585ae0e302d6206451`. CogSecSkills `c4819775ed13`, Lean 4.34.1, Mathlib `d13f23b723b8`.

## Verdict

**No new major or critical mathematical error was validated in this part of the proof.** The strongest new evidence is an independent Lean proof of the real transfer trace zero. It replaces the finite-dimensional spectral argument and recovers the same loop interval conclusion. A second argument shows that the final sign step needs only the exclusion of positive even integers.

The main remaining uncertainty is geometric. The construction of the covering, lamination, exceptional divisors and uniform averaging theorem received source review. Those dependencies have not all been compiled and replayed here. This review does not certify the headline theorems.

**GLN-01 remains a major build issue.** The cold Lake build can miss `Mathlib.MeasureTheory.Group.Circle` at [CircleGroupPreliminaries.lean L6](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ForMathlib/CircleGroupPreliminaries.lean#L6). See `Validation.md` for the controlled reproduction and `GitHub-issue.md` for the unsent report.

| Evidence | Result |
|---|---|
| Lean | Five isolated modules passed ordinary replay. Fresh replay also passed for the replacement band proof and the combined sign argument. |
| Twisted determinant | 5,435 exact Laurent polynomial comparisons, periods 1 to 12, including 5,027 with a negative edge. |
| Group action | 89,856 pointwise phase checks on the noncommutative groups S₄ and S₅. |
| Averaging | 65,519 zero tests against cylinders in earlier coordinates, with explicit moving tests that remain nonzero. |
| Geometric scalar factors | 1,024 cancellation tests and 3,773 regular parameter tests across 756 choices of dimension, scaling and multiplicities. |

## Where the sign enters

The relevant call is [Main.lean L111–146](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/GramIntersectionMatrix/Main.lean#L111-L146). The code turns regulated functions into constant sequences, transports invariance and the joint eigenrelations, and calls `Sign.sign`. To avoid a vacuous conclusion it uses a nonzero scalar and a function nonzero on a set of positive measure. Its mean pairing reduces to an integral of the squared norm. The primitive and eigenvalue equations are separate obligations.

The sign sought in [Main.lean L20–33](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/Main.lean#L20-L33) is `sν ≥ 0` with `s = (−1)^j`. If `sν < 0` and `C > 0`, the number `l = sν/(sν−C)` is positive and satisfies `l(ν−sC) = ν`. The geometry places this number in the additive set `IsNumber`. To contradict positivity the proof supplies an open interval in this set and rules out rationals at least two.

**A weaker sufficient exclusion.** Suppose this additive set contained a positive t and an interval around x. Translate by mt until the interval has a positive center y. If its right half has width ε, take n with nε > 2. The next positive even integer after ny lies strictly inside (ny, ny+nε). Divide it by n to obtain an element in the translated interval. Adding n copies returns the forbidden integer. This uses no closure under division. In particular `c = 1` in the geometric exclusion suffices. `SignBridge.obstruction` verifies the argument. `SignBridge.from_jacobi` connects it to the new band proof with the geometric lifting statements, additivity and exclusion explicit as premises.

## Independent spectral proof

In [Bloch.lean L42–76](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/Bloch.lean#L42-L76), GLN restricts a twisted sequence to one period. Its values determine the sequence because the phase is nonzero. The Jacobi operator preserves this nontrivial finite-dimensional space. For the twist i, the flux at the two ends agrees, so the sum of the recurrence minus its conjugate gives a real eigenvalue. This provides the zero of the transfer trace used at [Bloch.lean L116–164](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/Bloch.lean#L116-L164).

The first extraction, `LoopCheck`, retains an explicit eigenpair premise in place of lines 44–56. The original flux, extension and loop proofs then run. To test that premise independently, `TraceZero.lean` takes a separate route to the trace zero. It works for arbitrary real diagonal entries and nonzero real periodic weights, including mixed signs. It does not require periodicity of the diagonal until the subsequent band extension.

1. Let A and B be the fundamental waves with initial values (1,0) and (0,1). Put `Fₙ = w₁⋯wₙ`, `Pₙ = Fₙ Bₙ₊₁` and `Qₙ = Fₙ Aₙ₊₁`. Both scaled waves satisfy `Yₙ₊₂ = (μ−dₙ₊₂)Yₙ₊₁ − wₙ₊₁²Yₙ`.
2. Choose M so that `M−dⱼ₊₁ > 1+wⱼ²` throughout the required finite range. Both P and `P+w₀Q` start at one and grow strictly at M. The scaled trace at M is `P_b + w₀Q_{b−1}`, hence positive.
3. For b ≥ 2, choose the last root z of `P_{b−1}` below M in the inductive bracket. At each step the next polynomial is strictly negative at the preceding root, and positive at M. Compactness and the intermediate value theorem produce the new last root while preserving positivity to its right.
4. At z, `B_b = 0` and `P_b < 0`. The period Wronskian gives `A_b B_{b+1} = 1`. The scaled trace equals `P_b(1+A_b²) < 0` there. Continuity gives a zero, and the scaling factor never vanishes. For b = 1 take μ = d₁.

`TraceBand` substitutes this zero into the original determinant and extension argument, then reruns the loop conclusion. The printed type of `Loop.direct_interval` has no eigenpair premise. Its axioms are `propext`, `Classical.choice` and `Quot.sound`. The alternative proof establishes the needed conclusion directly. It does not check the original 13 omitted lines by compilation.

**Independent determinant test.** The program `bands8.py` expands `det(xI−J(z))` by column subsets over integer Laurent polynomials and compares it with the numerator of the ordered transfer trace minus `(∏w)(z+z⁻¹)`. Coincident entries add for periods one and two. Dropping the wraparound term broke all 5,435 tests. Substituting the current weight for the preceding one broke 5,249. Cutting the wraparound weight to zero made every determinant independent of the phase. This explains the nonvanishing hypothesis.

## Why the geometry supplies the right loop

[ChordlessLoop.lean L49–97](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/ChordlessLoop.lean#L49-L97) minimizes displacement over all starting points and nonidentity translates. The smallness condition excludes lengths zero through two. A chord gives a path of length at most one. Comparing the two ways around the loop forces its translating element to be a power of the period element, with displacement at most one after translation. The proof uses symmetry and action invariance. It does not assume a commutative group.

[ChordlessLoop.lean L105–133](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/ChordlessLoop.lean#L105-L133) separately uses infinite order to make the index-to-translate map injective. The support is contained in three images, so the infinite group sum reduces to the diagonal and its two neighbors. The actual lattice supplies both smallness and the infinite-order argument in [ProjectiveSpaceLoop.lean L35–64](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/ProjectiveSpaceLoop.lean#L35-L64). Symmetry, support and nonzero adjacent weights are supplied at [LoopInterval.lean L43–70](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/LoopInterval.lean#L43-L70). At phase one the point cancellation at [LoopInterval.lean L24–37](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/LoopInterval.lean#L24-L37) would fail. The strict trace bound gives a nonreal phase.

## Exact waves and uniform averaging

**Could a single compact action have every unit phase as an eigenvalue?** A separable Hilbert space cannot carry uncountably many mutually orthogonal nonzero eigenvectors of a unitary operator. The relevant space here is a different one. [Coefficients.lean L109–139](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/Coefficients.lean#L109-L139) takes uniformly bounded sequences modulo errors tending uniformly to zero. The mean then takes a fixed ultrafilter limit of the integrals at [Coefficients.lean L197–216](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/Coefficients.lean#L197-L216).

The finite quotient depends on the desired accuracy. The underlying action is chosen before the phase and tolerance in [ApproximateEigenvalues.lean L73–87](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Labels/Digits/ApproximateEigenvalues.lean#L73-L87). Every fixed positive power of the infinite-order element is eventually nonidentity in the reductions. Intersecting finitely many such conditions forces sufficiently large order. Rounding the angle then gives uniform error at most 2π/order, including at the last point of each orbit. See [ApproximateEigenvalues.lean L42–64](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Labels/Digits/ApproximateEigenvalues.lean#L42-L64).

The representation acts by precomposition with the inverse. [ProjectiveSpaceLoop.lean L172–195](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/ProjectiveSpaceLoop.lean#L172-L195) requests tuning for the inverse element. [AdelicAction.lean L29–37](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/AdelicAction.lean#L29-L37) chooses tolerance 1/(n+1). The error disappears in the quotient, and the product with the conjugate equals one at every stage. `SignBridge.wave_seq` checks these two sequence facts. In finite noncommutative examples, swapping left and right actions failed at 43,588 points. Reversing the phase failed at 39,456. These are exact tests of orbit phases in ℝ/ℤ, with rational sample angles.

**A genuine pitfall with a negative control.** On independent fair bits take fₙ equal to the sign of bit n. Any fixed cylinder on preceding bits has zero pairing with fₙ. The moving set {fₙ > 0} has pairing ½ and the square has mean one. Fixed cylinders alone would therefore miss this sequence. [UnipotentFactors.lean L144–164](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/UnipotentFactors.lean#L144-L164) actually quantifies over sequences of sets. Four moving sets, chosen by the signs of the real and imaginary parts, bound the absolute integral against any uniformly bounded partner.

At [LiftClasses.lean L73–87](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/LiftClasses.lean#L73-L87) the order is “for each δ choose W, then for all small φ.” This permits φ to vary with the sequence index in [GenericFibre.lean L124–141](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/GenericFibre.lean#L124-L141). Subtracting the zero functional removes the common term. The two factor removals use induction down a finite filtration and commutation with theta at [UnipotentFactors.lean L83–105](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/UnipotentFactors.lean#L83-L105). The application is [Main.lean L12–25](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/Main.lean#L12-L25). I checked the quantifier order and its use. The geometric existence proof for the uniform bound remains a dependency.

## Operator, multiplicity and pole checks

The exact `quotient_spec` proof at [PrimitiveEigenvector.lean L11–41](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/PrimitiveEigenvector.lean#L11-L41) replays for commuting operators. Its degree-a expression is the alternating sum of `UⁱV^(a−i)` applied to the input. Multiplication by U+V leaves only the endpoints. Modulo the image of U+V it is `(a+1)V^a`. Omitting commutation already fails at a = 1 for the two elementary matrices E₁₂ and E₂₁. GLN invokes Chern commutation in [PrimitiveEigenvector.lean L209–233](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/PrimitiveEigenvector.lean#L209-L233). The a = 0 case goes through a separate cylinder argument at [PrimitiveEigenvector.lean L195–207](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/PrimitiveEigenvector.lean#L195-L207).

In [StringOfEigenvector.lean L135–169](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/StringOfEigenvector.lean#L135-L169) a common denominator D makes `Nᵢ = Dνᵢ` positive integers. The empty index case is discharged before dividing by the total multiplicity R. For nonempty indices take `A = (a+1)R^a`. The same `c = A/(Dn^a)` works before μ, l and f are quantified. For `t = (−1)^a n^a μD/A` the two necessary equations are

- `l(t−(−1)^(j+a)) = t` whenever `l(μ−(−1)^j c) = μ`.
- `tνᵢ A/Nᵢ = (−1)^a n^a μ`.

`OperatorCheck.normalize` verifies both identities. See [StringOfEigenvector.lean L180–201](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/StringOfEigenvector.lean#L180-L201). Dropping the parity shift failed 1,677 regular tests. At the excluded pole the relation would require a nonzero number to equal zero.

In [String.lean L98–142](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/String.lean#L98-L142) the four Chern relations reduce the remaining coefficient to `c[2(a+c)−cl]/(a+c)`. The denominator is safe since c is positive and a is natural. The endpoint l = 2 uses a = 0. All 32 endpoint tests passed. The later positivity and transversality obligations are separate at [String.lean L169–187](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/String.lean#L169-L187).

[StringNumbers.lean L13–38](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/StringNumbers.lean#L13-L38) uses the same ultrafilter for both factors, so the product mean factorizes along the same index. [StringNumbers.lean L51–82](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/StringNumbers.lean#L51-L82) establishes the parameter choice and rational exclusion. The change of coordinates at [LoopInterval.lean L112–129](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HodgeSign/LoopInterval.lean#L112-L129) removes μ = 0 and μ = −c before using the local inverse `μ = cl/(1−l)`. `SignBridge.convert_band` checks this even if the original center is one of the two excluded points.

## Scope and reproduction

| Assumption | How it was challenged | Confidence within scope |
|---|---|---|
| Real band center | Alternate Lean proof from the recurrence, independent polynomial test | High for the stated hypotheses |
| Short loops and torsion | Replayed abstract argument, traced concrete lattice inputs | High for the abstract argument, source review for the inputs |
| Uniform error and moving indicators | Sequence lemma and explicit false weaker tests | High for the sequence step, partial for geometric averaging |
| Geometric lifting and additivity | Checked premise order, scalar normalization, exceptional cases and product means | Partial pending full dependency replay |
| Sign from an interval | Independent Lean proof with only even integer exclusions | High conditional on the geometric premises |

The archive includes `TraceZero.lean`, `SignBridge.lean`, three excerpt generators, two arithmetic programs and `logs/eighth`. The extracted modules retain original proof bodies where specified and record source ranges and hashes. `OperatorCheck` includes the four operator proofs and common denominator proof unchanged, the rational parameter calculation, and the terminal density argument with abstract premises. `LoopCheck` and `TraceBand` share source and should not be counted as independent replications of the entire loop proof.

See `README.md` for replay steps. The previous reviews and 29 signature comparisons are included for context. Full-project compilation and verification of the large exported proof remain incomplete. The build issue alone gives no evidence against the mathematics.
