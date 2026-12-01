# An exceptional prime-square H2 input and an exact complementary witness

Date: 1 December 2026. **A277439 remains unsolved.** This note closes one
proposed shortcut for the exceptional square family and completely
certifies a different prime witness at the same individual input. It
supplies no unrestricted theorem for that family or for A277439.

## 1. The exceptional parameter family

The reviewed near-square divisor-product formula in
[`SQUARE_OFFSET_PRODUCT_REVIEW.md`](../cofactor_coupling_track/SQUARE_OFFSET_PRODUCT_REVIEW.md)
proves, for prime p>=5,

    S_p(p^2+1) = 1 + 1_(3 divides p+1) J((p+1)/3),

where J(2^r)=(-1)^r and J is zero at other positive integers. Therefore
the own-prime denominator coordinate vanishes exactly when

    p = 3*2^r - 1,   r odd and positive.

This characterization is the starting point, not a new result claimed
by this note. If p>5 is prime, reduction modulo 5 forces r=3 mod 4:
when r=1 mod 4 the proposed p is divisible by 5.

The initial exceptional primes p=23 and p=383 are already in H1 at the
original root p^2+1, because the upper neighbor has a sufficiently large
prime factor. That observation does not extend to every exceptional
prime beyond 5.

## 2. Exact failure of the automatic-H1 shortcut

Set

    r = 43,
    p = 3*2^43 - 1 = 26388279066623,
    n = p^2 + 1 = 696341272097973628072624130.

The integer p is prime. Exhaustive trial division tests all odd divisors
from 3 through 5,136,951; the integer square-root bound is 5,136,952,
whose only omitted endpoint is even. The exact upper-neighbor factorization
is

    n+1 = p^2+2
        = 3^5 * 491 * 883 * 470689 * 3691403 * 3804067
        = 696341272097973628072624131.

Every displayed factor is prime, independently certified by trial
division. The largest upper-neighbor prime is only 3,804,067, and its
square is strictly below n+1. The lower neighbor is p^2, and its prime
factor also satisfies p^2<n+1. Thus this is a genuine H2 index, and

    S_p(n) = 1 + (-1)^43 = 0.

It refutes the proposed shortcut that H1 automatically excludes every
exceptional prime beyond p=5. It does **not** refute A277439.

The parameter check stopped at r=43. Among odd exponents 1<=r<=43, the
prime parameters are exactly 1,3,7,11,43; the script certifies primality or
supplies a composite factor at every tested parameter. The intermediate
upper-neighbor factorizations are

| r | p | p^2+2 | H1 applies? |
| ---: | ---: | --- | --- |
| 1 | 5 | 3^3 | No |
| 3 | 23 | 3^2 * 59 | Yes |
| 7 | 383 | 3^4 * 1811 | Yes |
| 11 | 6143 | 3^2 * 19 * 220681 | Yes |
| 43 | 26388279066623 | Factorization above | No |

This is a capped parameter calculation, not an interval verification
through n, nor a claim about all higher odd exponents.

## 3. A complementary prime does survive at this input

Despite the cancellation at p, a different prime supplies a compact,
exact certificate for c(n)!=n. Define

    ell = 17197934878705583,
    A = 6 * 101 * 181 * 369143 = 40489819098.

Then ell is prime and

    n = A*ell - 4.

One way to find the relation is to use the largest proper divisor
Q=(p^2+2)/3 of the upper neighbor:

    Q+1 = 2 * 101 * 181 * 369143 * ell.

Since n=3Q-1, the displayed affine relation follows. The factorization
is only a way to locate the witness; the valuation proof below uses
integer identities and the reviewed unrestricted global formula directly
at n, so it requires no expansion of the huge dependency graph.

### 3.1 Exact primality certificate for ell

The certificate uses

    ell-1 = 2 * 229 * 37550076154379.

The three factors are prime. The largest is independently certified by
exhaustive odd trial division through 6,127,811. With base a=5,

    a^(ell-1) = 1 modulo ell,

and the exact residues are:

| q dividing ell-1 | a^((ell-1)/q) modulo ell | gcd(residue-1,ell) |
| ---: | ---: | ---: |
| 2 | 17197934878705582 | 1 |
| 229 | 8230129515889178 | 1 |
| 37550076154379 | 2376795381136731 | 1 |

These are a full-factorization Lucas order certificate. For completeness,
if t were any prime divisor of ell, the first congruence makes the order
of a modulo t divide ell-1. The three gcd conditions force that order
to contain every prime-power factor of ell-1, so it is exactly ell-1.
Consequently ell-1 divides t-1, forcing t>=ell. Hence ell itself is prime.
The script checks every displayed equality with exact integers.

The coordinating agent also independently certified ell by exhaustive
odd trial division through floor(sqrt(ell))=131,140,897. Thus the independent
audit does not rely on the same Lucas-certificate construction.

### 3.2 Exactly one source and one alias band

The integer inequalities

    A > 4,   ell > A+3,   0<n<ell^2

are immediate from the displayed constants and are checked by the script.
The last bound excludes every higher prime-power source. For the first
power, the exact global alias interval is

    floor(n/(ell+1))+1 <= a <= floor((n-1)/(ell-1)).

Both endpoints are exactly A. This also follows directly: n=A*ell-4
lies strictly between A*(ell-1) and A*(ell+1), while ell>A+3 puts it
above (A-1)*(ell+1) and below (A+1)*(ell-1). Every other coefficient is
outside its strict support band. The global identity therefore gives

    v_ell(c(n)) = C(A,-4).

### 3.3 The coefficient is exactly eight

The kernel recurrence has only one nonempty branch here, because

    gcd(A,(-4)-1) = gcd(A,5) = 1,
    gcd(A,(-4)+1) = gcd(A,3) = 3.

Thus

    C(A,-4) = -C(A/3,-1).

Put u=101*181*369143. Its three factors are distinct odd primes, so
A/3=2u, tau(u)=8 and tau(2u)=16. For odd u the offset-minus-one recurrence
has only central children:

    C(u,-1) = -(tau(u)-1) = -7.

For 2u, the additional quotient-two branch contributes C(u,-1), giving

    C(2u,-1) = -(tau(2u)-1) - C(u,-1)
             = -15 + 7 = -8.

It follows that

    v_ell(c(n)) = C(A,-4) = 8.

On the other hand n=A*ell-4 is not divisible by ell. Therefore

    v_ell(n)=0,   S_ell(n)=-8,   c(n)!=n.

This is an exact independently audited exclusion of this one original
H2 input, not a counterexample to the original conjecture. The full
rational c(n) was not expanded and is not needed for this certificate.

## 4. Reproduction and audit

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/binary_carry_track/exceptional_square_certificate.py
```

The script uses only the Python standard library. It checks all parameter
primality tests, supplied neighbor factorizations, the Lucas certificate,
the affine relation, strict alias bounds, and the exact recursive kernel
coefficient. The complete certificate is in
`exceptional_square_certificate.json`.

The coordinating agent independently verified p and every neighboring
prime by elementary trial division, both H2 inequalities, and the
own-coordinate cancellation. It then independently trial-divided ell,
checked 101,181,369143, and reproduced the single-band coefficient proof.
No Lean certification or external peer review is claimed.

## 5. Remaining obstruction

The near-square formula excludes all nonexceptional primes by their
own coordinate. The exceptional family cannot be discarded by H1 alone:
r=43 is an exact counterexample to that shortcut. A large introduced
prime successfully handles this one remaining input, but no argument
forces such a prime or such a nonzero coefficient at every exceptional
parameter. The uniform complementary obstruction remains open.
