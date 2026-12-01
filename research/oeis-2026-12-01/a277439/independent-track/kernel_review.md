# Independent review of the universal valuation kernel

Date: 2026-12-01. Reviewer: the independent OEIS track.

## Result

**The frozen `ValuationKernel.lean` independently compiles successfully, and its mathematical statement matches the canonical A277439 recurrence.** Its six printed theorem dependencies are exactly `propext`, `Classical.choice`, and `Quot.sound`. There is no `sorryAx` or custom axiom in those dependency lists.

This verifies an infinite family of exact valuations and the resulting conditional obstructions. It does not prove the complete A277439 conjecture or guarantee that every remaining index has a suitable prime and nonzero kernel coefficient.

The audited identity is

\[
v_p(c(a(p-1)+t))=E(a,t)
\]

under the hypotheses

\[
p\text{ prime},\quad a>0,\quad 0<t<p,\quad 2a\le p+t+1.
\]

The accompanying `kernel_obstruction` theorem proves that, under these hypotheses, `a ≠ t` and `E(a,t) ≠ 0` imply `c(a(p−1)+t) ≠ a(p−1)+t`.

## Provenance and independent compilation

The audited file SHA256 is:

```text
c506567e88c7f0cd1449a16d7c0b4b9615063d51d00c5ebbd0b99bd5d78f7003  ValuationKernel.lean
```

The source staged for the imported `OMAResearch.A277439.LargePrime` module is byte-identical to the frozen research source; both have SHA256:

```text
0f528543b0295d6e7441c1d3d2e3bd8e75d0c949999a83d10fe8a153cfdf2ba8
```

The staged canonical `OMAStatements.S_oeis_a277439` source and `statements/oeis-a277439.lean` also match exactly; both have SHA256:

```text
f7e22ad9ab5a6553fb242b5bf6297ccd261c2113418f9cabb01609359854bb46
```

From `.oma/formal-conjectures`, the independent command was:

```bash
env PATH=/workspace/scratch/d850dbad56ba/lean-runtime/lean-4.33.1-linux/bin:$PATH \
  lake env lean \
  /workspace/scratch/d850dbad56ba/open-math-agents/research/oeis-2026-12-01/a277439/ValuationKernel.lean
```

It exited with code 0. Output is preserved in `kernel_review_compile.log`. The six audited declarations are `E_recurrence`, `strip_coefficient_eq`, `strip_numerator`, `strip_factor_kernel`, `valuation_lower_strip`, and `kernel_obstruction`.

The canonical statement file contains the still-unsolved theorem `main`, with its original `sorry`. The new declarations do not depend on that theorem: their printed axiom lists contain no `sorryAx`. The proof uses the canonical definition of `c`, its proved positivity and valuation recurrence, and the proved support theorem.

## Mathematical and edge-case audit

### 1. The recurrence is the canonical one

The original products are indexed by `i ∈ Icc 1 (n−1)`. The new `sum_shift` reindexes exactly by `q=i+1 ∈ Icc 2 n`. It retains the two neighboring branches separately and does not discard repeated children that occur in both branches. Thus a child appearing twice contributes twice, as required.

For the present strip, `n=a(p−1)+t ≥ 2`. If `m=n−1` or `n+1` and `q≥2`, then `m/q<n`; the recursion guard is therefore genuinely redundant here. A factor with `q∤m` is 1 and has valuation 0. No factor with argument 0 is used: `n−1≥1`, and a divisor `q` of that positive number cannot exceed it.

### 2. The source is exactly `δ[a=t]`

The hypotheses imply `a≤p` and `n+a=pa+t`. With `0<t<p`, divisibility `p∣n` forces `a=t`; the possible boundary `a=p` instead gives `a mod p=0≠t`.

If `a=t`, then `n=pa`, with `0<a<p`, so `v_p(n)=1`. If `a≠t`, then `p∤n` and `v_p(n)=0`. Thus the source term is 1, not a higher valuation, precisely at the center.

### 3. A contributing child has coefficient `a/q`

Suppose a denominator child `d` has nonzero valuation. The already proved support theorem supplies `b>0` such that

\[
b(p-1)<d<b(p+1).
\]

Write `A=qb`, where the edge has `n+1=qd` or `n=qd+1`. Integer margins give

\[
A(p-1)+q\le n+1,\qquad n+q\le A(p+1)+1.
\]

If `A≥a+1`, the first bound implies `t≥p`, contradicting `t<p`. If `A≤a−1`, the second implies `t≤2a−p−2`; the strip bound implies `2a−p−2≤t−1`, again a contradiction. Therefore `qb=a`.

For a branch written `m=a(p−1)+u`, subtraction then forces `u=qv`, where `d=b(p−1)+v` and `v>0`. This establishes the exact conditions `q∣a` and `q∣u`, and the child parameters `(a/q,u/q)`.

### 4. Zero offset is handled separately, correctly

The public strip theorem excludes `t=0`. The definition `E(a,0)=0` is a convention for an auxiliary kernel, not an assertion that arbitrary values `c(a(p−1))` have zero valuation.

When the original offset is `t=1`, the minus branch has `u=t−1=0`. A nonzero child would first force `qb=a` by the preceding argument; it would then satisfy `d=b(p−1)`, contradicting the strict lower support bound. Thus every term in this branch has valuation 0, exactly matching `E(a/q,0)=0`.

In particular, although every positive `q` divides 0, the formal minus sum at `t=1` still vanishes. This is not an accidental empty-sum assumption. For comparison, unrestricted zero-offset claims would fail: with `p=3,a=3`, the index is 6 and `v_3(c(6))=1`, whereas `E(3,0)=0`. This example is outside the strip hypotheses.

### 5. The induction hypotheses are inherited

For a retained term, `q≥2`, `q∣a`, `q∣u`, and `u>0`. Put `b=a/q` and `s=u/q`. Then:

- `0<b<a`, since `a>0` and `q≥2`.
- `s>0`, since `u>0` and `q∣u`.
- `u≤t+1≤p`, so `s<u≤p`, hence `s<p`.
- `2b≤a≤p≤p+s+1`, so the child strip inequality holds.

These facts justify the strong induction on `a`; no induction hypothesis is used at a zero first argument, zero offset, or unchanged first argument.

### 6. The prime 2 is included

For `p=2`, necessarily `t=1` and `a∈{1,2}`. These give:

| `(a,t)` | `n` | Canonical value | Required valuation | Kernel |
| --- | --- | --- | --- | --- |
| `(1,1)` | 2 | `c(2)=2` | `v₂=1` | `E(1,1)=1` |
| `(2,1)` | 3 | `c(3)=3/2` | `v₂=−1` | `E(2,1)=−1` |

The proof does not silently require an odd prime. The support argument and numerator argument both use only the stated primality and `p≥2`.

### 7. The boundary `a=p` is included

The conditions `a=p`, `t<p`, and `2a≤p+t+1` force `t=p−1`. Therefore the only such index is `n=p²−1`. Its numerator is coprime to `p`, and the kernel is `E(p,p−1)=−1`: among divisors `q≥2` of the prime `p`, only `q=p` occurs, giving the child `E(1,1)=1` in the plus branch. The possible zero-offset minus term at `p=2` vanishes as above.

This recovers the expected square-boundary valuation without imposing `a<p` by mistake.

### 8. The obstruction compares the correct valuations

For `a≠t`, `strip_numerator` gives `v_p(n)=0`. A nonzero value of `E(a,t)=v_p(c(n))` therefore certifies `c(n)≠n`. Central values `a=t` cannot be used this way: `E(a,a)=1` simply agrees with `v_p(n)=1`.

The formal obstruction does not require a smooth-neighbor assumption, so it applies directly whenever its own hypotheses are met. Establishing a suitable prime and a nonzero noncentral coefficient for every unresolved index is still a separate problem.

## Odd-coefficient sign corollary

The following is an independent mathematical consequence of the kernel recurrence. This section does not claim to be a Lean proof; the formalization track is handling it separately.

Set `F(a,b)=E(a,a+b)` and extend it by 0 outside its support `|b|<a`. For odd `a`,

\[
(-1)^b F(a,b)\ge0.
\]

More precisely, its absolute value counts the directed recursion paths that terminate at a central source, and every such path has sign `(-1)^b`.

To see this, every quotient `q` along a path divides an odd first argument, so `q` is odd. A recursion step sends the centered offset to `(b+1)/q` or `(b−1)/q`. Exact division by an odd number preserves parity, and adding or subtracting 1 flips parity. Consequently each edge flips the offset's parity. A contributing path terminates at a source with centered offset 0, so its length has the same parity as its starting `b`. Its recursion sign is therefore `(-1)^b`, independent of the chosen path. The first argument strictly decreases, so the expansion has finitely many paths.

Equivalently, when `a` is odd, `E(a,t)≥0` for odd `t`, and `E(a,t)≤0` for even `t`.

This removes signed cancellation among existing paths for odd `a`. It does not prove that a path exists at every offset. For example, for an odd prime coefficient `a`, the centered kernel has support only at `b=0,±1`, with values `1,−1,−1`; all other offsets vanish. It also does not guarantee a suitable prime representation of every index. Those gaps prevent this corollary from being a solution of the full conjecture.

## Documentation status

The opening paragraph of `h2_formal_notes.md` predates this new formal file and says its deductions have not been formalized. That wording is now stale specifically for the universal lower-strip identity and its noncentral nonzero-kernel obstruction. The upper-strip formula, endpoint closed forms, and later prime-square/cube arguments are not established by `ValuationKernel.lean` merely because they appear in the same notes.

No edits were made to `ValuationKernel.lean`, `LargePrime.lean`, their staged copies, or the canonical statement during this review.
