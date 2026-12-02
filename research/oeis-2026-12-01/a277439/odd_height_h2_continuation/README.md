# The residual-height inequality fails inside odd H2

2 December 2026. **A277439 remains unsolved.** This continuation closes
the H2-only positive-height route left open in
[`../odd_root_pair_track/README.md`](../odd_root_pair_track/README.md).
The failure is a failure of that proposed sufficient lemma, not a unit
denominator or a counterexample to the original conjecture.

## 1. The exact claim being tested

Write `c(n)=n/S(n)` and `S(n)=D(n-1)D(n+1)`, with `D(m)` the product
of `c(d)` over the proper divisors `1<d<m`. In the integral
multiplicative basis `2,c(p)` for odd primes, let `T` be the integer
homomorphism satisfying

    T(2)=1,  T(c(p))=0 for every odd prime p.

The proposed odd-root argument required `T(S(n))>0`. The earlier
negative example `n=19683` was H1, so it did not settle the restricted
claim for H2. H2 means that every prime factor of each composite
neighbor has square strictly below `n+1`.

Both restricted positive-sign variants now fail: the assertion for
every odd H2 root, and its restriction to odd H2 roots whose ordinary
two-adic denominator coordinate vanishes.

## 2. Two exact H2 failures

At the small witness,

    n=1405,
    n-1=2^2*3^3*13,
    n+1=2*19*37,

the largest own prime is 37, and `37^2=1369<1406`. Thus H2 holds.
The exact residual heights are

    T(D(1404))=27,
    T(D(1406))=-37,
    T(S(1405))=-10.

The ordinary denominator coordinates are `v_2(S)=-47` and
`v_3(S)=47`, so this product is nonunit.

A second witness lies in the previously saved set of hard inputs
with `v_2(S)=0`:

    n=243587,
    n-1=2*7*127*137,
    n+1=2^2*3*53*383.

Here `383^2=146689<243588`, and all other own primes are smaller.
Its exact values are

    T(D(243586))=-910,
    T(D(243588))=-2,
    T(S(243587))=-912,
    v_2(S(243587))=0,
    v_3(S(243587))=1307.

It is therefore an actual odd H2 failure of the proposed height sign
even after the ordinary two-adic coordinate cancels. Its nonzero
three-adic coordinate excludes an original equality.

For comparison, the independently rechecked H2 input `n=99` has
height 6 and ordinary two-adic coordinate zero. Thus neither fixed
strict sign works on the odd H2 inputs with vanishing two-coordinate.

## 3. Independent exact verification

[`verify_height_failure.py`](verify_height_failure.py) imports no scalar
height evaluator. It constructs the canonical prime-exponent vectors
recursively and eliminates the odd-prime columns in decreasing order.
The remaining exponent of 2 is `T`; the eliminated coefficients give
the full `c(p)`-basis expansion. It separately constructs the actual
canonical rational numbers with `Fraction`, multiplies every selected
child, and reconstructs the same rational in both ordinary-prime and
prime-`c` bases.

All three declared roots `99,1405,243587` pass these exact equalities.
The checker uses 595 canonical states, and saves the complete ordinary
prime vectors, basis coefficients, and rational numerator/denominator
in [`height_failure_audit.json`](height_failure_audit.json). This is
algorithmic independence from the originating scalar computation, not
a new Lean certificate or external peer review.

The independent mathematical/code review is recorded in
[`../ray_independent_continuation/HEIGHT_REVIEW.md`](../ray_independent_continuation/HEIGHT_REVIEW.md).

## 4. How the witnesses were selected

The discovery pass reused the frozen `v2_zero_non_twins.csv` data;
it did not extend the original-conjecture verification interval.
There are 13 odd H2 rows in that file. Exact scalar evaluation already
gives the negative value at 243587, as well as several others.

A diagnostic restricted to the existing 5001-domain found eight
negative heights among its 256 odd H2 roots. Its first negative is
1405. No height zero occurs in that finite diagnostic. The weaker
universal assertion `T(S(n))!=0` for odd H2 roots is still unproved;
this finite absence is not a proof of it.

[`frozen_height_selection.py`](frozen_height_selection.py) records all
13 frozen inputs and the bounded diagnostic, using the already saved
exact scalar recurrence. The full output is
[`frozen_height_selection.json`](frozen_height_selection.json).

## 5. The previously proposed embeddings do not preserve the sign

Before reusing the frozen data, three specified H2 constructions were
evaluated to see whether they transfer a known negative local term or
the known H1 odd-root failure. They all have positive total height:

| H2 root | Construction | T(D(n-1)) | T(D(n+1)) | T(S(n)) |
| ---: | --- | ---: | ---: | ---: |
| 142444169 | `330*(2*330-3)^2-1` | 169298 | -150769 | 18529 |
| 326760027859 | `4340*(2*4340-3)^2-1` | -13220357 | 20155033 | 6934676 |
| 7625597484987 | `3^27` | -48297163 | 132470748 | 84173585 |

The first two were previously saved H2 embeddings containing known
negative-height local terms. The third is an algebraic power lift of
`3^9`. The script also rechecks the H1 control `3^9`, with total -1.
These tests show only that these particular embeddings do not transfer
the negative total. They cannot rescue the disproved H2 sign claim.

[`probe_height.py`](probe_height.py) computes exactly those four declared
roots using complete elementary trial factorization and memoized
integer recurrences. Its full record is
[`height_probe_results.json`](height_probe_results.json). It does not
construct the large full rational denominators or claim that those
computations independently certify the general conjecture.

## 6. Reproduction and the remaining gap

From the repository root:

```sh
python research/oeis-2026-12-01/a277439/odd_height_h2_continuation/verify_height_failure.py
python research/oeis-2026-12-01/a277439/odd_height_h2_continuation/frozen_height_selection.py
python research/oeis-2026-12-01/a277439/odd_height_h2_continuation/probe_height.py
```

The last command reruns only the four declared embedding/control
computations. The complete paired-product nonvanishing question is
still open. A proof must accommodate both signs, or use an invariant
that proves nonvanishing without this false positive-height inequality.
The nine existing checked Lean modules are unchanged.
