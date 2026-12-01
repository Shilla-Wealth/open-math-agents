# The top source is odd; the lower parity still needs arithmetic control

Date: 1 December 2026. This is a tightly scoped follow-up to
[`README.md`](README.md), not a solution of the exceptional family.

For every parameter in that note, including \(r=1\),

\[
w=3\cdot2^{r-1}-1\equiv2\pmod3.
\]

Thus \(w\) is not a square, and its divisor count \(\tau(w)\) is even.
The proven highest-source value \(\tau(w)-1\) is therefore **odd**.
Consequently the exact reduction has the parity form

\[
v_2(c(n))\equiv1+L_r\pmod2,
\qquad L_r=\sum_{j=1}^{r}F_{2^j}(n).
\]

Since \(v_2(n)=1\), any odd value of \(L_r\) excludes \(c(n)=n\).
This is a sufficient parity criterion; even \(L_r\) is not a candidate
counterexample by itself.

The small prime parameters have the following exact data:

| r | \(\tau(w)\) | \(L_r\) | Is \(L_r\) odd? |
| ---: | ---: | ---: | --- |
| 1 | 2 | 5 | Yes |
| 3 | 2 | 34 | No |
| 7 | 2 | 1191 | Yes |
| 11 | 4 | 31603 | Yes |

Thus a parity theorem covering every prime parameter already requires
separate treatment of \(r=3\), which is individually excluded by its
exact valuation 35 (and by the existing H1 result).

A single targeted check refutes the stronger claim that \(L_r\) is
odd for every \(r\equiv3\pmod4\) with \(r\ge7\), without a primality
guard. At

\[
r=15,\quad p=98303=197\cdot499,\quad n=p^2+1=9663479810,
\]

one has

\[
w=49151=23\cdot2137,\quad \tau(w)=4,
\quad v_2(c(n))=785011,
\quad L_{15}=785008\equiv0\pmod2.
\]

This input is **not** in the exceptional prime family: its proposed
\(p\) is composite. It is in the all-parameter domain of the proved
source identity. The example shows that the positive top source and
the exponent congruence alone do not force the lower parity. It does
not disprove a more restrictive parity lemma for prime parameters
\(p=3\cdot2^r-1\), \(r\ge7\); no such lemma is proved here.

`parity_followup.py` computes the displayed valuation directly from the
canonical recurrence and independently checks its parity by a descending
source-DAG expansion over the field with two elements. Its scope is
exactly this one additional parameter, not a parameter or integer-prefix
scan. The saved output is `parity_followup.json`.

```sh
python research/oeis-2026-12-01/a277439/exceptional_square_continuation/parity_followup.py
```
