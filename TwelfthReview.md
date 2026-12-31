# GLN • Can one construction serve every test?

Twelfth review of [constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) at `9924a353b78b2920c20fdf585ae0e302d6206451` · Lean 4.34.1 · Mathlib `d13f23b723b8` · CogSecSkills `c4819775ed13`.

## Verdict

**No new major or critical mathematical error survived verification.** I found a sharper stability estimate and resolved nine apparent discrepancies in a finite family of hard-field tests. Neither result shows that GLN’s stated bounds fail. The main unresolved questions concern the existence of the full geometric inputs and the passage to unrestricted sizes.

| Argument | Strongest new evidence | Boundary of this review |
|---|---|---|
| Categorical stability | Lean verifies a bound of 2 + π in place of 6, including weighted grids and consecutive slices. | Optimality is restricted to a specified family of pointwise majorants. |
| Simultaneous lifts | The original depth limit and bracket recursion passed replay. A separate proof keeps a common category for all tuples at each arity. | Realization of the brackets and construction of the geometric data are separate inputs. |
| Finite entropy | Product entropy, block gluing and transfer to exact colour equations passed Lean with the external matching and field conditions explicit. | The finite hard-field matching theorem and the field closure theorem remain inputs. |
| Hard-field witnesses | Matching upper and lower certificates for all 66,066 subsets of matrix units in sizes 1 through 4, with a formal test for polynomial degeneration. | The general reduction and its asymptotic separation claim are outside the certificate family. |

The sole earlier major finding, GLN-01, concerns a missing dependency when building Circle from a clean cache. I did not repeat that experiment. The earlier six-item register is in `EleventhReview.md`. No issue or change was published.

## A sharper categorical stability estimate

In [GenericCuts L85–126](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Descent/GenericCuts.lean#L85-L126) fix a map f and a cut θ. Write C for its cone and K for the high part at θ−π of the cone of the low map. The defect is the mass of K. GLN proves three facts that make an independent check possible.

1. The angle measure of K is supported in [θ−π,θ] up to null sets.
2. The projection of K at θ is a correction k(θ) whose integral over all cuts vanishes.
3. For **every** centre c with c + π/2 ≤ θ, the rank function of K at c is at most that of C. The proof gets this inequality before specializing to two centres.

The rank kernel in [Rank L25–58](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Stability/Rank.lean#L25-L58) is `arch(y) = cos(min(|y|,π/2))`. Its integral is 2. For phase t write x = θ−t, so 0 ≤ x ≤ π. A centre θ−π/2−u contributes `Hᵤ(x) = arch(π/2+u−x)`. For u ≥ 0 this is zero up to x = u and then equals sin(x−u) on the remaining interval.

### Two angles

For δ = arccos(1/3) a pointwise bound is

`1 ≤ cos x + (√2/2) H₀(x) + (3√2/2) Hδ(x).`

On the first interval, square 1−cos x ≤ sin x/√2 using cos x ≥ 1/3. On the second interval the desired inequality becomes 1+cos x ≤ √2 sin x using cos x ≤ 1/3. Both sides of each squared comparison are nonnegative. Integrating in t and then θ gives **4√2 ≈ 5.657** times the mass of C.

`Refined.optimal` proves a converse for two lags with the same unit cosine correction. The smaller lag must be zero or both kernels vanish near zero. At the switch v and at π, weights a,b must satisfy `a sin v ≥ 1−cos v` and `b sin v ≥ 2`. Then `(3−cos v)² − 8 sin² v = (3 cos v−1)²` gives a+b ≥ 2√2. This is consistent with the previous review’s sharp coefficients at GLN’s original fixed centres.

### A continuous interval of angles

The strongest check uses the majorant

`1 ≤ cos x + H_{π/2}(x) + ∫₀^{π/2} Hᵤ(x) du.`

For x ≤ π/2, the integral is 1−cos x and the endpoint kernel vanishes. For x ≥ π/2, the integral is sin x−cos x and the endpoint kernel is −cos x. The right side reduces to sin x−cos x ≥ 1 on this interval. The inequality includes both endpoints.

Integrating against the angle measure of K and applying the rank comparison gives

`defect(θ) ≤ k(θ) + rk_C(θ−π) + ∫_{θ−π}^{θ−π/2} rk_C(c) dc.`

The last integral has area π times the cone mass. Indeed a fixed c belongs to windows of total width π/2, and [Rank L96–108](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Stability/Rank.lean#L96-L108) gives the full rank integral as twice the mass. The endpoint term contributes twice the mass. The correction integrates to zero by [GenericCuts L126–147](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Descent/GenericCuts.lean#L126-L147). The argument supplies an integrable majorant, so no additional measurability assumption on the raw defect is necessary.

| Bound | Original | Independently verified |
|---|---|---|
| Integrated defect | 6 | 2 + π ≈ 5.142 |
| Weighted common grid of spacing w > 0 | 6/w | (2 + π)/w |
| Consecutive slices | 1 + 12/w | 1 + (4 + 2π)/w |

These are coefficients multiplying the appropriate cone mass or weighted sum. `ContinuousCut.lean` proves all three inside GLN’s actual stability interface. The first coefficient is about 14.3% smaller. The original proof remains valid.

### How far this improvement goes

Integrate the scalar inequality for 1−cos x over [0,π/2], then add its value at π. The required total is π/2+1. Every admissible kernel contributes at most one to this test. For 0 ≤ u ≤ π/2 the two contributions are 1−sin u and sin u. For larger u the first vanishes and the second is at most one. `ContinuousCut.finite_lower` proves that every finite nonnegative combination needs total weight at least 1+π/2. The same calculation extends to positive measures over lags by Tonelli. That extension is a paper argument. The continuous construction attains this cost.

This establishes optimality for this method with the fixed cosine correction. The best possible unrestricted categorical estimate is still unknown in this audit. The single-phase model from the tenth review gives the lower benchmark π.

## Simultaneous lifts and the depth limit

The issue is the order of quantifiers in [GridLifts L30–57](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/GridLifts.lean#L30-L57). The grid and the generic bounds precede the small functional. For each functional there must be one target D **before** choosing a transversal. A collection of unrelated targets, one for each transversal, would not meet this condition. The argument does allow D to vary with the functional.

### What was replayed

- [Operation L60–113](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Lifting/Operation.lean#L60-L113) requires one scalar weight per object and exactness when varying one coordinate while the other arrows are isomorphisms. The inductive operation inserts the first coordinate and applies the earlier bracket to the tail. The empty arity uses the identity functor.
- [DepthLimit L77–129](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Lifting/DepthLimit.lean#L77-L129) chooses the target and a functor on the whole category of exact length functors at once. In particular it does not take a separate ultralimit for each map. The rank lower bound for multiplication by the parameter, after rescaling, is d/(d+1) times the target length when the scale is nonnegative. The upper bound is the full target length. The difference disappears in the quotient. The nonpositive scale branch uses nonnegativity of rank directly.
- In `Tower12.lean` (theorem `RamanujanBound.Lift.Audit.simultaneous`) I derived the joint conclusion from the operation and depth hypotheses independently of the field realization. The induction varies the starting level as well as the arity. For each arity it gives one target and one functor, preserving the product length, scalar action in each slot and specified short exact sequences for every evaluation object.
- `Package12.lean` replays [DeFinetti L13–135](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Lifting/DeFinetti.lean#L13-L135) and the assembly at [DeFinetti L137–180](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Lifting/DeFinetti.lean#L137-L180) with the field-specific realization at [Main L108–117](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Field/Brackets/Main.lean#L108-L117) supplied as a hypothesis. It checks joint evaluation, closure under quotients, the product of all test operations, and transfer of finite resolutions. The existence of a length-one object is explicit. Testing the weight at level and arity zero against that object fixes its normalization. A zero category would not suffice.

### What could defeat the limit?

A nonuniform choice of map can defeat a rank limit. Multiplication by Xᴺ vanishes modulo Xᴺ for every N, although it has rank one over the fraction field. For a fixed nonzero polynomial of order e, the normalized rank instead tends to one. GLN’s multiplication by X in [DepthLimit L133–167](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Lifting/DepthLimit.lean#L133-L167) is fixed.

I tested all 2×2 polynomial matrices of degree at most two over the two-element field and at most one over the three-element field. At each depth N = 1 through 8 I formed the full truncated coefficient matrix and compared elimination with the determinantal-divisor prediction. The first finite exponent is the smallest entry order. When the determinant is nonzero, the second is its order minus the first. Each exponent e contributes max(0,N−e) to rank.

| Field | Matrices | Rank tests | Nonzero products cancelling in determinant | Wrong rank from the constant coefficient alone |
|---|---:|---:|---:|---:|
| 𝔽₂ | 4,096 | 32,768 | 127 | 14,658 |
| 𝔽₃ | 6,561 | 52,488 | 224 | 14,960 |

All 85,256 tests agreed with the predicted ranks. Each of 100 moving-parameter controls failed the uniform inference as expected. This calculation tests the coefficient action. It does not certify generic flatness, jet injectivity after saturation, or realization of all required operations for GLN’s geometric inputs.

## Finite entropy and exact matching

The necessary order in [Entropy L9–17](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/Entropy.lean#L9-L17) is finite arrow labels and coverage tolerance, then a degree bound D, then any finite list of tests and any positive refinement tolerance. D must be independent of that later list. The intact proof of [EntropyOfProducts L21–71](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/EntropyOfProducts.lean#L21-L71) passed replay. It uses finite Boolean dependence and a union bound. No independence of the factors is required.

`Matching12.lean` checks the rest of the implication under two explicit inputs.

1. The accepted target categories are closed under ultraproducts, the interface of [LengthCategories L121–125](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Field/LengthCategories.lean#L121-L125). The extracted proof parameterizes this predicate. It does not import the field-specific construction.
2. The finite matching statement of [GeneralRanks L163–166](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/GeneralRanks.lean#L163-L166) holds for the fixed field and all requested degree, mass and error bounds. I supplied this as a theorem parameter in place of the invocation of hardness. The proof must still choose R before learning the refinement.

With these inputs the complete cell argument in [Cells L13–143](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/Cells.lean#L13-L143) and the disjoint means construction in [DisjointMeans L67–130](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/DisjointMeans.lean#L67-L130) passed Lean. Both directions of each group label are needed for the incoming and outgoing degree bounds. The uncovered-mass allowance is (2|V|+4|X|)|c|ε. The test-set approximation costs 2|c|ε′ because the comparison already vanishes off the covered cells.

In [Main L25–44](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/Main.lean#L25-L44) the two weights at any fixed input have zero product. Limits preserve this, even if the zero side changes with the stage. The finite input set permits passage of the total mass through the limit. In [Main L58–95](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/Main.lean#L58-L95) the fixed choice ε leaves the total error bounded by η. For each individual colour B the cone above the finite set {B} is eventually reached, and 2|c|/(n+1) tends to zero. The limit comparison therefore commutes with every colour. The proof does not require one finite stage testing an infinite collection, or a vanishing total comparison error.

This replay includes `Means.exists_limit`, the decomposition back into explicitly weighted means, the error transfer, and the final conditional pigeonhole result. The two unused-variable warnings in the extracted limit proof refer to implicitly used binders in the original expressions. The axiom reports and replay both passed.

## Hard fields and polynomial separation

[Defs L9–20](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/FarMatrices/Defs.lean#L9-L20) asks for polynomial separation of the exchange matrix for **every** nonempty amplification d. The rank budget is inclusive. A witness in [Defs L9–12](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/Witness/Defs.lean#L9-L12) instead tracks excess of subspaces. I tested the interface between these statements using a family that makes both sides computable. No upper or lower bound from the general theorem was used to generate the certificates.

Take the letters to be an arbitrary subset of the n² individual integer matrix units. Let H be the missing positions. The allowed tensors can freely fill every block outside H. For each pattern I obtained a rational number b with

**Over any infinite field, `IsFar K ε letters` holds exactly when n²ε < b for these patterns.**

| Size | Symmetry classes | Labelled patterns | Beyond the largest missing rectangle | Fractional b |
|---|---:|---:|---:|---:|
| 1 | 2 | 2 | 0 | 0 |
| 2 | 7 | 16 | 0 | 0 |
| 3 | 36 | 512 | 6 | 0 |
| 4 | 317 | 65,536 | 1,704 | 1,032 |

The companion HTML includes an interactive pattern explorer.

### Lower certificates for every amplification

Let h be a coefficient dimension. Choose subspaces Uⱼ of Kʰ, one per column, and put Vᵢ equal to the sum of Uⱼ over allowed positions in row i. Use input components Uⱼ at the first index j and quotient the output at first index i by Vᵢ. Every allowed word tensor vanishes under this compression. The exchange maps the input at (j,i) to the output at (i,j). With an identity on the h-dimensional coefficient space the compressed rank per copy is

`e = Σᵢⱼ (dim(Uⱼ + Vᵢ) − dim Vᵢ).`

These components occupy disjoint coordinates. Thus rank is de at amplification d. An error of rank r has compressed rank at most hr. If n²ε < e/h, some minor of order de is nonzero on exchange and vanishes on every allowed sum. This minor is the required polynomial in the entries. For the zero threshold and a negative budget use the constant polynomial one. The same calculation gives the excess with the row and column conventions in [Basic L161–163](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/LinearAlgebra/Basic.lean#L161-L163).

The search tried generic dimensions with disjoint columns of a Vandermonde matrix. Any union of these columns has the smaller of h and its column count as rank, by the Vandermonde determinant over an infinite field. Two classes, masks 13278 and 14302, require a different choice to attain the upper bound. Take h = 2 and lines spanned respectively by (1,1), (0,1), (1,0), (1,0). The repeated line is intentional. Both give e = 10 and b = 5. These choices work in every characteristic.

### Upper certificates at equality

Assign each of d copies of every missing pair (i,j) to one ordered group. For an earlier pair (i,j) and a later pair (l,k) in the same group, block (i,k) must be allowed. For each group form a rank-one matrix. At position a put tᵃ in the left factor at output (i,j,copy) and t⁻ᵃ in the right factor at input (j,i,copy), for t nonzero. In their outer product the matching entries are one.

Cross terms with negative powers are in allowed blocks and can be cancelled exactly by word coefficients. Off-diagonal terms left on missing blocks have strictly positive powers. Fill the allowed blocks to agree with exchange. This gives a matrix polynomial P(t) with P(0) equal to exchange. For nonzero t the residual rank is bounded by the number of groups, chosen to be db. A separating polynomial at n²ε ≥ b would vanish on P(t) for all nonzero t, hence also at zero. One amplification suffices to refute separation. This need not give an exact rank-db decomposition of exchange itself.

`Curve12.lean` (theorem `RamanujanBound.HardFields.no_separator`) proves this last implication directly for the original definition using a polynomial family and two rectangular residual factors. The combinatorial certificates are checked in Python. Their general field interpretation is the algebraic argument above. The individual certificate tables were not elaborated as Lean proof terms.

### Where a simpler search gives the wrong answer

Among 317 classes at size four, nine initially had different lower and upper values. Parallel coefficient lines settle the two cases above. For six classes the exact threshold is 9/2, using nine groups on two copies. For the remaining eight-cycle, mask 13740, four lines in dimension three in general position give one additional dimension for each of eight missing blocks. Eight groups on three copies attain b = 8/3. The actual boundary for ε is 1/6. At that boundary a test at d = 1 allows only rank two, while d = 3 allows eight. The universal quantifier over d changes the answer.

Independent verification regenerated the row and column permutation orbits, checked they are disjoint and exhaustive, recomputed the largest rectangle, and tested every matrix position against the exchange convention. It also tested every representative over 𝔽₇ at all six nonzero parameter values. That finite-field calculation is a control. The polynomial continuation to zero uses infinitude. Symmetry reduction is legitimate because independent permutations of the two output indices with the opposite permutations of the input indices preserve exchange.

This test concerns coordinate letters. It does not prove the full witness theorem in [Main L100–144](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/Witness/Main.lean#L100-L144), establish `ShortWords`, or address every linear combination of letters. In particular, the results give no asymptotic lower bound for arbitrary sparse lists.

## Verification record and open questions

| Assumption | Evidence | Remaining test |
|---|---|---|
| Realization turns compatible brackets into a single linear functor. | Conditional replay includes the passage from one common operation weight to normalized lengths and resolutions. | Replay the realization theorem itself and the geometric source of the operations. |
| Hardness supplies a uniform matching size before refinement. | The conditional proof is uniform in the later test sets. | Replay the hard-field input and the construction of related diagrams at all degrees. |
| Polynomial closure is taken after allowing amplification. | Exact matched certificates across all patterns up to size four. | Extend beyond coordinate letters. Do not infer general hardness from this finite family. |
| The phase-band comparison is valid for every earlier centre. | Verified with the original categorical definitions and both alternative majorants. | Any improvement below 2 + π must use more than this fixed correction and nonnegative mixtures of the lag kernels. |

The original GLN source, its remote HEAD and the CogSecSkills checkout were checked against their pins. The audit directory contains 34 intact GLN modules’ replay records covering 4,689 source lines, six targeted Lean modules and 35 axiom reports. Only `propext`, `Classical.choice` and `Quot.sound` appeared. These are ordinary `leanchecker` replays. The targeted modules include conditional proofs and repeated queries of original declarations. The counts measure evidence scope, not independent theorem totals.

See `README.md` in the archive for exact commands. The HTML appendix reproduces the prior 29 signature comparisons for reference. A complete clean build, a fresh replay of every dependency, and full independent validation of the 29 headline proofs are outside this review.
