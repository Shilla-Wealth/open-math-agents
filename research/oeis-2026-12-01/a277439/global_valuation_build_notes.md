# Global valuation identity: proof and build notes

## Scope and current checking status

This development concerns the unrestricted prime-valuation alias formula for the
canonical rational recurrence. It is a structural identity, not a proof of the
remaining A277439 noncancellation conjecture. It imports `ValuationKernel` and
its `LargePrime` dependency. The earlier three checked modules are unchanged.

The complete `GlobalValuation.lean` source passed both the persistent Lean
checker and a standalone Lean 4.33.1 compilation on 2026-12-01. The standalone
command exited **0** after **381.619 seconds** and produced the staged `.olean`.
All six printed axiom audits, including `valuation_global_alias`, are exactly
`[propext, Classical.choice, Quot.sound]`. There are no proof errors, uses of
`sorryAx`, custom axioms, or dependence on the canonical conjecture's unfinished
main proof. The full invocation, source digest, output, and exit status are in
`global-valuation-check.log`.

An independent mathematical statement audit checked the centered-kernel
definition, finite bounds, strict endpoint exclusions, the cases `n=1` and
`p=2`, and preservation of overlapping bands. It found no mismatch with the
reviewed global formula. This was a statement audit, not a second compiler run.

## Finite-sum proof strategy

For a source modulus `m >= 2`, put

\[
 K_m(a,n)=E(a,n-a(m-1)),\qquad
 A_m(n)=\sum_{a=1}^{n}K_m(a,n),
\]

where the subtraction inside the natural-coordinate kernel is truncated at
zero. The previously checked identity `E(a,0)=0` makes that truncation harmless.

The individual coefficient recurrence has source `1_{n=am}` and two child sums
indexed by `q >= 2` dividing both `a` and `n-1` or `n+1`. This recurrence is valid
for every `n`, with no strip restriction. When the shift is positive it follows
directly from the recurrence of `E`. When the shift is nonpositive, every child
vanishes: a nonzero child would require `n +/- 1 >= a(m-1)+q`, which is
incompatible with `q >= 2`.

Summing in `a` and reindexing each nonzero child by `a=q*b` gives

\[
 A_m(n)=1_{m\mid n}
 -\sum_{\substack{2\le q\le n\\q\mid n-1}}A_m((n-1)/q)
 -\sum_{\substack{2\le q\le n\\q\mid n+1}}A_m((n+1)/q).
\]

The nonzero restriction in the finite-sum bijection matters at the upper
neighbor. A target coefficient `b=(n+1)/q` is zero, so every nonzero target has
`b<(n+1)/q`, whence `q*b<=n`. No endpoint term is discarded without a zero proof.

For a prime `p`, the elementary source identity

\[
 v_p(n)=\sum_{r=1}^{N}1_{p^r\mid n}\qquad(0<n\le N)
\]

then shows that the finite superposition `sum_{r=1}^N A_{p^r}(n)` satisfies
exactly the canonical valuation recurrence. Strong induction on `n` proves
equality. All recursive quotient arguments are positive and strictly smaller
than `n`; the case `n=1` is handled separately.

Finally, the upper support lemma `E(a,t)=0` for `t>=2a`, together with the
already checked zero endpoint, removes all terms outside the strict alias
bands. The centered kernel is the natural-coordinate kernel under
`t=a+b`, and the desired formula is

\[
 v_p(c(n))=
 \sum_{\substack{r\ge1\\p^r\le n}}
 \sum_{\substack{a\ge1\\a(p^r-1)<n<a(p^r+1)}}
 C(a,n-ap^r).
\]

Both sums are implemented with explicit finite bounds. No assertion of
uniqueness of the alias band, or bound `n<p^2`, is used.

## Remaining mathematical gap

Contributions from different coefficients and prime-power sources can cancel
in the checked identity. The identity does not prove that every
nontwin center has a prime with nonzero denominator valuation. The preserved
counterexamples to fixed sign, determinant, and individual-neighbor shortcuts
remain relevant.

## Exact public theorem

The namespace is `ResearchCheckpoint.A277439`; `c` is the imported canonical
`OMA.S_oeis_a277439.c`.

```lean
theorem valuation_global_alias {p n : ℕ} [Fact p.Prime] (hn : 0 < n) :
    padicValRat p (c n) =
      ∑ r ∈ (Finset.Icc 1 n).filter (fun r => p ^ r ≤ n),
        ∑ a ∈ (Finset.Icc 1 n).filter
            (fun a => a * (p ^ r - 1) < n ∧ n < a * (p ^ r + 1)),
          globalKernel a ((n : ℤ) - (a : ℤ) * ((p ^ r : ℕ) : ℤ))
```

The definition is
`globalKernel a b = E a (Int.toNat ((a : ℤ) + b))`. Its nonzero terms have
`a>=1` and `-a<b<a`. In particular, the statement has no hidden large-prime,
prime-square, composite-neighbor, or unique-alias assumption.

Reusable intermediate results include `shiftedKernel_recurrence`,
`shifted_sum_reindex`, `aliasValue_recurrence`,
`prime_power_source_expansion`, `valuation_eq_primeAlias`, and
`E_zero_of_ge_two_mul`.

## Reproduction

Use the repository's pinned Formal Conjectures project and Lean **4.33.1**.
The existing `verify_lean.sh` supplies the staging and build instructions for
the canonical statement and frozen prerequisite modules. Once `LargePrime`
and `ValuationKernel` are built in that project, the new module requires only:

```bash
proof_dir=/path/to/open-math-agents/research/oeis-2026-12-01/a277439
project_dir=/path/to/prepared/formal-conjectures
cp "$proof_dir/GlobalValuation.lean" \
  "$project_dir/OMAResearch/A277439/GlobalValuation.lean"
cd "$project_dir"
lake env lean -j1 \
  -o .lake/build/lib/lean/OMAResearch/A277439/GlobalValuation.olean \
  OMAResearch/A277439/GlobalValuation.lean
```

The recorded successful run invoked `lean` directly with an explicit
`LEAN_PATH` containing the same prepared project and dependency build
directories. Its exact command and environment are retained in the log;
this avoids dependence on a persistent editor session.

The source SHA256 is
`02d7b912faddbae1696fc72584ff69aa6ab0b8addfc543f7abe8d7f77a3a8ed5`.
The staged source was checked byte for byte against the repository source.
The canonical statement and the three earlier frozen modules also matched
their staged copies exactly; none was edited for this development.
