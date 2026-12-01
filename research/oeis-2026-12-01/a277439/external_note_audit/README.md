# Independent audit of two newly read external examples

The primary author @cheniverse reported these examples in the
[LeftToSolve A277439 agent brief](https://lefttosolve.com/p/oeis-a277439/agent.txt),
in the note dated **2026-12-01 09:02 UTC**. We read that note during this
continuation and independently reproduced both examples. The examples
are credited to that author; they are not discoveries of this checkpoint.
The original conjecture remains open.

Write `S(n)=D(n-1)D(n+1)`. The reported coordinates refer to `v_p(S(n))`,
not to `v_p(c(n))`. The latter equals `v_p(n)-v_p(S(n))`.

## 1. Even squarefree neighbors can lose every own-prime coordinate

At `n=420039750`, the lower neighbor `420039749` is prime and

    n+1 = 191 * 607 * 3623.

All three primes of the composite neighbor have square below `n+1`, so
this is an actual H2 input. Its complete child set is

    {191, 607, 3623, 115937, 691993, 2199161}.

The independently computed coordinates are:

| Child d | v2(c(d)) | v3(c(d)) | v191(c(d)) | v607(c(d)) | v3623(c(d)) |
|---:|---:|---:|---:|---:|---:|
| 191 | -40 | 2 | 1 | 0 | 0 |
| 607 | -48 | -25 | 0 | 1 | 0 |
| 3623 | -87 | -59 | 0 | 0 | 1 |
| 115937 | -1819 | -511 | 1 | 1 | -3 |
| 691993 | -7057 | -1412 | 0 | -1 | 1 |
| 2199161 | -14554 | -5871 | -2 | -1 | 1 |
| **Sum** | **-23605** | **-7876** | **0** | **0** | **0** |

Thus simultaneous own-prime survival fails even with a squarefree
composite neighbor and a prime opposite neighbor. The nonzero
2-coordinate certifies `S(n)!=1`, so this is not a counterexample to
A277439. The earlier repeated-prime own-zero example was not enough
to refute the squarefree restriction; this example is.

## 2. A global two-coordinate test fails outside H2

At `n=323755688688`, the lower neighbor `323755688687` is prime and

    n+1 = 536443 * 603523.

Its only children are those two primes. Their `(v2,v3)` coordinates are
`(-1268,741)` and `(1268,-741)`, respectively. Thus

    v2(S(n)) = v3(S(n)) = 0,
    v536443(S(n)) = v603523(S(n)) = 1.

This refutes an unrestricted assertion that 2 and 3 always detect a
non-twin center. However, `603523^2 > n+1`, so the input is H1 and is
already covered by the checked large-prime theorem. It does **not**
refute the proposed H2-only joint 2/3 nonvanishing statement. That
restricted statement remains unproved; finite evidence is not a proof.

## Verification scope

`audit_reported_examples.py` uses an elementary Eratosthenes sieve and
complete trial factorization, with no symbolic or numerical primality
oracle. It first evaluates the exact vector recurrence from smaller
children upward. An independent top-down expansion then starts from
the actual child product, propagates integer weights on the complete
source DAG, and reconstructs all reported coordinates. The two methods
agree on 1796 nodes / 22067 edges for the first input and 1062 nodes /
12219 edges for the second, with multiplicity retained.

Run `python audit_reported_examples.py` from this directory. The saved
JSON contains the exact selected rows, prime factorizations, H1/H2
classification, and audit results. The scope is exactly these two
inputs; no larger consecutive verification range is claimed. This is
an integer certificate audit, not a new Lean module.
