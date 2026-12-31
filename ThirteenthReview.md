# GLN • Which estimates can be strengthened?

Thirteenth review of [constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) at `9924a353b78b2920c20fdf585ae0e302d6206451` · Lean 4.34.1 · Mathlib `d13f23b723b8` · CogSecSkills `c4819775ed13`

## Verdict

**No new major or critical analytical error was independently validated.** The strongest results are improvements to two upper bounds. Both survive the later proof steps tested here. A separate test rules out an overstrong interpretation of the grid construction. The cited GLN proof does not require that interpretation.

| Area | Result of this review | Remaining input or limitation |
|---|---|---|
| Finite entropy | The matching coefficient can be reduced from 6d² + 14 to **6d + 8**. The associated size parameter drops from 2d² + 3 to **2d + 3**. | Assumes the permutation estimates, retracts, rescaling and ultraproduct closure described below. |
| Categorical stability | The cut factor drops from 13 to **11**. The same improvement reaches the final cube estimate. The maximum in the recursion occurs at the right endpoint. | A different interval is used for the single cut. No claim of optimality for the final estimate. |
| Hard fields | Replayed the implication from polynomial separation to a ranked witness including the duality and normalization steps. | The input requires separation at every nonempty finite amplification. |
| Simultaneous lifts | Checked polynomial identities across the entire countable grid and the passage from local actions to one functor handling all designated resolutions. | The construction of the local actions and geometric input hypotheses remain separate. |

The earlier **GLN-01** concerns a missing build dependency for Circle under a clean cache. This round did not retest it. See `EleventhReview.md` for the earlier issue register. No upstream issue, fork, or pull request was created in this round.

## Matching with one colour per edge

The test here concerns the conversion of estimates on permutations into a matching of arbitrary arrows. The finite graph has vertices V, edges X and endpoints s and t. The outgoing and incoming degrees are separately bounded by d. Multiple edges and loops are allowed. GLN assigns each edge two local numbers and uses the ordered pair as its label. This gives d² partial permutations. See [EqualRanks L60–98](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/EqualRanks.lean#L60-L98).

### One rank pays for both errors

For retractions i followed by r and j followed by s, let P and Q be the resulting idempotents on the larger objects. Write T = Pφ − φQ in conventional right-to-left composition. The restricted map is sφi. The composite sTi vanishes because Pi = i and sQ = s. The Frobenius inequality in [Basic L153–161](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/LengthCategory/Basic.lean#L153-L161) therefore gives

`rank(Ti) + rank(sT) ≤ rank(T) + rank(sTi) = rank(T).`

The original argument bounds the two terms individually by rank(T). Keeping their sum until this step gives

`isoError(sφi) ≤ isoError(φ) + rank(T).`

Here isoError is source length plus target length minus twice the rank. This coefficient of one is sharp. Take φ to be the identity on a one-dimensional vector space, P the identity and Q zero. Restriction to the map from that line to zero gives error one, the ambient error is zero and T has rank one. Exhaustive binary checks over all rectangular maps with both dimensions 0 through 3 and every pair of initial coordinate cuts produced **10,075** cases. Exactly **2,714** attained equality with positive defect. The independent proof in `Corner13.lean` works in an abelian category with the stated length hypotheses.

### One label works at both endpoints

`Hall13.lean` proves a common colouring for the two endpoint maps. Place d slots on each vertex in two copies of V. The separate endpoint numberings embed every edge into one source slot and one target slot. Extend the resulting partial bijection to a permutation on all slots. This adds dummy edges without identifying parallel edges.

For d positive, any set S of source vertices has d times its size in distinct outgoing slots. Their images fit into d times the size of its neighbour set. Hall's condition follows. Pick a perfect matching and remove the corresponding slot at every vertex. A real edge loses its source slot exactly when it loses its target slot. Restrict the two numberings on surviving edges and repeat with one fewer slot. For d zero there are no edges. The colours of the real edges are injective on every source fibre and every target fibre.

This count is sharp as a universal count of partial permutations. A single vertex with d loops needs d different labels. This does not prove optimality of the total matching error.

### Effect on finite entropy

The permutation input of [EqualRanks L30–39](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/EqualRanks.lean#L30-L39) bounds total ambient isomorphism error by 2η times the vertex count and each label defect by 6η times the vertex count. One extra label handles the idempotents. The sharper corner estimate thus costs 2 + 6 = 8 per vertex in units of η. The edge labels contribute another 6d.

| Proof stage | Error coefficient | Parameter j in Enough |
|---|---:|---:|
| GLN | 6d² + 14 | 2d² + 3 |
| Sharper corner only | 6d² + 8 | 2d² + 3 |
| Sharper corner and common colouring | 6d + 8 | 2d + 3 |

The last row is verified in `Linear13.lean`. Its `PermInput` assumes a length-preserving functor, a common object admitting all the required retractions, and simultaneous means with the permutation inequalities. `Rescale` supplies accepted targets at nonnegative scales. The abstract field condition includes closure under ultraproducts. The concrete derivation of those hypotheses from `HardWith` was not replayed here.

The change propagates through common multiples of copy counts, the partition by lengths and the shifted partitions of [GeneralRanks L51–185](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/GeneralRanks.lean#L51-L185). For normalized weights with positive entries summing to at most one and n positive shifts, the bound becomes

`(6d + 8) η 2^(n+1) + 4d/n.`

The term for arrows crossing classes is unchanged. The proof also treats zero weights by positive padding before normalization and handles an empty vertex set separately. At the end of `from_linear_perms`, disjointness and intertwining for every colour are exact. Total isomorphism and arrow error is bounded by the requested tolerance. Compare [Main L59–65](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/Main.lean#L59-L65). The number d here bounds the finite graph at the matching step. The entropy reduction can enlarge it.

**Scale check.** [EqualRanks L22–28](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Pigeonhole/EqualRanks.lean#L22-L28) requires an integer b positive with 2^b at most the alphabet size and 1600 j² k³ / √b at most the internal tolerance. Set k = c = 1, request error 1/2 at the general-rank step and take n = 32d. The internal tolerance is (1/8) divided by 2^(n+1) and by the row's error coefficient. The original sufficient b divided by the new b is about 2.04, 22.01, 1,211.12 and 114,146.05 for degrees 1, 2, 4 and 8. These are ratios of exponents for this particular construction. Even at degree one the new b exceeds 10³³. This calculation makes no lower-bound claim about necessary alphabet sizes or algorithmic runtime.

## Exact weights for categorical stability

I replayed the original three modules, then checked a separate version in `Roof13.lean` using the prior `ContinuousCut.lean` estimate 2 + π. The cut used in [DiagramMassCost L17–26](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Descent/DiagramMassCost.lean#L17-L26) originally lies in an interval of width 1/2. The downstream use at [DiagramMassCost L92–112](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Descent/DiagramMassCost.lean#L92-L112) allows the entire interval from φ − π/2 to φ − π/3, open at the left. Its width is π/6. Since 1 + (2 + π)/(π/6) = 7 + 12/π < 11, a single cut controls both weighted sums by 11 times the initial sum.

The interval change matters. The proof does not give the factor 11 on the original shorter interval. Consecutive slices use 2(2 + π) ≤ 21/2. Substituting width δ/8 gives 84/δ. Both changes pass through [LineDescent L41–85](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Descent/LineDescent.lean#L41-L85) and [RoofCube L83–135](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Descent/RoofCube.lean#L83-L135). The simultaneous cut is chosen for the weighted sum with nonnegative coefficients. It need not be best for each summand.

### Solving the recursion

Use (A, B, C) = (96, 39, 13) for the original and (84, 33, 11) for the refinement. For c ≥ 0, 0 < δ ≤ 1 and natural R, set D = 4(1 + c)(R + 1) and U = B(1 + Cc)^R(1 + c). Then the weight at depth s is

`W(s,δ,R) = (DU)^s / δ × ∏_{j=0}^{s−1} (1 + A D^j / δ).`

**Proof.** The base weight is 1/δ. For positive arguments every weight decreases weakly as δ increases, by induction through the finite maximum. At r = R the next argument δ/D is still in (0,1], so its weight is at least one. Hence the branch containing U dominates 20. Both the power of 1 + Cc and the recursive weight increase weakly with r. The maximum is attained at R. Iterating the resulting equality gives the displayed product, with empty product one.

`Endpoint13.lean` proves the maximum identity for the unmodified source definition. `Better13.lean` proves it for the strengthened variant. The product is a hand derivation from these identities. I compared direct rational recursion and the product in **1,008** cases across both versions. Two deliberately out-of-domain examples caught a failure of the product at δ = 20 and a failure of endpoint maximization at c = −1/2.

| Depth | Original weight divided by refined weight at c = 1, δ = 1/2, R = 3 |
|---:|---:|
| 1 | 2.1432 |
| 3 | 9.8586 |
| 6 | 97.2671 |

The weights multiply nonnegative edge tolerances in the conclusion. They also appear in a one-sided terminal hypothesis. A smaller positive weight preserves that hypothesis for nonnegative terminal values, and negative values satisfy it automatically. The prefix condition on ρ in [RoofCube L61–76](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Descent/RoofCube.lean#L61-L76) is still required. The formula does not justify substituting the current coordinate's own radius for the earlier radii.

## Hard fields and the normalization test

`Witness13.lean` replays the body of [Main L31–146](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/Witness/Main.lean#L31-L146) with the original definition of `HasChar` and its transport under a homomorphism from [Defs L9–26](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Field/Defs.lean#L9-L26). It retains the definition of [Defs L10–12](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/Witness/Defs.lean#L10-L12). The witness is a ranked linear structure of the indicated characteristic with two subspaces satisfying all letter constraints and a lower bound on excess.

1. **Amplifications.** In [Defs L13–20](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/FarMatrices/Defs.lean#L13-L20), every nonempty finite auxiliary index must admit polynomial separation. The proof applies this to Fin n only for n positive. Reindexing the repeated swap gives the exchange matrix. Restricting the error matrix to the corresponding submatrix cannot increase rank. Membership in the polynomial closure would force the separating polynomial to vanish at the exchange matrix if the rank budget were below ε times the squared index size times n.
2. **Duality.** The bound is needed for all positive block repetitions in [RankComplexityCost L117–127](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/Witness/RankComplexityCost.lean#L117-L127). The auxiliary cost imposes bounds under arbitrary left and right matrix multiplication. Using identity multipliers recovers the central matrix. The additive rank functional from [Duality L47–74](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/Witness/Duality.lean#L47-L74) retains the swap lower bound and assigns zero rank to the relevant word combinations.
3. **Normalization.** Write Δ = ε times the squared index size. Positivity of ε and nonemptiness of the index give Δ > 0. The swap rank is at least Δ. This supplies the strictly positive volume denominator in [MeasuredModule L49–82](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/Witness/MeasuredModule.lean#L49-L82). The other test matrix flattens to an outer product and has rank at most one. Both ranks are divided by the same positive scalar, so Δ rank(W) ≤ rank(U) survives. The subsequent subquotient divides by rank(W) only after positivity follows from U through the two inclusions.
4. **Boundary.** The field is infinite, the index is finite and nonempty, and the proposition `HasChar L p` states that p annihilates the underlying additive group. At p = 0 this condition alone is vacuous. The declaration uses exactly this predicate. No assertion of a least positive characteristic follows from that predicate alone.

This checks the implication from `IsFar`. The previous small matrix-unit certificates give examples. They cannot discharge the universal short-word claim in [Defs L19–21](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/FarMatrices/Defs.lean#L19-L21).

## Simultaneity and geometric lifts

### Polynomial relations across tuples

In [GridLifts L30–57](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/GridLifts.lean#L30-L57), the common generic bound and standard functional precede grid size. The grid precedes the small functional. After choosing the functional, one target category serves every tuple. A tuple selects one column in each row. Its coordinates are distinct as indices because they have different row numbers.

`Grid13.lean` replays [Kronecker L82–95](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/DescentVariety/Kronecker.lean#L82-L95) and derives a uniform countable grid t with zero constant terms. For **any** family of polynomials p in its entries, two polynomials f and g in that family agree after evaluation at t exactly when their substitutions f(p) and g(p) already agree in the polynomial ring. This follows by composing evaluation maps and using injectivity for all grid variables together. A selection of raw entries is algebraically independent exactly when its index map is injective.

**Test for an overstrong interpretation.** Take two rows a and b and two choices in each. The four sums yᵢⱼ = aᵢ + bⱼ always obey y₀₀ + y₁₁ = y₀₁ + y₁₀. The two formal polynomials are distinct, as evaluation with just the 00 variable equal to one shows even in characteristic two. This models the first elementary symmetric polynomial in a two-root block. The obstruction concerns simultaneous independence of derived parameters over different tuples. The actual call applies the independence of [Defs L31–36](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Averaging/DescentVariety/Defs.lean#L31-L36) to one transversal at a time. The four-point relation is compatible with that use.

### One functor for all the designated sequences

`Actions13.lean` assumes scalar-compatible local endomorphism actions preserving all specified paired ranks for each object. It verifies the passage from these actions to a common functor. A finite set of objects is placed inside a single biproduct. The chosen action for that one object supplies the idempotents whose splittings realize the individual summands. Composition is required at a finite stage only when the middle object is present. Every fixed middle object eventually occurs, giving full functoriality in the ultraproduct. See [Main L39–96](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Field/Brackets/Main.lean#L39-L96).

The identity pair fixes lengths. The differential on the sum of the three objects encodes both arrows of a short complex. Its paired rank and length additivity force the endpoint ranks to be full, and the composite is zero. This recovers short exactness, using [Cokernels L61–89](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Field/Brackets/Cokernels.lean#L61-L89). The proof then transfers all the designated finite resolutions through the same functor, following [DeFinetti L13–135](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Lifting/DeFinetti.lean#L13-L135).

The remaining `localModel` parameter is a genuine existence step. It asks that the family of brackets give local actions. The concrete field and slot construction of [Main L16–37](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/Field/Brackets/Main.lean#L16-L37) remains outside this check. I also did not reconstruct the geometric flatness, depth, or generic-fibre theorems from first principles. The verified polynomial and categorical steps address different parts of the lift.

## Verification record

The audit uses CogSecSkills assumption surfacing to separate required hypotheses, stronger interpretations and explicit controls. The GLN and CogSecSkills revisions matched their remote heads when checked. The GLN checkout was left unchanged.

- **28 source modules, 3,841 original lines.** Seven modules were compiled directly and 21 support the witness proof. Nine of the latter have focused imports. I checked that every non-import line matches the pinned source. The other 19 source files were checked byte for byte.
- **10 separate audit modules and 40 axiom reports.** Every listed module passed Lean and leanchecker. Each reported dependency list contains only standard axioms from propext, Classical.choice and Quot.sound. Parameters remain hypotheses. Some modules intentionally reuse declaration names and must be loaded separately. Ten warnings concern unused section variables.
- **Independent controls.** `stress13.py` uses exact fractions and binary elimination. `thirteenth_check.py` verifies hashes, logged extraction ranges, replay results, axiom reports, exact experiments and report links. The README records the build sequence. The 29 headline comparisons in the HTML appendix are inherited from the earlier audit.
- **Scope.** Replay checks Lean declarations against their imports. It does not independently reconstruct every dependency or certify the match between all formal statements and their informal motivations. There was no full clean rebuild of GLN in this round.
