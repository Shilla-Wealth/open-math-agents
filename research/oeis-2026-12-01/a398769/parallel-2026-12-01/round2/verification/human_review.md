# Independent review of the round-two proof chains

Review date: 2026-12-01. The full conjecture remains unresolved.

## Sparse fixed-edge families

The primary statement inspected is Chim (2025), Theorem 2.1, equations
(2.4)–(2.6), pp. 298–299:

https://tugraz.elsevierpure.com/ws/portalfiles/portal/92346766/1-s2.0-S0022314X24001793-main.pdf

Its degree parameter is the global degree divided by the local residue
degree. For the rational sparse fixed-edge forms both are 1; the local
ramification index is also 1. The principal-unit exponent is at most 6.
The chosen rational numbers are 7-adic units and multiplicatively
independent, and their logarithmic heights obey the stated bounds.
Thus the explicit specialization in `sparse_effective_edges.md` applies.
The cutoff follows from a monotone elementary function, not a numerical
fit. The independent checker verifies each exact exponent root modulo an
order larger than the entire permitted interval, then verifies any remaining
candidate's failure at a still-required precision.

## One 9 within 1,000 places of an edge

The primary published source inspected is Bugeaud (2018), Theorem 2.3,
pp. 318–319, quoting Yu's explicit logarithmic-form estimate:

https://www.i-repository.net/contents/osakacu/sugaku/00306126-55-2-315.pdf

The theorem allows nonzero negative rational bases, so the trailing form
with second base -1/(18*10^j-1) is within its scope. The second exponent
1 satisfies the required minimum p-adic valuation condition. Its free
parameters B_n=1 and delta=1/B meet every displayed inequality. The
leading case with exponent zero is explicitly excluded from this theorem
application and already lies below the derived cutoff.

The prefactor enlargement to 5*10^11 follows from elementary inequalities;
the product of logarithmic heights is below 12(K+1), and log T is below
log B+60. The resulting cutoff 10^15(K+1)^2 is justified by monotonicity.
There is no use of an odd-length assumption. The finite check covers all
remaining large exponents via exact order 3^58 and all small lengths 2–57.

The separately written `audit_other_certificates.py` verifies all 2,002
roots and independently reconstructs the 1,652 small decimal words. The
minimum certified root exceeds the analytic cutoff. Source and certificate
hashes are recorded in `other-certificates-audit.json`.

## One central 9

For f(X)=10X^2+18X-1, the simple root alpha=1 modulo 3 lies in Q_3;
the conjugate root is 2 modulo 3. Thus the global quadratic field has
local degree 1 at this embedding, giving D=2 and ramification index 1.
The factorization shows v_3(f(10^j))=v_3(10^j-alpha) exactly.

The global height uses the primitive polynomial's leading coefficient 10;
it is below log(20)/2. Conjugating a hypothetical multiplicative relation
with 10 proves independence because the real absolute values of the two
roots differ. The Chim parameter substitution and its explicit coefficient
bound are valid. Its cutoff j<10^14 is therefore effective.

The polynomial difference has a second factor prime to 3 on the relevant
unit class. This proves that the exact modular root is unique as a power
of 10 modulo the certified order. The independently checked root exceeds
the entire cutoff, and all sixteen smaller words have nonzero remainders.

## Central nonfinal 5 in the sparse family

For f(X)=70X^2-18X-25, the simple root alpha=6 modulo 7 lies in Q_7.
The conjugate has valuation -1. The leading coefficient's valuation 1
therefore cancels the conjugate factor's valuation exactly; for any power
of 10, v_7(f(10^j))=v_7(10^j-alpha). This cancellation is necessary and
has been checked explicitly, rather than treating both roots as units.

The global field is quadratic, with local ramification and residue degrees
1, so D=2. The principal-unit exponent is g=6. Both real roots have
absolute value below 1, giving height log(70)/2; unequal absolute values
again prove multiplicative independence by conjugation. The coefficient
enlargement to 10^8, the auxiliary maximum, and the cutoff j<10^16
all follow from the stated Chim theorem.

The factored polynomial difference has second factor always prime to 7,
so the certified root is unique modulo 7^23. Its exponent exceeds the
entire effective cutoff. The independent checker verifies the exact
order, root, full lifting trace, and all eleven small decimal words.

## Formal-status boundary

None of these analytic theorems has been imported as a Lean axiom. Their
applications are human proofs citing established published mathematics.
`EdgeNineCertificates.lean` separately kernel-checks the two endpoint
modular exclusions below 10^15, with explicit order and roots.
`CentralCertificates.lean` kernel-checks the central polynomial congruence
exclusions, the unit-factor cancellation, and all smaller required-precision
cases: 1<=j<10^14 for the central 9 and 1<=j<10^16 for the central 5.
The dependency audit is independent of either analytic theorem and of the
original target. Neither these proper subcases nor the bounded kernel
statements prove the canonical A398769 theorem.
