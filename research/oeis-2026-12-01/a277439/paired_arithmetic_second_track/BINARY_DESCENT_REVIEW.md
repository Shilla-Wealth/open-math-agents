# Independent review of overlap and the finite capacity certificate

Date: 1 December 2026. Reviewed `../binary_descent_second_track/README.md`
sections1–3 and reran its exact certificate verifier. **The corrected
statements are accepted within their stated scope.**

For the overlap product Q=a/b in lowest terms, a|K is equivalent to
K/Q being an integer. The exact union product K(Z/M)/Q is therefore an
integer under the proposed sufficient hypothesis. Its nonemptiness
argument correctly uses K>=2. All indices after the union are distinct,
odd, and below the former maximum M.

The fixed-completion limitation correctly allows p in B. For maximal
allowable overlap R containing B without p, K/Q is2D(m) when p is absent
from B and2D(m)c(p)=S(M) when p is present. If both baseline products are
nonintegral, no fixed family of completions can make this sufficient
criterion work for every unrestricted R. The note correctly emphasizes
that the chosen maximal R need not satisfy the original integrality
hypothesis; it does not refute a selection-dependent descent.

One minor arithmetic correction was identified and fixed during review.
At M=47,p=23, the single factor c(25)=175/19968 has numerator175.
The three nonempty overlap numerators for B={13,25} are therefore13,
175, and25. None divides K=9216, so the intended conclusion is unchanged.
The corrected verifier now checks these literal Fraction values.

The capacity certificate was independently inspected and rerun. Its
trial-divisor valuation recursion retains both canonical branches. Its
block-universe construction matches the stated758 blocks. The all-negative
rows with zero seed contribution force15 then1 blocks to be absent in
any integral repair. For the742 surviving blocks, every inequality uses
nonnegative integer prime weights and nonnegative integer index capacities.
Pairwise disjointness of selected blocks bounds the total used capacity
by343. The seed weighted valuation is−415, yielding the rigorous bound
−415+343=−72<0.

Consequently the finite construction cannot repair the seed to an integral
product. This conclusion follows from exact integer inequalities; it does
not rely on the numerical optimizer's infeasibility status. The verifier
passed with65 prime weights,30 capacities, no failures, and the expected
literal seed fraction186004350/21853.

The restriction to the declared block pool is essential. The certificate
is not an infeasibility proof for all binary odd sets through5001 and
does not establish the unrestricted A277439 statement.
