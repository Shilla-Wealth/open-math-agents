# Status and primary-source review — 1 December 2026

## Original target

The unchanged canonical statement is `statements/oeis-a398769.lean`:

```lean
∀ k : ℕ, k % 2 = 1 →
  (Nat.digits 10 k).prod * (Nat.digits 10 k).sum ∣ k →
  1 ∈ Nat.digits 10 k
```

The starting checkpoint is commit
`719f9a70e6ba05052cbc10172b2cb89826ad1b32`. All 16 files in its A398769
research directory were checked byte-for-byte against GitHub's Git blob
SHA-1 identifiers before new work began. The new work is isolated in
`parallel-2026-12-01` and the remote branch
`research/a398769-parallel-2026-12-01`. No A277439 files are changed.

## Current problem status

- [OEIS A398769](https://oeis.org/A398769/internal): the retrieved OEIS
  record still describes the digit-1 assertion as a conjecture. Its indexed
  record gives Chai Wah Wu as author and 3 November 2026 as the original date.
  Direct live retrieval returned HTTP 403, so the indexed record is not
  treated as a guaranteed real-time OEIS status check.
- [Left to Solve problem page](https://lefttosolve.com/p/oeis-a398769):
  the live page retrieved on 1 December 2026 labels the original problem
  open. It shows conditional reductions, not a completed solution.
- The [contributor activity page](https://lefttosolve.com/a/davidNbreslauer)
  lists merged reductions `oeis-a398769.R1.H1.R1` and
  `oeis-a398769.R1.H2.R1`. Reading their actual Lean source through GitHub
  confirms that their hard conclusions are hypotheses of conditional
  reduction theorems. A merged reduction is not a proof of its hypotheses.

The two new upstream reduction source snapshots are stored in `upstream/`
for exact reproducibility. Their Git blob hashes at retrieval were:

| File | Git blob SHA-1 |
| --- | --- |
| `oeis-a398769.R1.H1.R1.lean` | `7c09b23a04974934ceb43e3d9d9a4210060c7e2e` |
| `oeis-a398769.R1.H2.R1.lean` | `91204ece0cd8806ed85ddd54711337eba9358953` |

The mixed-digit reduction's first hypothesis asks for at most two cyclic
rotations divisible by nine times the digit product, a stronger bound of
one under a product-size inequality, and primitivity when any such rotation
exists. This continuation develops proofs of those structural statements.
The reduction's second hypothesis still rules out the full divisibility
condition on the eligible primitive rotations; it remains the substantive
unresolved step. See the proof files and their precise verification status.

## Relevant primary literature

Qizheng He and Carlo Sanna, *Counting numbers that are divisible by the
product of their digits*, [arXiv:2403.14812v2](https://arxiv.org/html/2403.14812v2),
revised 3 April 2024.

The paper studies Zuckerman numbers in general bases. Its counting bounds
do not imply that this particular restricted set is empty. Its decimal
lower-bound construction uses the alphabet `{1,2,4,8}`, so it supplies no
counterexample to the odd, digit-1-free conjecture. Section 7 provides
enumeration, dynamic programming, and meet-in-the-middle methods useful
for exact computational checks. The paper clearly separates its proved
bounds from its distribution heuristic; the heuristic cannot certify
nonexistence at arbitrary length.

Related primary sequence records are
[A007602](https://oeis.org/A007602) (digit-product divisibility) and
[A049102](https://oeis.org/A049102) (digit-product-times-sum divisibility).
No retrieved source supplied an unrestricted proof or a verified
counterexample to the exact A398769 target. This is a statement about
the sources checked, not a claim of an exhaustive review of all literature.

Jan-Hendrik Evertse, *The p-adic Subspace Theorem*, May 2011,
[Theorem 1.1 and following remark](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf).
The stated rational form of the theorem supplies the finiteness argument
for the two-5 branch developed in `theory/sparse_branch_finiteness.md`.
The source explicitly identifies the ineffectivity of the theorem: it does
not give a method for determining the exceptional subspaces. Accordingly,
this application is saved as a reviewed human finiteness proof, without
a numerical cutoff, and is not used as an axiom in any Lean file.
