# Efficient finite valuation certificates

## Scope and checking status

`EfficientValuation.lean` is a new development importing the frozen
`GlobalValuation.lean`. The four earlier verified files are unchanged.

The complete source passed both the persistent checker and a standalone
Lean 4.33.1 compilation on 2026-12-01. The standalone command exited **0**
after **287.872 seconds** and produced its `.olean`. The elapsed time covers
the whole compiler command; it is not a separate measurement of proof
elaboration time.

All thirteen printed axiom audits are exactly
`[propext, Classical.choice, Quot.sound]`. This includes the general
certificate theorems, both large-prime proofs, both exact large-index
valuations, and both nonfixed corollaries. There is no `sorryAx`, custom
axiom, `native_decide` axiom, or use of the canonical conjecture's unfinished
main proof. The full invocation and output are in
`efficient-valuation-check.log`.

An independent statement audit checked the exact interval, the `p=2` and
`n=1` boundaries, both singleton computations, both gcd chains, and the
nonzero residues of the indices modulo their chosen primes. It also checked
that the generic obstruction compares with `v_p(n)` and therefore does not
incorrectly exclude `n=p`. This was a mathematical statement audit, not a
second compiler run.

The aim is to certify selected very large indices without evaluating the
canonical rational recurrence up to the index. This does not prove the
remaining universal A277439 conjecture.

## Exact finite interval

For a prime `p`, positive `n`, and `n < p^2`, all prime-power sources except
the first vanish in the already verified global identity. Its strict support
conditions give

\[
 v_p(c(n))=
 \sum_{a=L}^{U} C(a,n-ap),\qquad
 L=\left\lfloor\frac{n}{p+1}\right\rfloor+1,
 \quad U=\left\lfloor\frac{n-1}{p-1}\right\rfloor.
\]

An empty interval contributes zero. The requested upper truncation
`1 <= a <= floor((n-1)/(p-1))` is also stated separately; terms below `L`
vanish by upper support. A singleton interval gives one exact coefficient.
No heuristic choice of a nearby multiple is involved.

## Sparse kernel evaluation

The imported `E` is an ordinary computable `def`, not a `noncomputable def`.
It uses finite sums and decidable natural-number arithmetic. Its initial
recurrence scans all `2 <= q <= a`, which can be unnecessarily large for a
formal numerical certificate.

For a child offset `u`, a term can contribute only when `q` divides both `a`
and `u`, hence only when `q` divides `gcd(a,u)`. The new proof restricts the
sum to `2 <= q <= gcd(a,u)`. A gcd of one leaves no child; a prime gcd leaves
exactly one child. This is a symbolic proof of omitted terms being zero.

The two requested examples have the following exact integer data:

| n | p | L=U=a | b=n-ap | t=a+b | gcd(a,t-1) | gcd(a,t+1) |
|---:|---:|---:|---:|---:|---:|---:|
| 5964153172084899 | 40572470558401 | 147 | -48 | 99 | 49 | 1 |
| 202605639573839043 | 1816716189251 | 111523 | -230 | 111293 | 1 | 229 |

The first coefficient reduces through `E(21,14)=0` and `E(3,2)=-1` to
`E(147,99)=1`. The second reduces through `E(487,486)=-1` and `E(1,1)=1`
to `E(111523,111293)=1`. The large example therefore does not require
enumerating all 111523 possible quotient values in its proof.

For each example, `p` does not divide `n`. The file proves both exact valuations
are one and then proves `c(n) != n`. These statements have no unverified
primality hypothesis.

## Primality certificates

Concrete large-index certificates must prove their chosen primes as well.
The pinned Mathlib `NormNum/Prime.lean` implementation documents proof-depth
problems for its trial-division method above 25 bits. Directly applying that
tactic to the two large primes is therefore avoided.

The proof uses Mathlib's `lucas_primality` theorem and its efficient
`reduce_mod_char`/`evalNatPowMod` machinery for proved modular powers.
Complete factorizations are:

\[
40572470558401-1=2^6\cdot3\cdot5^2\cdot11\cdot17\cdot197\cdot199\cdot1153,
\]

with Lucas base 7, and

\[
1816716189251-1=2\cdot5^3\cdot193\cdot521\cdot72269,
\]

with Lucas base 2. All factor primes fit the small-prime tactic. The proof
verifies the full-power equality and a nonidentity quotient power for every
listed prime factor. No external primality oracle or `native_decide` is used.

The separate integer certificate DAG in `prime_certificate_track` provides
independently checked residues. Its integer checks and the new Lean checks
have distinct stated scopes; the former alone is not a Lean proof.

## Public theorem names

All names are in `ResearchCheckpoint.A277439`.

- `valuation_truncated_of_lt_square`: upper truncation at `(n-1)/(p-1)`.
- `valuation_support_interval_of_lt_square`: exact interval `[L,U]`.
- `valuation_eq_kernel_of_singleton`: one coefficient when `L=U`.
- `nonfixed_of_kernel_certificate`: a coefficient differing from `v_p(n)`
  rules out `c(n)=n`.
- `kernel_sum_eq_gcd_sum`, `kernel_sum_zero_of_gcd_one`,
  `kernel_sum_eq_of_gcd_prime`, and `E_recurrence_gcd`: sparse evaluation.
- `prime_40572470558401` and `prime_1816716189251`: complete primality proofs.
- `witness_5964153172084899` and `witness_202605639573839043`: exact valuations.
- `nonfixed_5964153172084899` and `nonfixed_202605639573839043`: canonical
  rational nonfixed statements.

The imported well-founded function `E` does not directly reduce under `decide`.
Computability therefore does not by itself provide a convenient kernel proof
of a numerical equality. Controlled rewriting by its proved recurrence, with
the gcd restrictions, resolves that concrete bottleneck.

## Limitations

These are two formal large-index certificates, not a formal verification of
all 97 saved numerical witnesses. They establish no universal noncancellation
claim. The remaining H2 gap is unchanged.

## Reproduction

Use Lean **4.33.1** and the repository's prepared, pinned Formal Conjectures
project. After the frozen `GlobalValuation` module and its prerequisites have
been built, stage and compile this file as follows:

```bash
proof_dir=/path/to/open-math-agents/research/oeis-2026-12-01/a277439
project_dir=/path/to/prepared/formal-conjectures
cp "$proof_dir/EfficientValuation.lean" \
  "$project_dir/OMAResearch/A277439/EfficientValuation.lean"
cd "$project_dir"
lake env lean -j1 \
  -o .lake/build/lib/lean/OMAResearch/A277439/EfficientValuation.olean \
  OMAResearch/A277439/EfficientValuation.lean
```

The recorded successful command used the same prepared project with an
explicit `LEAN_PATH`; the log retains that exact environment and invocation.
It does not rely on the persistent editor session, which was closed before
the standalone build.

Source SHA256:
`b6c15b099c97fe0b917c397da0f4e2ff7b9bf77a22450a61420d0fb06335515f`.

## Companion extremal families

The separately supplied `ExtremalFamilies.lean` was checked in the same
development session. Its two direct `decide` attempts were replaced by
controlled recurrence proofs of `E(4,1)=E(4,7)=1`. Its four family statements
were unchanged:

- For every prime `p >= 7`, `v_p(c(4p-3))=1` and `c(4p-3) != 4p-3`.
- For every prime `p >= 11`, `v_p(c(4p+3))=1` and `c(4p+3) != 4p+3`.

The final standalone compilation exited **0** after **304.188 seconds**.
All four printed axiom audits are exactly
`[propext, Classical.choice, Quot.sound]`; the log is
`extremal-families-check.log`. The final source contains no temporary
checking-status header. Its SHA256 is
`89c7665f5be330e7c1b7fda60d3cf8f4abb65a0e083fee80401a36b12994cc6f`.

This module imports only the frozen `ValuationKernel`. Reproduce it with the
same staging/build command above, replacing `EfficientValuation` by
`ExtremalFamilies`. Both new modules can be appended after `GlobalValuation`
in the portable verification script's module list.
