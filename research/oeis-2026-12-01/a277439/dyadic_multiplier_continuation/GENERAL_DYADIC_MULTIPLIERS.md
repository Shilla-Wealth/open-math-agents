# Arbitrary dyadic offsets and an all-parity nonvanishing family

2 December 2026. These are written deductions from the checked global
centered-kernel identity and the reviewed odd-coefficient support theorem.
They are not new Lean theorems. A277439 remains open.

## 1. Definitions

The centered kernel satisfies reflection `C(A,-B)=C(A,B)` and

    C(A,B) = 1_(B=0)
             - sum_(k>1, k|A, k|B-1) C(A/k,(B-1)/k)
             - sum_(k>1, k|A, k|B+1) C(A/k,(B+1)/k).

Fix `a=2^s`, `s>=1`, and an odd integer `b` with `|b|<a`.
For positive odd `d,u`, define

    R(d) = C(a*d,b*d),
    H(u) = sum_(d|u) R(d),
    G_delta(u) = sum_(1<=j<=s, 2^j | b*u+delta)
                     C(a*u/2^j,(b*u+delta)/2^j),  delta=+/-1.

For `L=2^t*u>1`, with `u` odd, and `epsilon=+/-1`, put

    F_t = -C(a*2^t*u,b*2^t*u+epsilon),
    J = 1_(u=1 and b=-epsilon).

The values `R,H,G` depend on `a,b`, which remain fixed.

## 2. The exact multiplier formula

For every such choice,

    t=0 (u>1):   F_0 = H(u)-R(u),
    t odd:       F_t = J-G_(-epsilon)(u),
    t>=2 even:   F_t = H(u)+G_(-epsilon)(u)-J.

This reduces every power of two in the multiplier to its parity, for an
arbitrary primitive odd offset. It is a coordinate identity, not a
nonvanishing assertion about every offset.

### Proof

For any positive even `d`, `C(a*d,b*d)=0`: its offset is nonzero even,
and both gcds are one. An odd prime of `a*d` divides `d` and therefore
cannot divide `b*d+/-1`; the prime two cannot divide either odd shift.

For odd `u`, the same odd-prime argument shows that the only quotient
terms for `C(a*u,b*u)` are powers of two. Since `b*u` is nonzero,

    R(u) = -G_-(u)-G_+(u).                              (1)

At the root offset `L*b+epsilon`, one shifted offset is `L*b`. Its gcd
with `L*a` is exactly `L`, since `gcd(a,b)=1`. The other is
`L*b+2*epsilon`, whose gcd with `L*a` has no odd prime factor. For odd
`L=u>1` the latter gcd is also odd and hence one. The own-branch sum is
the sum over proper divisors of `u`, giving `F_0=H-R`.

For the auxiliary boundary `u=1,t=0`, `b+epsilon` is even. The power-of-two
coefficient `C(a,b+epsilon)` is zero unless the offset is zero, when it
is one. Hence `F_0=-J`. Both boundary cases can be written

    F_0 = H-R-J.                                       (2)

For `t>=1`, every odd divisor of `u` is a proper divisor of `L` and all
even-ray terms vanish. The entire own branch is therefore `H`.
For `t>=2`, the opposite shift has two-adic valuation exactly one,
so its sole quotient is two. Consequently

    F_t=H-F_(t-1).                                     (3)

For `t=1`, the opposite quotient two contributes `-F_0`. Its quotients
`2^(j+1)`, `1<=j<=s`, contribute exactly `G_epsilon(u)`; this includes
every eligible quotient, without a support approximation. Thus

    F_1 = H-F_0+G_epsilon
        = R+J+G_epsilon
        = J-G_(-epsilon),

using (1) and (2). Iterating (3) proves the formula.

For the extremal offset `b=sigma*(a-1)`, the saved ray proof gives
`G_(-epsilon)=-R(u)*1_(epsilon=sigma)`. Substitution recovers the
previous complete extremal-ray formula, including its `J` exception.

## 3. When this is the complete prime coordinate

Let `p` be prime, `A=L*a`, `B=L*b+epsilon`, and `n=A*p+B`.
Always `0<|B|<A`. If

    p >= A+|B+1|,

then the global valuation formula has one first-source alias and no
higher source, so

    v_p(D(n-1)D(n+1)) = F_t,   v_p(c(n)) = -F_t,
    p does not divide n.

There is a useful broader central-offset condition. If

    |b| <= a/2-1  and  p>A,

the same equalities hold. Indeed

    |B| <= L*(a/2-1)+1 <= A/2-1.

The three-alias theorem permits only `A-1,A,A+1`. Each adjacent offset
has magnitude at least `p-|B|>=A/2+2`. But the odd support endpoints
of `A-1` and `A+1` are at most `A/2-1` and `A/2`, respectively.
Both adjacent coefficients vanish. As before, `n<p^2` and `p` does
not divide `n` follow from `p>A` and `0<|B|<A`.

## 4. A family with no multiplier-parity exception

**Theorem.** For every integer `t>=0`, signs `sigma,epsilon` in `{+1,-1}`,
and prime `p>40*2^t`, set

    n = 5*2^t*(8*p+3*sigma)+epsilon.

Then `c(n) != n`. There is no restriction on the primality or
factorization of the opposite neighbor.

More precisely, let `eta=sigma*epsilon`. The full denominator
valuation at `p` is

| Multiplier exponent | eta=+1 | eta=-1 |
| --- | ---: | ---: |
| t=0 | 2 | 2 |
| t odd | 2 | -1 |
| t>=2 even | 1 | 4 |

In particular it never vanishes.

### Proof

First take `sigma=+1`, so `a=8,b=3,u=5`. The defining kernel recurrence
gives the following exact small values:

    C(8,3)=2, C(40,15)=1,
    C(20,7)=-2, C(20,8)=0, C(10,4)=1, C(5,2)=0.

For transparency, `C(20,7)=-C(10,3)-C(10,4)-C(5,2)=-2`, since
`C(10,3)=C(10,4)=1` and `C(5,2)=0`. Also
`C(40,15)=-C(20,7)-C(20,8)-C(10,4)-C(5,2)=1`.
The remaining base values follow immediately from the displayed gcd
recurrence, with `C(2,1)=C(4,1)=C(5,1)=-1`.

It follows that

    R(5)=1, H(5)=C(8,3)+C(40,15)=3,
    G_-(5)=C(20,7)=-2,
    G_+(5)=C(20,8)+C(10,4)+C(5,2)=1,
    J=0.

Section 2 now gives the table for `sigma=+1`. Since `|b|=3=a/2-1`,
section 3 identifies it with the complete p-coordinate under the single
bound `p>A=40*2^t`. Reflection of `C` replaces `epsilon` with
`sigma*epsilon` when `sigma=-1`, proving the table in every orientation.
The table is nonzero and `p` does not divide `n`, so `c(n)` cannot equal
`n`.

The family includes the actual H2 input `n=2376`, obtained from
`t=0,p=59,sigma=epsilon=+1`. Its neighbors are `2375=5^3*19` and the
prime `2377`; the denominator's `59`-coordinate is two. This is one
example already inside the earlier finite verification interval, not
new original-conjecture coverage.

## 5. Consequence of the separate smooth-multiplier path lemma

The coordinating researcher's `smooth_multiplier_track` proves the
following source-path statement, which was independently checked in this
review: if a prime `q>=2a` divides `u`, there is no path from the kernel
state `(a*u,b*u)` to a central source. This is stronger than the vanishing
of its signed coefficient.

Every summand in either `G_delta(u)` is one first-edge subtree of that
state. Any source path in such a subtree would prepend to a prohibited
source path. Therefore all those summands vanish individually, and

    R(u)=G_-(u)=G_+(u)=0.

Let `u_<` be the divisor of `u` containing, with their full multiplicities,
exactly the primes less than `2a`. The same lemma applied to every divisor
containing a larger prime gives `H(u)=H(u_<)`. Because `u>1`, `J=0`.
The exact multiplier formula consequently becomes

    F_t = H(u_<) if t is even (including zero),
    F_t = 0      if t is odd.

This is a full classification under the earlier prime-isolation guards;
the odd-exponent zero is an actual loss of this coordinate, not an omitted
term or a claim that the whole denominator is one.

For the family in section 4, take `u=5v`, where `v>1` and every prime
factor of `v` is at least 17. Then `u_<=5` and `H(u_<)=3`. Therefore

    n=5*2^t*v*(8p+3*sigma)+epsilon,  p>40*2^t*v,

has denominator p-valuation three for every even `t`, and zero for every
odd `t`. Combining the even cases with section 4 when `v=1` proves:

> For every `k>=0`, positive integer `v` having no prime factor below 17
> (including `v=1`), signs `sigma,epsilon`, and prime `p>40*4^k*v`, the
> input `n=5*4^k*v*(8p+3*sigma)+epsilon` satisfies `c(n)!=n`.

The extension in this section depends on the separate general source-path
proof, in addition to the multiplier argument proved here.

## 6. Scope

The arbitrary-offset formula generalizes the multiplier calculation,
and the displayed family proves nonvanishing for all multiplier parities.
Neither result supplies an allowed representation of every remaining H2
input. Many other choices of `a,b,u` yield zero `H-R` or zero branch sums.
No simultaneous full-coordinate obstruction is claimed.

`audit.py` checks the small kernel values independently using Laurent
polynomials, checks the general identity at a fixed finite parameter set,
and checks the complete valuation family against the original recurrence.
The all-parameter result rests on the proof above, not on these checks.

The saved run passed 6,560 independent polynomial-coefficient comparisons,
5,580 general multiplier comparisons, 24 complete canonical-valuation
comparisons, eight literal rational comparisons, and seven fixed rough-
branch checks. Some checks reuse parameter cases. These counts do not
describe distinct original inputs or an enlarged consecutive interval.
