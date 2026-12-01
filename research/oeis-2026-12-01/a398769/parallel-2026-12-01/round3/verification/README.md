# Round three: independent verification and the global sparse obstruction

## Status

**The original A398769 conjecture remains unresolved.** No counterexample was
found. This directory contains two kernel-checked congruence reductions, an
unrestricted necessary bound that still depends on the reduced exponent ratio,
an elementary construction challenging overly strong valuation lemmas, and
independent exact audits of the computational work.

The canonical `statements/oeis-a398769.lean` is unchanged. The formal checker
asserts its pinned SHA256 before reporting success; the original placeholder
theorem is not used as a dependency. The two new declarations use only
`propext`, `Classical.choice`, and `Quot.sound`.

## New arguments

The sparse two-5 family has

```text
F(L,j)=7*10^L-18*10^j-25,
L odd, 0<j<L, 7^(L-2) | F(L,j).
```

1. **An unconditional modulo-49 restriction.** The only pairs
   `(L mod 6, j mod 42)` are `(1,39)`, `(3,3)`, and `(5,15)`.
   Consequently `7` does not divide `j`. These statements are kernel-checked
   in [SparseResidues.lean](SparseResidues.lean). They do not assume that the
   digit sum is divisible by 9.

2. **An explicit bound for every reduced ratio.** Put
   `t=gcd(L,j)` and `a=L/t`. The argument in
   [global_sparse_degree_bound.md](global_sparse_degree_bound.md) proves

   ```text
   t < 10^9 * a^2 * (7+log a)^2.
   ```

   It uses Chim's published two-logarithm theorem, a simple Hensel root, and
   the height estimate `h(alpha)<4/[Q(alpha):Q]`. This is an unrestricted
   human proof of a necessary condition. Chim's theorem has not been
   formalized here. The bound becomes automatic for coprime `L,j`, so it
   does not give a uniform bound on length.

3. **Coprime pairs can have arbitrarily high valuation.** The elementary
   proof in [coprime_lifts.md](coprime_lifts.md) constructs, for every `K>=3`,
   arbitrarily large odd `L` and `0<j<L` with

   ```text
   gcd(L,j)=1, j=3 mod 6, v_7(F(L,j))=K.
   ```

   Both edge distances can grow without bound. The construction deliberately
   imposes `K<L-2`: these pairs fail the required product divisibility.
   They refute any finite valuation bound depending only on the gcd and
   expose a genuine limitation of fixed-precision exclusions. They do not
   show that `v_7(F)/L` can be large. The generator and separate auditor
   verify 38 examples, for `K=3,...,40`.

The theory agent independently reviewed both human proofs, including the
analytic constants, the degree and height dependence, the lift identity,
and the Chinese-remainder coprimality construction. This review is distinct
from Lean verification.

## Exact lattice exclusions

[audit_lattice_certificates.py](audit_lattice_certificates.py) reconstructs
the original embedding from each fixed digit profile. It verifies the integer
matrix identity, unimodularity by a Bareiss determinant calculation, and exact
Gram--Schmidt squared norms from consecutive Gram determinants. It imports
neither the search generator nor an LLL implementation.

All ten saved certificates pass. The five preferred `-full5.json` profiles
respect the complete five-adic suffix required by `P*S`:

| Length | Profile | Number of words in that profile | Required vector norm squared | Floor of the minimum orthogonal norm squared |
|---:|---|---:|---:|---:|
| 25 | `b3-d3-seed20263734-full5` | 24,310 | 42 | 167 |
| 25 | `b4-d2-seed20263743-full5` | 24,310 | 42 | 202 |
| 51 | `b3-d17-seed20266348-full5` | 4,292,145 | 65 | 421 |
| 75 | `b3-d25-seed20268756-full5` | 166,871,334,960 | 94 | 418 |
| 99 | `b3-d33-seed20271164-full5` | 6,236,646,703,759,395 | 125 | 409 |

Each row proves that its explicitly fixed profile is empty. It does not
exclude all words of that length. Some old and corrected profiles coincide,
so their word counts must not be added as if all ten were disjoint.

The original two 25-digit certificates and original 99-digit certificate
were valid but redundant: their fixed placements already conflicted with
the complete five-adic suffix. The corrected certificates remove that
elementary obstruction. The independent audit records the distinction.
See [lattice_audit_argument.md](lattice_audit_argument.md) and
[lattice-independent-audit.json](lattice-independent-audit.json).

## Solver witnesses and carry model

[carry_model_review.md](carry_model_review.md) proves the exact column model
and its carry bound `c_i<=9*min(number_of_multiplier_digits,
number_of_quotient_digits)`. It also explains the scope of numerical solver
statuses. Solver infeasibility reports without exact certificates and runs
stopped at a limit are not proofs of exclusion.

[audit_diagnostics.py](audit_diagnostics.py) independently checks every
recorded solver witness, including every carry column. The only distinct
word recovered is the known product-only calibration
`357937935933375`. Its digit product divides it; the product times the sum
does not. There is no new canonical counterexample in these outputs.
The same auditor verifies the 38 coprime diagnostic pairs using a separate
modular-power implementation. Its report is
[diagnostics-independent-audit.json](diagnostics-independent-audit.json).

## Reproduction

From this directory, with Python 3 and no third-party Python dependencies:

```sh
python coprime_lifts.py --max-precision 40 --output coprime-lifts.json
python audit_lattice_certificates.py --output lattice-independent-audit.json
python audit_diagnostics.py
```

For Lean, provide a prepared project with mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474` and Lean 4.33.1:

```sh
python check_round3_formal.py \
  --project /path/to/prepared/formal-conjectures \
  --lean /path/to/lean-4.33.1/bin/lean
```

The checker builds a fresh temporary copy and leaves the prepared project
unchanged. It verifies exactly the two expected public dependency reports.
Recorded outputs are [round3-formal-audit.json](round3-formal-audit.json)
and [sparse-residues-compile.log](sparse-residues-compile.log).

## Remaining gap

The unrestricted sparse problem still needs control when the reduced ratio
has unbounded degree, especially `gcd(L,j)=1`. The mixed digit case likewise
remains unresolved. The analytic estimate, the lattice profiles, the
diagnostic construction, and the carry model each address a specific part
of the problem; none proves the exact canonical theorem or its negation.
The source-based assessment of the other global routes is recorded in
[global_routes_status.md](global_routes_status.md).
