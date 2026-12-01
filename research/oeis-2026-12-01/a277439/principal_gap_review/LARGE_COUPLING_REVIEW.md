# Independent audit of the actual H2 cancellation and character example

Date: 1 December 2026. **All claimed primality, valuation, and character
data are confirmed.** The example refutes two proposed auxiliary bridges;
it does not refute A277439.

The reviewed author's source is `../global_obstruction_track/README.md`.
The independent implementation here imports neither that track's kernel
search nor its recursive canonical valuation or character checker.

## 1. Arithmetic and the actual neighboring pair

Set

    p=1622617,    q=6977,    r=13751,
    m=p*q^2=78986608690393,
    n=m-1=78986608690392,
    Q=m-2=78986608690391.

An independent Eratosthenes sieve verifies primality of p,q,r. The same
sieve lists all 595437 primes at most floor(sqrt(Q))=8887441; none
divides Q. This proves Q prime by exhaustive prime division, without a
probable-prime assumption.

Thus the original neighbors are Q prime and pq^2 composite. Since

    p^2=2632885928689 < m,

the root lies in H2. The complete proper-divisor list of m is

    q=6977, p=1622617, q^2=48678529, pq=11320998809.

## 2. Independent ordinary-source expansion

Instead of recursively evaluating prime coordinates, this audit builds
the complete canonical dependency graph of the four terms. It has
**45180 nodes and 867066 edges counted with multiplicity**. It uses no
valuation-support pruning.

The defining identity is

    c(d)=d * product_(proper children e of d) c(e)^(-1).

All children are strictly smaller than d. Start with exponent 1 on one
root, process nodes in descending order, retain its current exponent on
the ordinary integer source d, and subtract that exponent from each
child's coefficient. This yields an exact finite identity

    c(root)=product_d d^(a_d),    a_d in Z.

Consequently the prime valuation is exactly

    sum_d a_d*v_s(d).

This is a direct substitution proof of the calculation. It does not
use the author's global-kernel alias list, recursive coordinate routine,
or its support-pruning argument. The combined D(m) expansion has 32536
nonzero ordinary sources; source coefficients have at most 21 bits.
The output retains SHA-256 fingerprints for reproducibility, but these
fingerprints are not being substituted for arithmetic verification.

The resulting table is:

| Index d | v_p(c(d)) | v_q(c(d)) | v_r(c(d)) |
| ---: | ---: | ---: | ---: |
| 6977 | 0 | 1 | 0 |
| 1622617 | 1 | 0 | -2 |
| 48678529 | -2 | 2 | -3 |
| 11320998809 | 1 | -3 | -44 |
| **D(m)** | **0** | **0** | **-49** |

Every entry agrees with the author's independent canonical recurrence.
The opposite prime Q exceeds every ordinary source in the graph, so its
valuation in D(m) is also zero. Because D(Q)=1, all three neighboring
own-prime coordinates vanish in the actual original product S(n).

The external coordinate remains decisive:

    n mod r=10,
    v_r(S(n))=-49,
    v_r(c(n))=49 != 0=v_r(n).

This both rejects the own-prime-survival proposal in its claimed H2,
prime-opposite setting and excludes this particular original input.

## 3. Independent normalized quadratic characters

For a prime s, normalize a positive rational by removing its entire
s-power and take the Legendre symbol of the remaining unit. This is a
multiplicative homomorphism. Under the source expansion above,

    chi_s(c(root)) = product_d chi_s(d)^(a_d).

Only odd a_d matter, including negative odd coefficients, because the
character values are +1 or -1. This audit computes the source symbols
by the Euclidean Jacobi algorithm, after stripping the source's s-power.
It does not use Euler's criterion or recursively computed character
values. Primality established above makes these Jacobi values the
required Legendre symbols.

| Index d | chi_p(c(d)) | chi_q(c(d)) | chi_Q(c(d)) |
| ---: | ---: | ---: | ---: |
| 6977 | +1 | +1 | -1 |
| 1622617 | -1 | +1 | +1 |
| 48678529 | -1 | -1 | +1 |
| 11320998809 | -1 | -1 | +1 |
| **D(m)** | **-1** | **+1** | **-1** |

The total character product is therefore +1. All own valuations vanish,
so this is also the product for the actual root's localized character
at rad((n-1)(n+1))=Qpq. It decisively refutes the proposed rule that this
product must equal -1 after those valuation cancellations.

The character **vector** still detects this product: its p and Q entries
are both -1. The failed operation is collapsing the vector to the
product of its coordinates. This example does not show that all the
individual local-square tests vanish.

## 4. Reproduction and scope

```sh
python research/oeis-2026-12-01/a277439/principal_gap_review/audit_large_coupling.py
```

The standard-library script exited 0. Its complete output is
`large_coupling_audit.json`, including source-expansion checksums,
independently factored child neighbors, the primality bounds, and all
table entries. It constructs no full large numerator or denominator,
and no such rational reconstruction is claimed.

This is a separate agent's exact computational audit of one explicit
input, not a new Lean theorem, a consecutive scan, or a proof of the
unrestricted conjecture. The proposed own-prime and character-product
bridges fail; the original external-coordinate noncancellation problem
remains open.
