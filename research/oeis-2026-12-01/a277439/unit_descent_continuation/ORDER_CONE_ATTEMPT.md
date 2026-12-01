# A failed lexicographic interpretation of divisor closure

Date: 1 December 2026. **This is an auxiliary counterexample, not an
original unit product or a disproof of the finite divisor-monotone dual.**

The parallel integer-lattice track has a finite exact separator for
nonzero nonnegative divisor-monotone odd exponent vectors through its
declared cutoff. The separator uses signed prime weights together with
nonnegative flows on divisibility edges. Its largest numerical flows
often use edges `d -> 3d`, suggesting that the actual cofactor structure
may be relevant, but no uniform formula follows from that observation.

I tested a simple possible explanation using the existing triangular
multiplicative basis `2,c(p)` for odd primes:

> For a nonempty divisor-closed odd product, ignore its exponent at 2.
> The coefficient at the smallest odd prime basis element with nonzero
> coefficient is always positive.

Such a rule would supply a lexicographic order-cone obstruction if true.
It is false even for actual H2 neighboring-divisor products with a prime
opposite neighbor.

Write the unique normal form as

\[
X=2^T\prod_{p\text{ odd prime}}c(p)^{\beta_p}.
\]

The exact examples are:

| Product | `T` | Smallest prime with nonzero `beta` | That coefficient |
| --- | ---: | ---: | ---: |
| `S(28)=D(27)` | -2 | 3 | 3 |
| `S(25440)=D(13*19*103)` | -137 | 3 | -114 |
| `D(1455)` | 0 | 3 | -3 |

The first two are actual H2 products with prime opposite neighbors 29
and 25439. Their child sets are `{3,9}` and
`{13,19,103,247,1339,1957}`. The third is a principal proper-divisor
ideal and already refutes the proposed rule when the 2-coordinate is
zero. All three products are nonunit.

The verifier computes every canonical prime-exponent vector by the
original recurrence, eliminates prime coordinates from largest to
smallest against the prime columns, and reconstructs the complete
original rational product from `2^T product c(p)^beta_p` using exact
fractions. It saves every basis coefficient, not only the first one.

```sh
python research/oeis-2026-12-01/a277439/unit_descent_continuation/verify_order_cone_attempt.py
```

This rules out that simple triangular ordering as a universal explanation
of the finite dual. It says nothing against a separator using genuinely
coupled prime coordinates and divisibility flows. No extension of the
finite certificate, simultaneous wrap contradiction, or actual unit
descent has been obtained here.
