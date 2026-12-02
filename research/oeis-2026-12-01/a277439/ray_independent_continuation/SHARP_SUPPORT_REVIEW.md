# Independent proof of the sharp low-support bound

The proposed strengthening is correct:

> If `q<p` are odd primes and `q^2<10p-1`, then
> `b_p(q^2)>=-1`, hence `B_p(D(pq^2))>=1`.

Here `B_p` is the additive coordinate of `c(p)` in the integral basis
`2,c(r)` for odd primes `r`, and `b_p(d)=B_p(c(d))`. The conclusion applies
to an original even root with this branch and **any prime or semiprime
opposite neighbor**. H2 is not needed for this size exclusion.

The threshold is sharp for this branch-coordinate lower bound: at
`q^2=10p-1` the already-proved cancellation is `b_p(q^2)=-2` and
`B_p(D(pq^2))=0`. The fixed prime pair `(q,p)=(13,17)` realizes it.
This does not show that the threshold is optimal after additionally
requiring a prime opposite neighbor.

## 1. Complete positive support below `5p`

Assume `p>=5`. The contracted basis recurrence at a composite index has
ordinary negative edges

\[
x=kd+\epsilon,\qquad k\ge2,\quad\epsilon\in\{-1,1\},
\]

and positive factor-prime edges

\[
x=hq=hk d+h\epsilon,\qquad h,k\ge2,
\]

where the intervening `q=kd+epsilon` is an odd prime factor of `x`.
The latter edge has multiplicity `v_q(x)`. Prime indices other than `p`
stop with value zero. A contributing path terminates at a multiple `t`
of `p`, with positive terminal weight `v_p(t)`, and has

\[
x=Qt+B,\qquad |B|\le Q-1.
\]

If `x<5p`, a path with `Q>=6` would force

\[
x\ge6p-5\ge5p,
\]

a contradiction, including the boundary `p=5`. Therefore `Q<=5`.
Every nonzero-length path is one of the following:

- one ordinary edge with quotient `2,3,4,5`;
- two ordinary quotient-two edges, with total quotient four;
- one positive factor-prime edge with `h=k=2`.

In the last two cases the terminal is `p`. A single quotient-two edge
can also terminate at `2p`; no other larger terminal fits below `5p`.
The length-zero terms are the multiples `p,2p,3p,4p`, all with
terminal weight one. There are no additional paths or multiplicities.

The complete coordinate table follows. All displayed indices lie below
`5p`; `epsilon` is either sign. In rows with a composite guard, a prime
outer index instead has value zero.

| Index `d` | Condition | `b_p(d)` |
|---|---|---:|
| `p,2p,3p,4p` | Always | `1` |
| `2p+epsilon` | `d` composite | `-1` |
| `3p+epsilon` | Always composite | `-1` |
| `4p+epsilon` | `d` composite | `-2 + 1_(2p+epsilon composite)` |
| `4p+2epsilon` | Always composite | `1_(2p+epsilon prime)` |
| `4p+3epsilon` | `d` composite | `1_(2p+epsilon composite)` |
| `5p-1` | Always composite | `-1` |
| Every other index `2<=d<5p` | — | `0` |

For clarity, the two negative contributions at `4p+epsilon` come from
the direct quotient-four path to `p` and the direct quotient-two path to
`2p`. The optional positive contribution is the two-edge path through
`2p+epsilon`; it survives precisely when that intermediate index is
composite. Thus this row can never be positive. At `4p+2epsilon` the
only possible path is the positive factor-prime edge through
`2p+epsilon`; its multiplicity is one. At `4p+3epsilon` the unique
two-edge path requires both its outer and intermediate indices to be
composite. These prime stops cannot be dropped.

In particular, the **only positive columns** in this range are

\[
p,2p,3p,4p,\quad 4p\pm2,\quad4p\pm3,
\]

subject to the table's guards. Every positive value equals one.

## 2. Which positive columns can be actual children of `q^2`?

Let `q<p` be odd primes and suppose `q^2<10p-1`. Since `q^2` and
`10p-1` are odd,

\[
q^2\le10p-3.
\]

Every proper divisor of either `q^2-1` or `q^2+1` is at most
`(q^2+1)/2<=5p-1`, so the preceding complete support table applies.

### Multiples of `p`

Since `q+1<p`, the prime `p` does not divide `(q-1)(q+1)=q^2-1`.
If it divides `q^2+1`, its quotient is positive and even and is less
than ten. The possible quotients are therefore `2,4,6,8`.

The quotients four and eight contradict `q^2+1=2 (mod 8)`. The quotient
six would give `q^2=6p-1=2 (mod 3)`, impossible for any integer square.
Consequently the only possibility is

\[
q^2+1=2p.
\]

In that case the only selected multiple of `p` is the child `p` itself,
with coefficient one.

### The columns `4p+/-2` and `4p+/-3`

Any such selected child must have cofactor exactly two. Indeed, even the
smallest of them satisfies

\[
3(4p-3)=12p-9>10p-2\ge q^2+1
\]

for `p>=5`. Their doubled values modulo eight are:

| Child | Twice the child modulo eight | Possible neighbor |
|---|---:|---|
| `4p+2` or `4p-2` | `4` | Neither |
| `4p+3` | `6` | Neither |
| `4p-3` | `2` | Only `q^2+1` |

Here `q^2-1=0 (mod 8)` and `q^2+1=2 (mod 8)`. Thus the only possible
additional positive child is

\[
q^2=8p-7,\qquad d=4p-3,
\]

and it has value one only if both `4p-3` and `2p-1` are composite.
The conditions `q^2=2p-1` and `q^2=8p-7` cannot both hold for a prime
`p>=5`. Also the two neighbor branches have gcd two, so no positive
column in this table can occur in both branches.

Therefore the entire canonical child multiset of `q^2` contains at most
one positive coordinate, whose value is one. All other coordinates are
nonpositive. Its total coordinate is at most one.

## 3. Branch and original-root consequences

Because `q<p`, its ordinary integer source satisfies `B_p(q^2)=0`.
Applying `B_p` to the canonical recurrence gives

\[
b_p(q^2)=-B_p(D(q^2-1)D(q^2+1))\ge-1.
\]

The earlier closure argument proves `b_p(pq)=1`. Since the proper
divisors greater than one of `pq^2` are `p,q,q^2,pq`,

\[
\boxed{B_p(D(pq^2))=2+b_p(q^2)\ge1.}
\]

If an original even root has `pq^2` as one neighbor and a prime or
semiprime opposite neighbor, that other branch contributes only
prime-index basis columns different from `p`. Their `B_p` coordinates
are zero, including a prime-square opposite branch, whose prime appears
once. The full `S(n)` consequently has a nonzero coordinate and cannot
equal one.

Combined with the separate H2 arithmetic exclusion of semiprime
opposites, this means a hypothetical H2 unit with exactly two composite
children in the remaining mixed form must satisfy

\[
q<p,\qquad q^2\ge10p-1,
\]

and must have a prime opposite neighbor. The already-proved endpoint
factorization of `pq^2-2` excludes the lower opposite neighbor when
`q^2=10p-1`; it does not by itself exclude the upper opposite neighbor.
The strict inequality must therefore not be strengthened without a
separate argument for that orientation.

The result does not exclude all remaining mixed branches, quartic
branches, or supports with more than two composite children. It is a
written proof, not a new Lean theorem.
