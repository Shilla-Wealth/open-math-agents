# Independent review: A277439 large-prime obstruction

Date: 2026-12-01. Review outcome: the proposed valuation formula is valid under the hypotheses below. The equality boundary can be included. This is an independently checked mathematical derivation, not a Lean-verified proof; no novelty claim is made.

## Statement reviewed

Let the positive rational sequence satisfy `c(1)=1` and, for `n>=2`,

\[
c(n)=\frac{n}{\prod_{d\mid n-1,\ d<n-1}c(d)\;\prod_{d\mid n+1,\ d<n+1}c(d)}.
\]

The divisors in these products are positive. Factors `c(1)=1` can be added or omitted without changing the recurrence. The two products remain separate: a divisor occurring in both contributes twice. This is the recurrence represented in [OEIS A277439](https://oeis.org/A277439) and the [repository statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a277439.lean).

Let `p` be prime, `epsilon` be either `+1` or `-1`, and assume

\[
n=ph+\epsilon,\qquad h\ge2,\qquad n+1\le p^2.
\]

Write `h=2^a u` with `u` odd. Then

\[
v_p(c(n))=-\left[\left(\left\lfloor\frac a2\right\rfloor+1\right)\tau(u)-\mathbf1_{a\text{ even}}\right]<0.
\]

Here `v_p` is the usual integer-valued valuation on nonzero rational numbers, and `tau` is the number of positive divisors. In particular `c(n) != n`, since `p` does not divide `n`.

## Derivation

### 1. Expand the valuation recurrence as paths

Put `e(m)=v_p(c(m))`. The defining recurrence gives

\[
e(m)=v_p(m)-\sum_{d\mid m-1,\ d<m-1}e(d)-\sum_{d\mid m+1,\ d<m+1}e(d).
\]

For `m>=2`, every divisor with a potentially nonzero valuation is smaller than `m`. Iterating gives a finite sum over paths, with sign `(-1)^ell` for a path of length `ell`, ending at a source term `v_p(m)`. A source term need not be a leaf of the divisor graph: a path is allowed to stop at every source in the algebraic expansion.

Every relevant terminal index is `jp`. All indices are at most `n < p^2`, so its source valuation is exactly 1. The length-zero source at `n` is zero because `n == epsilon (mod p)`.

A path has equations

\[
n=q_1d_1+\epsilon_1,\quad d_1=q_2d_2+\epsilon_2,\quad\ldots,\quad d_{\ell-1}=q_\ell jp+\epsilon_\ell,
\]

where all `q_i >= 2` and every `epsilon_i` is a sign. Thus

\[
n=Qjp+B,\qquad Q=\prod_iq_i,
\]

\[
B=\epsilon_1+q_1\epsilon_2+q_1q_2\epsilon_3+\cdots+q_1\cdots q_{\ell-1}\epsilon_\ell.
\]

The geometric domination from `q_i>=2` gives `|B| <= Q-1`. A nonempty path offset cannot be zero: for length at least two it is congruent to `epsilon_1` modulo `q_1`, and for length one it equals that sign.

### 2. Control the modular endpoint

Since `j>=1`,

\[
n\ge Qp-(Q-1)=Q(p-1)+1.
\]

Together with `n<=p^2-1`, this implies `Q<=p`.

If `Q<p`, then `B == epsilon (mod p)` and

\[
|B-\epsilon|\le Q<p,
\]

so `B=epsilon`.

If `Q=p`, primality of `p` forces a one-edge path. Its equations and `n<=p^2-1` force `j=1`, `n=p^2-1`, and `B=-1`. For odd `p`, the assumed congruence forces `epsilon=-1`. For `p=2`, the alternative `epsilon=+1` would give `h=1`, which is excluded. Therefore `B=epsilon` also in this equality case.

This is why the proof supports `n+1<=p^2`, including equality. Under the stricter condition `n+1<p^2`, the case `Q=p` cannot occur.

More explicitly, at the boundary `n=p^2-1` for odd `p`, any path with `Q<p` would have `B=-1`, hence `Qj=p`. Primality and `Q>=2` force `Q=p`, a contradiction. Thus the only path is the single edge from `p^2-1` to `p`, with multiplier `p` and sign `-1`, contributing valuation `-1`. For `p=2` the boundary is `n=3`, and directly `c(3)=3/2`, so its 2-adic valuation is also `-1`. This is precisely the formula for the permitted boundary choice `epsilon=-1`, `h=p` (with `h=2` when `p=2`).

### 3. Classify all paths with offset equal to epsilon

For length at least two, write `B=epsilon_1+q_1 C`, where `C` is the offset of the remaining path and hence is nonzero. If `B=epsilon`, then

\[
q_1 C=\epsilon-\epsilon_1.
\]

The right side is either 0 or `2 epsilon`; nonzero `C` rules out 0. Therefore `epsilon_1=-epsilon`, `q_1=2`, and `C=epsilon`. Repeating shows that all outer multipliers are 2 and all outer signs are `-epsilon`; the innermost sign is `epsilon`, while its multiplier `q>=2` is arbitrary.

Writing `r=ell-1` for the number of outer edges, the terminal equation is exactly

\[
h=2^r qj.
\]

Conversely every factorization of this form gives a valid path. Its states strictly increase when reconstructed outward, and terminal index `jp>=2` ensures all factors are legitimate proper-divisor factors rather than the irrelevant `c(1)` terms.

### 4. Count paths with their signs

For a fixed `r=0,...,a`, there are `tau(h/2^r)-1` factorizations `qj=h/2^r` with `q>=2`, excluding only `q=1`. Each contributes `(-1)^(r+1)`. Consequently

\[
e(n)=-\sum_{r=0}^{a}(-1)^r\big[(a-r+1)\tau(u)-1\big].
\]

The two elementary alternating sums are

\[
\sum_{r=0}^{a}(-1)^r(a-r+1)=\lfloor a/2\rfloor+1,
\qquad
\sum_{r=0}^{a}(-1)^r=\mathbf1_{a\text{ even}},
\]

giving the stated formula. If `a=0`, the condition `h>=2` makes `u>=3`, so `tau(u)-1>=1`. If `a` is odd, the bracket is at least 1. If `a>=2` is even, it is at least 2 minus 1. Hence the valuation is negative in all cases.

## Endpoint and bookkeeping pitfalls

- The bound `|B|<Q` alone does not immediately give `Q<p`; first derive `Q<=p`, then handle the prime-product equality case.
- An unrestricted version allowing `h=1` has an exception at `p=2,n=3,epsilon=+1`: the formula gives 0 whereas `c(3)=3/2` has valuation -1. The stated `h>=2` theorem avoids it. For odd `p`, the same argument also establishes the formula for `h=1`.
- Divisors shared by the two neighboring integers must be counted twice. The path expansion retains branch identity, even if two branches reach the same index.
- Terminal source terms are not required to be graph leaves. Each source contributes through every path reaching it.
- `c(1)` terms contribute zero valuation and can safely be omitted. The expansion should never use `v_p(0)`.
- The formula proves an obstruction, not the full conjecture. It leaves cases where the composite neighboring numbers have no sufficiently large prime factor.

## Independent finite check

`independent_formula_check.py` computes valuations directly from both divisor sums, separately preserving duplicate occurrences, and compares with the closed formula. It tests all primes from 2 through 101 and every `n<=p^2-1` for each prime, with both signs and `h>=2`.

All 2,244 qualifying cases passed, including all 26 square-boundary cases. The minimum positive bracket was 1. A separate check with `h=1` found exactly the small exception described above. The maximum index was 10,200. Results are recorded in `independent_formula_check.json`.

Reproduce using Python with SymPy installed:

```bash
python independent_formula_check.py
```

The finite check supports the derivation but is not its proof and has not been compiled or checked in Lean.
