# Boundary transfer for arbitrary primitive slopes

2 December 2026. The coordinating researcher proposed the identity and
the non-dyadic application below. This note independently verifies them
from the canonical centered-kernel recurrence. The finite-state theorem
used here was independently reviewed in `FINITE_STATE_REVIEW.md`.
These are written proofs, not new Lean certificates or a solution of
A277439.

## 1. Formal arithmetic series

Fix `a>=2`, `0<b<a`, and `gcd(a,b)=1`. For each positive integer `d`,
write `X(d)` for its prime-exponent monomial. Products of these formal
series mean Dirichlet convolution: each individual coefficient is a
finite sum over divisors. No analytic convergence claim is needed.

Define

    R = sum_(d>=1) C(a*d,b*d) X(d),
    Zeta = sum_(d>=1) X(d),
    Y_epsilon = sum_(d>=1) C(a*d,b*d+epsilon) X(d),
    x2=X(2), epsilon in {+1,-1}.

Let `F_(u,z)` denote the interior-state rational series from the general
finite-state theorem, and let `J=1` if `b=1,epsilon=-1`, zero otherwise.
The complete boundary identity is

    (1+x2) Y_epsilon
      = J - (Zeta-1) R
          - sum_(v|a, v>=3 odd) F_(v,-2*epsilon)
          - x2 * sum_(v|a, v>=2) F_(v,-epsilon).         (1)

All states displayed in these sums are valid: an odd `v>=3` has
`gcd(2,v)=1` and `2<v`, while every `v>=2` admits the coprime offset
`+/-1`.

## 2. Exact quotient partition

At `(A,B)=(ad,bd+epsilon)`, one shifted offset is `bd`. Its gcd with
`ad` is exactly `d`. Its full quotient contribution is therefore

    sum_(e|d,e<d) C(a*e,b*e) = H(d)-R(d),

where `H=Zeta*R` denotes the divisor sum. The source at `B=0` occurs
only for `d=1,b=1,epsilon=-1`, yielding the constant `J`.

For the opposite shifted offset `bd+2*epsilon`, take an actual quotient
`k>1` and put

    r=gcd(d,k), v=k/r.

Because `r|d` and `r|bd+2*epsilon`, necessarily `r|2`, so `r=1` or
`r=2`. Also `v|a` and `gcd(d/r,v)=1`, by the same unique quotient
decomposition as the general finite-state theorem.

### The `r=1` terms

Here `k=v`, and its child is the state

    C((a/v)d,(bd+2*epsilon)/v) = f_(v,-2*epsilon)(d).

Target congruence and `gcd(d,v)=gcd(b,v)=1` force `v` to be odd.
Since `k>1`, this is exactly the first interior sum in (1).

Conversely, an eligible input to such an odd coprime state has
`gcd(d,v)=1`; it reconstructs the unique original quotient with `r=1`.

### The `r=2` terms

Now `d=2y`, `k=2v`, and the child is

    C((a/v)y,(by+epsilon)/v).

For `v=1` this is the boundary value `Y_epsilon(y)`. For `v>=2` it is
the interior state `f_(v,-epsilon)(y)`. Target eligibility ensures
`gcd(y,v)=1`, and therefore `gcd(2y,2v)=2` exactly. Thus this accounts
for each opposite quotient once, with no overlap with the `r=1` terms.

Summing the recurrence in `d` gives

    Y_epsilon = J-(Zeta-1)R
      - sum_(v|a,v>=3 odd) F_(v,-2*epsilon)
      - x2*Y_epsilon
      - x2*sum_(v|a,v>=2) F_(v,-epsilon),

which is (1).

## 3. Exact dependence on primes outside the finite alphabet

Let `P` be the primes below `2a`. The interior-state theorem says that
`R` and every displayed `F` are rational series in these finitely many
variables. Since `2` belongs to `P`, division by `1+x2` preserves this
property. Equation (1) therefore has the form

    Y_epsilon = A_epsilon + Zeta*B,
    B = -R/(1+x2),

where `A_epsilon,B` are rational series supported on `P`.

Write `d=d_small*w`, where `d_small` contains exactly the prime factors
below `2a`, with their multiplicities, and `w` contains the other prime
factors. For fixed `d_small`, the value at `w>1` is independent of the
values, exponents, and number of these larger prime factors. It is also
independent of `epsilon`, because the only term containing them is
`Zeta*B`, which has no sign parameter. The case `w=1` retains the
additional coefficient from `A_epsilon` and must be kept separate.

In particular, putting `F(d)=-C(ad,bd+epsilon)` and `t=v_2(d_small)`,
the exact outside-prime formula for `w>1` is

    F(d) = sum_(j=0..t) (-1)^j H(d_small/2^j).           (2)

Indeed `B=-R/(1+x2)` and the geometric expansion of `1/(1+x2)` is
locally finite on each integer coefficient. Expanding the divisor sums
in (2) and reversing the finite summations gives the equivalent formula

    F(d) = sum_(0<=e<=t, e=t mod2)
             sum_(v | oddpart(d_small)) R(2^e*v).       (3)

The inner alternating tail is one when `e` has the parity of `t`, and
zero otherwise. Both formulas include all divisors and all even layers.

For dyadic `a`, the odd-divisor sum in (1) is empty, `R` vanishes at even
arguments, and the remaining interior sum is the earlier signed branch
series `G_epsilon`. Taking powers-of-two coefficients reproduces the
previous odd/even multiplier formulas exactly.

## 4. A non-dyadic family with an exact mod-three classification

For `a=3,b=1`, the independently derived five-state rational function is

    R = (x^2-1)/(1+x+x^2-x*y), x=X(2), y=X(5).

It involves no prime-three variable. Take

    d=2^t*3^alpha*w,
    t,alpha>=0,
    w>1 with every prime factor at least 7.

Here `5` does not divide `d`, and the larger-prime part is nonempty.
Applying (2), or (3), at `y=0` gives the one-variable generating series

    R(x,0)/(1-x^2)
       = -1/(1+x+x^2)
       = -(1-x)/(1-x^3).

Consequently, for either sign `epsilon`,

    -C(3d,d+epsilon) = -1 if t=0 (mod3),
                       1 if t=1 (mod3),
                       0 if t=2 (mod3).                (4)

The exponent `alpha`, and the values and exponents of the prime factors
of `w`, do not affect this value. Reflection gives the same result with
`d` replaced by `-d` in the offset, so both primitive slope orientations
are covered.

### Translation to actual original inputs

Let `p>6d` be prime and `sigma,epsilon` be independent signs. Set

    n=d*(3p+sigma)+epsilon.

Write `A=3d`, `B=sigma*d+epsilon`. Because `d>=7`, the stated bound
implies

    p >= A+|B+1|, 0<|B|<A<p, n<p^2.

Thus the global valuation formula has a single first-source alias,
no higher source, and `p` does not divide `n`. The complete denominator
valuation is exactly the value in (4), independent of both signs.
Therefore every such root with `t` not congruent to two modulo three
satisfies `c(n)!=n`.

When `t=2 (mod3)`, equation (4) proves only that this particular prime
coordinate vanishes. It does not assert that any other coordinate
vanishes, or that the original fixed-point equality holds.

## 5. Verification

`boundary_transfer_audit.py` independently checks the coefficient-level
identity against the centered-kernel recurrence for fixed coprime slopes,
including `a=3,4,5,6`. It checks the outside-prime formula with several
distinct larger-prime parts, then checks the non-dyadic family against
the original canonical prime-valuation recurrence, including all four
sign choices and a declared zero-coordinate case. A subset is also
checked with literal rational arithmetic.

These tests support the written all-parameter argument. They do not
extend a consecutive original-conjecture verification interval or
establish the unrestricted global noncancellation claim.

The saved run passed 7,230 coefficient-level boundary identities, 720
outside-prime comparisons, 32 complete canonical prime-valuation checks,
and eight literal rational checks. The canonical cases include the zero
coordinate at `t=2`; that case is recorded without a nonvanishing claim.
