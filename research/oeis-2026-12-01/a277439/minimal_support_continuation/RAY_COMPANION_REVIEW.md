# Independent review of the companion-prime repair and covering obstruction

2 December 2026. Reviewed
[the companion note](../ray_independent_continuation/README.md),
[its ray review](../ray_independent_continuation/RAY_REVIEW.md), and
[the original multiplier theorem](../dyadic_ray_multiplier_track/README.md).

**Accepted with the stated hypotheses and scope.** The conditional
companion-prime theorem is valid. The covering system prevents every
odd-step companion from being prime for an explicit progression, and a
certified member produces an actual H2 input with a prime opposite
neighbor. The example remains a nonunit, detected by a different prime.
Neither the existence of a prime companion in general nor A277439 is proved.

## 1. Conditional repair: parity, size, and the actual child

The reviewed half-slope theorem applies to odd \(L>1\), prime \(p>2L\),
and
\[
d=2p+\sigma,\qquad n=Ld+\epsilon,\qquad \sigma,\epsilon=\pm1.
\]
Its complete denominator coordinate is either \(-1\) or zero, and
depends on \(L=3^e h\), \(3\nmid h\), exactly as stated:

- For \(h=1\), a zero means \(e\) is positive and even, hence \(e\ge2\).
- For \(h>1\), a zero means \(e\) is odd, hence \(e\ge1\).

Both cases force \(3\mid L\) and \(L/3>1\). Thus \(3d\) really is a
proper child of the same neighbor; the argument is not using an
unselected auxiliary column.

If \(q=3p+2\sigma\) is prime, then \(3d=2q-\sigma\), and
\[
n=(L/3)(2q-\sigma)+\epsilon.
\]
The new multiplier is odd and greater than one, and
\(q\ge3p-2>2(L/3)\). Removing a single factor of three changes the
parity of \(e\) while leaving \(h=1\) versus \(h>1\) unchanged.
The complete-coordinate table therefore changes the zero to \(-1\).
This reasoning is independent of both signs.

The residual modulo \(q\) is \(-(L/3)\sigma+\epsilon\).
Its absolute value lies between 1 and \(L/3+1<q\), so \(q\nmid n\).
Consequently \(v_q(c(n))=1\) and \(v_q(S(n))=-1\), exactly as claimed.

For an odd step \(j\), the formula
\[
p_j=(3^j d-(-1)^j\sigma)/2
\]
gives a positive odd integer. The successive relation
\(p_{j+1}=3p_j+2(-1)^j\sigma\) makes the size bound immediate.
No primality of the intervening companions is required. If the selected
odd-step \(p_j\) is prime and \(L/3^j>1\), the same parity proof applies.

For \(L=3^e\) in the zero class, \(j=e-1\) is odd and its selected
child is \(m/3\), \(m=Ld\). Since \(m\) is odd and divisible by three,
this is the maximum child on its branch. The other odd neighbor has no
factor three, so if composite its maximum child is at most
\((m+2)/5<m/3\); if prime it has no children. The claimed maximum is
therefore a maximum of the complete support, not just the owning branch.

The earlier ray review correctly distinguishes a zero adjacent alias
coefficient from an ineligible alias index. The companion theorem uses
the resulting full-coordinate identity and does not drop those aliases.

## 2. The covering is an infinite argument

The four CRT residues
\[
p\equiv1\pmod5,\quad12\pmod{13},\quad5\pmod7,\quad24\pmod{73}
\]
combine to \(p\equiv22216\pmod{33215}\).
For
\[
Q_k=(3(2p+1)9^k+1)/2,
\]
the asserted proper divisors follow from the exact modular periods:

| Divisor | Period of 9 used | Covered exponent class |
|---:|---:|---|
| 5 | 2 | \(k\equiv0\pmod2\) |
| 13 | 3 | \(k\equiv1\pmod3\) |
| 7 | 3 | \(k\equiv2\pmod3\) |
| 73 | 6 | \(k\equiv3\pmod6\) |

Each listed power of 9 is one modulo its divisor, and substitution at
the displayed exponent class gives a zero numerator. Since the moduli
are odd, division by two preserves divisibility.

The class cover is complete modulo 6. Equivalently, even exponents
use 5; odd exponents use the two mod-3 classes unless divisible by
three, in which case they are 3 modulo 6 and use 73. The verified
periods extend this cover to every \(k\ge0\); this is not a finite
search offered as an infinite claim.

Every positive representative \(p\) of the progression is at least
22216, so \(Q_k\ge3p+2>73\). Each indicated divisor is proper.
The note correctly makes no general prime-existence assertion about
the progression; only one specific prime member is needed.

## 3. Large H2 member and the independent nonunit coordinate

The exact audited values are
\[
\begin{aligned}
p&=9845446441, & L&=59049=3^{10},\\
d&=3^{10}\cdot31^2\cdot347=2p+1,\\
m&=3^{20}\cdot31^2\cdot347, &
n&=m+1=1162727533848268.
\end{aligned}
\]
The three large primes \(p,n+1,\ell\), with
\(\ell=2981352650893\), were independently certified. The displayed
factorization of the composite lower neighbor is exact, and each of
\(3,31,347\) has square below \(n+1\). The other neighbor is prime.
This is therefore an actual H2 root with \(p>2L\).

The progression residue is correct. The five available odd-step
companions \(j=1,3,5,7,9\) have proper factors supplied by the covering.
The last selected child is \(m/3\). Thus the example defeats prime
availability even at the actual maximum endpoint.

For the nonunit witness,
\[
m/3=130\ell-1,\qquad n=390\ell-2,\qquad n<\ell^2.
\]
The complete first-source interval contains only coefficient 390.
For \(p\), it contains only coefficient 118098. Independent forward
Laurent polynomial computation gives
\[
C(118098,59050)=0,\qquad C(390,-2)=4,\qquad C(130,-1)=-4.
\]
The last two values also verify the note's shorter boundary
calculation \(C(390,-2)=-C(130,-1)\).

Since neither prime divides \(n\), the full denominator coordinates are
\[
v_p(S(n))=0,\qquad v_\ell(S(n))=-4.
\]
The example is a failure of universal companion-prime availability,
not a counterexample to the original conjecture.

## 4. Verification method and limits

Run from the repository root:

~~~sh
python research/oeis-2026-12-01/a277439/minimal_support_continuation/review_ray_companions.py
~~~

The independent verifier imports none of the reviewed ray implementation.
It uses only the Python standard library and checks:

- All nine nontrivial full-factorization Lucas certificates in ascending
  order, with 17 terminal primes proved by exhaustive trial division.
- Product reconstruction of every \(N-1\), the modular power condition,
  and every required gcd condition. The full-factorization criterion
  forces the multiplicative order modulo each prime divisor of \(N\)
  to contain every prime power in \(N-1\), and hence forces \(N\) prime.
- The CRT solution, four modular periods, full residue cover, and proper
  factors of all five available odd-step companions.
- The H2 factorization, the two complete source intervals, and the
  two full coordinates through forward Laurent polynomials
  \[
  P_a(z)=1-(z+z^{-1})\sum_{\substack{d\mid a\\d<a}}P_d(z^{a/d}).
  \]
  This differs from the reviewed recursive scalar kernel evaluator.

The resulting polynomials have 98435 nonzero terms for \(a=118098\)
and 239 for \(a=390\). This is a coordinate audit of one fixed example,
not an expansion of its full rational denominator. Results are saved
in ray_companion_review_checks.json. Every assertion passed.

The conditional companion repair still requires an actual prime
companion. The covering example rigorously blocks the assertion that
one must exist on this chain. It does not rule out other coordinates,
other forms of descent, or a global proof.
