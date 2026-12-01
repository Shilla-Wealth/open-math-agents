# Round five: the actual quotient language and a failed descent

## Status

**A398769 remains unresolved. No general deficit-preserving descent emerged.**

This round moved from universal local potentials to the actual terminal
quotients of odd-length decimal words over \(\{1,3\}\). It produced three
unrestricted structural theorems about those quotients, and an exact test of
the most immediate source-word compression. None proves or refutes the
original conjecture or the unrestricted weighted valuation inequality.

The complete arguments are in [quotient_language.md](quotient_language.md).
They are elementary human proofs, not Lean formalizations. The verification
agent independently reviewed the group, valuation, cyclic-block, and endpoint
arguments; its audit is stored in the adjacent verification directory.

## What is proved

Let

\[
\mathcal Q_*=
\{A/3^{v_3(A)}:A\text{ is a }\{1,3\}\text{ word of odd length at least }3\}.
\]

All its members lie in \(D=\{11,13,17,19\}\pmod {20}\), and are 3-adic units.

- Every finite suffix compatible with \(D\) occurs in \(\mathcal Q_*\).
- Every finite decimal interior block occurs, including all zero and even
  digit patterns. More strongly, a single explicitly given quotient contains
  every block of any prescribed fixed width.
- Any finite leading block with a nonzero first digit can occur together
  with any admissible finite suffix.

The suffix proof resolves the exact powers-of-3 subgroup modulo \(10^k\)
through its four relevant cosets modulo 80. An all-1 prefix then enforces the
chosen exact 3-adic valuation and odd source length. The joint endpoint proof
uses an irrational rotation of leading mantissas along the allowed exponent
progression; no claim of a small uniform construction bound is made.

For the universal interior patterns, take

\[
r=3k+3,
\qquad
q_r=\frac{10^{3^r}-1}{3^{r+2}}
=\frac{R_{3^r}}{3^r}.
\]

The powers of 10 modulo \(3^{r+2}\) run through every residue congruent to
1 modulo 9. Each length-\(k\) block consequently has at least
\(\lfloor3^r/10^k\rfloor\) cyclic occurrences. This exceeds the number of
positions lost when leading zeros and wraparound are removed.

These are assertions about finite patterns, **not** the assertion
\(\mathcal Q_*=D\). They also impose no useful upper bound on the source
word's cost. They rule out a smaller quotient alphabet or a fixed-size
endpoint filter as the missing argument by itself.

## The weaker condition that a descent would need to control

If \(A\) has length \(m\), has \(d\) digits 3, and has digit sum
\(W=m+2d\), then the original condition for \(N=3A\) is exactly

\[
3^{m+d}W\mid A.
\]

Its 3-adic part requires

\[
\Delta(A):=m+d+v_3(W)-v_3(A)\le0.
\]

Proving \(\Delta(A)>0\) for every such source would suffice to exclude the
pure-\(\{3,9\}\) branch. It is a weaker proposed goal than the earlier
weighted valuation bound, while still stronger than merely excluding the
full divisibility condition.

For the universal-pattern construction, \(m=W=3^r\) and
\(v_3(A)=v_3(W)=r\), so \(\Delta(A)=3^r>0\). The quotient language can
therefore look locally unrestricted even when its sources have a very large
remaining valuation deficit.

## The compression attempt

Replacing `111` by `3` preserves the digit sum and length parity, and reduces
\(m+d\) by one. For a prefix with value \(u\) and suffix of length \(\ell\),
the exact change in the source integer is

\[
A-A'=18(55u+6)10^\ell.
\]

It does not increase \(\Delta\) exactly when
\(2+v_3(55u+6)\ge v_3(A)-1\). Thus it needs a growing-precision condition
on the entire prefix. No argument forces that condition in a hypothetical
minimal violation.

The odd-length word `313111111111111131111` is an exact diagnostic: its
valuation is 12 and its deficit is 15. All thirteen possible single `111`
compressions increase the deficit to at least 19. This word is **not** a
counterexample to the original problem and does not refute a descent lemma
conditioned on an already nonpositive deficit. It rules out the unconditional
compression rule as a complete argument.

## Reproduction and exact checks

Run from this directory:

```sh
python verify_quotient_language.py
```

The script uses only Python's standard library. Its saved result is
[quotient-language-verification.json](quotient-language-verification.json).
It checks:

- exact powers-of-3 orders through decimal precision 24, and complete suffix
  orbit coverage at precisions 4, 5, and 6;
- nine symbolic terminal-quotient witnesses, verifying exact source valuation,
  odd source length, requested suffix, leading digits, and positive deficit
  without materializing the enormously long source words;
- exact long-division constructions containing all 10 one-digit, 100 two-digit,
  and 1000 three-digit blocks in their canonical expansions;
- every possible single `111` compression of the diagnostic word.

| Block width | All-1 source length | Quotient digit length | Distinct canonical blocks |
|---:|---:|---:|---:|
| 1 | 729 | 726 | 10 |
| 2 | 19,683 | 19,678 | 100 |
| 3 | 531,441 | 531,435 | 1,000 |

These finite constructions audit the arbitrary-length formulas. They do not
extend the counterexample-search bound. The missing ingredient is still a
proof controlling the correlation between source digit cost and removed
3-adic valuation, or a rigorously verified original counterexample.
