# Checked Lean source-path exclusion for large multiplier primes

2 December 2026. `RoughMultiplierCore.lean` has compiled successfully with
Lean 4.33.1. Its printed theorem dependencies are exactly

```text
[propext, Classical.choice, Quot.sound]
```

There is no `sorryAx`, added axiom, or `native_decide` dependency. The
original nine A277439 modules and their existing build products were not
modified.

## What is formally proved

The file defines an inductive integer source-path model:

- A source is `(A,0)` for any positive natural coefficient A.
- A legal edge takes `(A,B)` to `(k*A,k*B+epsilon)`, where `k>=2` and
  `epsilon` is either 1 or -1.

These are precisely the signed quotient edges used in the centered-kernel
path argument. The checked theorem is:

```lean
theorem no_source_path {a d q : ℕ} {b : ℤ}
    (ha : 0 < a) (hd : 0 < d) (hq : q.Prime)
    (hqd : q ∣ d) (hqa : 2 * a ≤ q) (hb : b ≠ 0) :
    ¬ SourcePath (a * d) (b * (d : ℤ))
```

Its fully qualified name is
`ResearchCheckpoint.A277439.RoughMultiplier.no_source_path`.

The proof includes the generalized prefix argument. If a prefix product
P divides `a*d`, then `P<=a*gcd(P,d)`. Before the first quotient divisible
by q, coprimality also gives `q*gcd(P,d)|d`. A first q-divisible edge
would produce a nonzero offset divisible by this product while its
absolute value is strictly smaller. A path that never reaches such an
edge cannot reach a nonzero multiple of d at its terminal source either.
The gcd and integer absolute-value details are checked in Lean.

## Precise limitation

This compiled file imports only the necessary Mathlib arithmetic and
tactic modules. It does **not** import the original A277439 `E` or
`globalKernel` definitions. Therefore this deliverable formally verifies
the complete no-source-path arithmetic theorem, **not yet** the bridge
from a nonzero original kernel value to such a path.

The written mathematical implication to `C(ad,bd)=0` is part of the
smooth-multiplier research note. A single-thread compilation attempt of
the original `GlobalValuation` import did not finish loading that
environment within the final 300-second limit and was stopped. It did
not produce a successful linked-module build or an imported-header
snapshot. The bridge's successful development preflight with identical
copied definitions is not being presented as a checked canonical import.
Uncompiled drafts are excluded from the core deliverable. No compilation
job is left running.

No theorem about arbitrary original A277439 inputs follows without the
remaining source-isolation and global-witness arguments. The unrestricted
conjecture remains open.

## Exact reproduction

Use a prepared project with the pinned dependencies in
[the existing proof guide](../../formal_proof_guide.md) and the Lean
4.33.1 executable. Mathlib is pinned at
`0df444a360eaa60ab8c11dca51a86af692955474`. The portable verifier only reads
that project's libraries and writes its new output into the selected
output directory:

```sh
bash verify_rough_core.sh \
  /path/to/prepared-pinned-project \
  /path/to/lean-4.33.1/bin/lean \
  /tmp/a277439-rough-core-check
```

The final source was also compiled directly, using a LEAN_PATH consisting
of the prepared project's `.lake/build/lib/lean` and each package's
`.lake/build/lib/lean`:

```sh
lean -j1 -o RoughMultiplierCore.olean RoughMultiplierCore.lean
```

The successful final compiler output is preserved in `core-build.log`.
The coordinating researcher separately rebuilt the integrated source;
the process exited zero and printed exactly the same axiom report.
`verification.json` records this second build and the checked source hash.
The verifier rejects a Lean version other than 4.33.1. The pinned Lean
commit is `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`.

Source SHA-256:

```text
0a70cab7f19ef2f89ad568fec00e0f8f86af3144ff41619a4404a555f5e8b793
```

Core deliverables are:

- `RoughMultiplierCore.lean`
- `verify_rough_core.sh`
- `core-build.log`
- `verification.json`
- this `README.md`

Compiled objects, monitor scripts, test files, copied-definition preflights,
and pending canonical-bridge drafts are temporary development artifacts.
