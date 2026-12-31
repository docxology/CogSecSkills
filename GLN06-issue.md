## Clarify normalization at s = 1 in Selberg.RiemannHypothesis

I found a small ambiguity in [SelbergClassDefs L18–40](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/LFunctions/Growth/SelbergClassDefs.lean#L18-L40) and [Challenge L23753–23778](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L23753-L23778). Is the zero condition intended to certify the chosen pole-clearing exponent as well as the represented L-function?

For L(s) = 1 take a(1) = 1 with the remaining coefficients zero, Q = ω = 1, empty gamma data and zero Euler logarithm. Both (m, entire) = (0, 1) and (1, s−1) satisfy the record. The functional equation compares the same quotient on the open strip. The first record satisfies `Selberg.RiemannHypothesis` and the second fails at s = 1.

More generally, replacing (m,E) with (m+1,(s−1)E) preserves the record and always fails this zero test. I checked both statements in Lean 4.34.1. For presentations with equal series and gamma data, the test is invariant if both stored functions are nonzero at one.

A short note about the normalization, or a separate normalized interface, would help prevent accidental reuse. [SelbergClassMembership L24–105](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Clauses/LFunctions/Growth/SelbergClassMembership.lean#L24-L105) already has the relevant protection through the completion and its zero condition. I found no failure of that theorem or of the ordinary Riemann hypothesis statement.
