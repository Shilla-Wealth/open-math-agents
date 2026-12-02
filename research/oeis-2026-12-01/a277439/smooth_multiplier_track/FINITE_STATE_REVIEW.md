# Independent finite-state review and the complete `a=4,b=1` ray

2 December 2026. The coordinating researcher proposed the finite-state
construction below. This note independently checks its boundaries and
derives its first non-extremal closed form. These are written proofs and
exact symbolic checks, not a new Lean module or a solution of A277439.

## 1. Review of the finite-state construction

Fix `a=2^s`, `s>=1`, and odd `b` with `0<b<a`. Use states

    (u,z)=(1,0), or u|a, u>1, z odd, |z|<u.

There are `1+2+4+...+a=2a-1` states. For positive odd `y`, define

    f_(u,z)(y) = C((a/u)*y,(b*y-z)/u) if b*y = z (mod u),
                 0 otherwise.

The recurrence at a state has source `y=z/b` when this is a positive odd
integer. For each `epsilon=+/-1`, let `r` run over positive odd divisors
of `|z+epsilon*u|`, and let `v` run over powers of two dividing `a/u`,
retaining only `r*v>=2`. The exact transition is

    (u,z) --> (u*v,(z+epsilon*u)/r),

and at the coefficient level it contributes

    -1_(r|y) * f_target(y/r).

### Divisibility and congruence

Write the original kernel quotient as `k=r*v`, with `r` odd and `v`
a power of two. Since the kernel's coefficient is `(a/u)*y`, its
divisibility by `k` is equivalent to `r|y` and `v|a/u`. The shifted
offset is `(b*y-z-epsilon*u)/u`. On writing `y=r*y'`, its divisibility
by `k` becomes exactly

    b*y' = (z+epsilon*u)/r (mod u*v),

the target-state congruence. This also implies the original congruence.
Thus the transition neither loses a quotient nor adds an invalid one.
If the original congruence is false, every target contribution is zero.

### State boundaries

The integer `z+epsilon*u` never vanishes. For `u>1` it is odd, so its
quotient by odd `r` is odd. If `v>=2`, the new absolute offset is at
most `2u-1<u*v`. If `v=1`, then `r>=3` and the new absolute offset
is at most `(2u-1)/3<u`. For `(u,z)=(1,0)`, `r=1`, so `v>=2` and
the target is `(v,+/-1)`. Every target is therefore a listed state.

### Finite prime alphabet and rationality

Every transition factor satisfies `r<2u<=2a`, and every positive source
index satisfies `y=z/b<a`. Consequently all source indices and transition
factors have prime factors below `2a`.

This already proves the finite prime support independently by induction:
if `y` has a prime factor at least `2a`, it cannot be a source; transitions
with `r>1` reduce `y`, and transitions with `r=1` strictly increase `u`.
An induction in increasing `y`, with descending `u` at fixed `y`, gives
zero at every state for such `y`.

Let `X(m)` denote the monomial of prime-factor exponents of `m`. The
formal series `F_(u,z)=sum_y f_(u,z)(y)*X(y)` therefore use finitely many
variables. A transition contributes `-X(r)*F_target`; the source is
`X(z/b)` when eligible. Thus `(I+T)F=S` with polynomial entries.

The transitions having constant monomial are precisely **`r=1`**,
not a condition on `z`. They strictly increase `u`, so `T(0)` is
strictly upper triangular when states are ordered by `u`. Hence
`det(I+T)(0)=1`, the formal inverse exists uniquely, and all state
series are rational functions. The initial state has

    F_(1,0)=sum_(d positive odd) C(a*d,b*d)*X(d).

All parts of the proposed construction are valid with the clarification
that its constant transitions are characterized by `r=1`.

## 2. Independent solution when `a=4,b=1`

Set `x=X(3)`, `y=X(5)`, `z=X(7)`. Abbreviate the state series by

    A_+=F_(2,1), A_-=F_(2,-1),
    B_+=F_(4,1), B_-=F_(4,-1),
    E_+=F_(4,3), E_-=F_(4,-3).

Directly listing the valid transitions gives

    (1+y)B_+ + x B_- = 1,
    x B_+ + (1+y)B_- = 0,
    E_+ = x-z B_+,
    E_- = -z B_-,
    (1+x)A_+ = 1-E_+-x B_+-B_-,
    (1+x)A_- = -E_--B_+-x B_-,
    F_(1,0) = -A_+-A_--B_+-B_-.

The first two equations imply `B_++B_-=1/(1+x+y)`. Consequently
`E_++E_-=x-z/(1+x+y)`. Summing the two `A` equations and substituting
into the initial equation yields

    F_(1,0) = (x-1)/(1+x) - z/((1+x)(1+x+y)).            (1)

This agrees with the coordinating researcher's separate derivation.

### Complete coefficient classification

For positive odd `d`, write `R(d)=C(4d,d)`. Equation (1) gives

    R(1) = -1,
    R(3^i) = 2*(-1)^(i-1),                         i>=1,
    R(7*3^i*5^j) = (-1)^(i+j+1)*binom(i+j+1,j+1), i,j>=0,
    R(d) = 0 in every other case.

Indeed the coefficient of `x^i*y^j` in
`1/((1+x)(1+x+y))` is

    (-1)^(i+j) * sum_(h=0..i) binom(h+j,j)
      = (-1)^(i+j) * binom(i+j+1,j+1).

This is an exact description of every multiplier, not a finite range
calculation. Reflection gives the same result for `C(4d,-d)`.

For use with the general multiplier theorem, the individual branch series
are also rational. With `D=(1+y)^2-x^2`, they are

    sum_d G_+(d)X(d) = -(1+x+y+x*z)/((1+x)*D),
    sum_d G_-(d)X(d) = (1-x)/(1+x)
                       + ((1+y)(1+z)+x)/((1+x)*D).

Their sum is minus (1), as required. Unlike `R`, the two branch series
can be nonzero and opposite; for instance `G_+(5)=1`, `G_-(5)=-1`.

## 3. Independent check of the divisor-sum zero classification

Let `H(u)=sum_(d|u)R(d)` for positive odd `u`, and put

    alpha=v_3(u), beta=v_5(u), gamma=v_7(u).

Prime factors other than `3,5,7` do not affect `H`. If `gamma=0`,

    H(u)=(-1)^(alpha+1).

If `gamma>=1`, its value is

    H_(alpha,beta) = (-1)^(alpha+1)
      + sum_(i=0..alpha,j=0..beta)
          (-1)^(i+j+1)*binom(i+j+1,j+1).               (2)

The coordinating researcher supplied the following four parity forms;
they have been independently checked by pairing adjacent rows and columns
and applying Pascal's identity:

    H_(2r,2s) = -2-r
      - sum_(k=1..r,l=1..s) binom(2k+2l-1,2l),

    H_(2r,2s+1) = -1
      + sum_(k=1..r,l=0..s) binom(2k+2l,2l+1),

    H_(2r+1,2s) = r+2
      + sum_(k=0..r,l=1..s) binom(2k+2l,2l),

    H_(2r+1,2s+1) = 1
      - sum_(k=0..r,l=0..s) binom(2k+2l+1,2l+1).

For example, the `2x2` block with row indices `2k-1,2k` and column
indices `2l-1,2l` in (2) is exactly
`-binom(2k+2l-1,2l)`. The zero row contributes zero in each positive
column pair; the zero column contributes minus one per positive row
pair. Adding its corner and the initial minus one gives the first form.
The other three forms use the other three choices of paired row/column
parity and the same Pascal cancellation.

The first form is strictly negative. The second is minus one when
`r=0`, and is positive when `r>=1` because its first summand is two.
The third is positive. In the fourth, the first summand is one and all
others are positive, so zero occurs exactly when `r=s=0`. Therefore

    H(u)=0  iff  v_3(u)=v_5(u)=1 and v_7(u)>=1.          (3)

## 4. The exact odd-multiplier cancellation list

For odd `u>1`, the general multiplier theorem gives the same coordinate
for both root orientations:

    F_0=H(u)-R(u).

Its complete zero classification is

    F_0=0 iff
      u is 21 or 63,
      or v_3(u)=v_5(u)=1, v_7(u)>=1, and u!=105.        (4)

### Cases outside the mixed supported ray

If `R(u)=0`, (3) applies directly. Among the numbers in (3), the only
one with `R(u)!=0` is `u=105`. If `u=3^alpha`, `alpha>=1`, then
`H-R=(-1)^alpha`, which never vanishes.

It remains to consider `u=3^alpha*5^beta*7`. If `alpha=0`, direct
summation gives `H-R=-1` for even `beta`, and `-2` for odd `beta`.
If `beta=0`, direct pairing gives

    H-R=(-1)^(alpha+1)*(1-ceil(alpha/2)),

whose only zero exponents are `alpha=1,2`, giving `21,63`.

### Strict bound for `alpha,beta>=1`

In the remaining cases,

    |H_(alpha,beta)| < binom(alpha+beta+1,beta+1)=|R(u)|. (5)

Here is a combinatorial proof that controls the additive constants in
all four parity formulas. Put `A=alpha`, `B=beta+1`; a binomial term
`binom(i+j,j)` counts paths of east/north steps ending at `(i,j)`.
All the terms in each parity sum satisfy

    0<=i<A, 0<=j<B, i=A-1 (mod2), j=B-1 (mod2).

Map such a path to one ending at `(A,B)` by appending

    E N E^(A-i-1) N^(B-j-1).

This map is injective over all allowed endpoints and paths. If its final
north run is odd, then `i=A-1`, and its length is `B-j`, recovering
`j`. If the final north run is even (possibly zero), its length is
`B-j-1`; the preceding east run is the positive even length `A-i-1`.
These recover `i,j` and hence the original path. Thus every indicated
binomial sum is bounded by the number `binom(A+B,B)` of all target paths.

For odd/even exponent parities `(alpha,beta)=(even,odd)` or `(odd,odd)`,
the displayed `H` formulas are respectively `S-1` or `1-S`, with
`S>=1`, so injection alone gives (5).

If the exponent parities are `(odd,even)`, fold the constant
`r+1` into the sum as its `j=0` row. Then `H=S+1`, and `B` is odd
and at least three. The two paths `N^B E^A` and `N E^A N^(B-1)`
are outside the image: an even final north run followed backwards by
an east run of length `A` would require `i=-1`. Therefore
`S<=binom(A+B,B)-2`, proving (5).

If both exponents are even, fold the constant `r` into the `j=0` row.
Then `|H|=S+2`; now `A>=2` is even and `B>=3` is odd. In addition
to those two omitted paths, `E^(A-1) N^B E` is also omitted: its final
north run is zero and its last east run has odd length one. These three
paths are distinct. Thus `S<=binom(A+B,B)-3`, again proving (5).

This proves the strict bound and completes the cancellation classification.

## 5. Translation back to canonical prime coordinates

For odd `L>1`, signs `sigma,epsilon`, prime `p>4L`, and

    n=L*(4p+sigma)+epsilon,

the complete denominator p-coordinate is `H(L)-R(L)`. The bound `p>4L`
suffices by the central-offset support argument with `a=4,|b|=1`.
Consequently every such root is excluded unless its multiplier belongs
to the exact cancellation list (4). The listed cancellations concern one
coordinate only and do not give original-conjecture counterexamples.

In particular, every root

    n=3^r*(4p+sigma)+epsilon, r>=1, p>4*3^r,

is excluded, with denominator p-coordinate `(-1)^r`.

The finite-state and explicit-ray work still does not supply an allowed
representation of every original input or rule out all simultaneous
coordinate cancellations.

## 6. Independent review of the extension to arbitrary `a`

The coordinating researcher subsequently proposed removing the dyadic
restriction. This strengthening is also valid, with the following precise
conditions.

Fix any `a>=2` and integer `b` with `0<b<a` and `gcd(a,b)=1`. Use the
state `(1,0)`, together with

    u|a, u>1, |z|<u, gcd(z,u)=1.

Now let `y` range over **all positive integers**, and define the same
kernel value when `b*y=z (mod u)` and `gcd(y,u)=1`, zero otherwise.
The second eligibility condition is redundant given the first and the
coprimality assumptions, but is helpful in stating the proof.

In the transition construction, `r` is now any positive divisor of
`|z+epsilon*u|`, and `v` is any positive divisor of `a/u`. Keep `rv>=2`
and retain only targets

    (u*v,(z+epsilon*u)/r)

whose offset is coprime to `u*v`. These are precisely the valid states.
The source is `X(z/b)` whenever `z/b` is a positive integer.

### Unique quotient decomposition

Given an actual kernel quotient `k`, set

    r=gcd(y,k), v=k/r, y'=y/r.

Then `gcd(y',v)=1`, and `k|(a/u)y` implies `v|a/u`.
Eligibility gives `gcd(y',u)=1`, so `gcd(y',uv)=1`. The shifted-offset
divisibility gives `r|(z+epsilon*u)` and the target congruence

    b*y'=(z+epsilon*u)/r (mod uv).

Since `uv|a` and `gcd(a,b)=1`, this proves that the target offset is
coprime to `uv`. The offset bounds from section 1 still hold: when
`v=1`, one now only knows `r>=2`, but `(2u-1)/2<u` is sufficient.

Conversely, take a retained transition and an eligible target input `y'`.
Set `y=r*y'`, `k=r*v`. Multiplying the target congruence by `r` proves
both the original congruence and shifted-offset divisibility. Also
`r|z+epsilon*u` implies `gcd(r,u)=1`. Target eligibility then gives
original eligibility and

    gcd(y,k)=r*gcd(y',v)=r.

Thus every quotient is represented once and only once. The coprime-state
filter is essential: without it, different choices of `r,v` could count
the same original quotient.

The state count is still

    1+2*sum_(u|a,u>1) phi(u)=2a-1.

Every `r<2u<=2a`, every positive source is less than `a`, and the constant
transitions `r=1` strictly increase `u`. Therefore the finite-prime
induction and rational formal-series proof in section 1 apply without
change. The initial series is now

    sum_(d>=1) C(a*d,b*d)*X(d),

over all positive multipliers, and is rational in primes below `2a`.

### A separate non-dyadic example

For `a=3,b=1`, use variables `x=X(2)`, `z=X(5)`. Write
`B_+=F_(3,1)`, `B_-=F_(3,-1)`, `E_+=F_(3,2)`, `E_-=F_(3,-2)`.
The five-state system is

    E_+=x-z B_+, E_-=-z B_-,
    (1+x^2)B_+ + x B_- + x E_+ = 1,
    (1+x^2)B_- + x B_+ + x E_- = 0,
    F_(1,0)=-B_+-B_-.

It follows independently that

    sum_(d>=1) C(3d,d)X(d) = (x^2-1)/(1+x+x^2-x*z).

The possible prime-three variable disappears from the result. This
example tests the genuinely non-dyadic extension; it is not inferred
from the dyadic special case.
