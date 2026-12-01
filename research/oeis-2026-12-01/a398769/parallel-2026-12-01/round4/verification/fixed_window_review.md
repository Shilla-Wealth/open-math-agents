# Independent review: the fixed-window potential obstruction

## Verdict and scope

The unrestricted human theorem in
`../theory/fixed_window_obstruction.md` is valid under its stated hypotheses.
For a fixed-window additive decimal potential, up to a uniformly bounded
correction, a uniform multiplication-by-3 gain on

```text
D = {n >= 1 : n mod 20 belongs to {11,13,17,19}}
```

and a digit-sum ceiling on the normalized `{1,3}` words force

```text
delta <= log_10(3).
```

This is a theorem about a particular proposed method, not a proof or
counterexample for A398769. It does not exclude a nonlocal potential,
an arbitrary finite-state method, or a multiplication condition restricted
to a smaller set of actual quotients. The exact domain `D` matters.

The proof is elementary and has been independently checked below. It is
**not kernel-checked in Lean**. The finite graph and quotient examples in
the arithmetic auditor check implementation details; they are not the
justification for the unrestricted quantifier.

## 1. Reachability and pumping preserve the required domain

For a window of `k+1` digits, the state `(x,c)` stores `k` pending input
digits and the carry entering their units end. Appending `k+1` zeroes
from any state removes all old pending digits and then removes the final
carry, reaching `(0,0)`.

From `(0,0)`, append a digit selected from `0,4,7` and then append the
desired `k`-digit block from units to high end. The selected digit is
removed on the last of those `k` subsequent transitions, producing the
desired carry `0,1,2`. The pending block is then exactly the desired
block. This checks the claimed arbitrary-`k` strong connectivity,
including the ordering of the appended digits.

In actual integers, beginning with low digits `11` and appending enough
zeroes enters `(0,0)` while fixing the integer modulo 20 at 11. The
higher digits can then encode any desired path and any number of repetitions
of an interior cycle. Terminating with leading digit 1 is legitimate:
the final output digit is `3+c`, in `{3,4,5}`, and no carry remains.
Thus the input and output are both canonical words with the same length.
The fixed paths and boundary windows contribute a bounded error independent
of the number of repetitions. A negative-cost cycle would make the
potential difference tend to minus infinity, contradicting any fixed
universal lower bound. Every cycle therefore has nonnegative cost.

## 2. The stationary flow calculation is exact

Each vertex has ten outgoing edges. For a specified target vertex, its
new high digit is fixed, while the removed old digit `a` and old carry
`c` range over the thirty pairs with `0<=a<=9`, `0<=c<=2`.
The values `3a+c` run once through `0,...,29`. Each target carry occurs
exactly ten times, proving indegree ten.

For all windows `X` and all three entering carries, `3X+c` similarly
runs once through a consecutive interval of three times the window-base
length. Reduction modulo that window base makes every output window
occur three times, matching every input window's multiplicity. Hence
the flow giving weight one to every edge has total cost zero.

Every nonnegative stationary finite flow decomposes into directed cycles.
After subtracting one specified simple cycle from the all-one flow, the
remaining flow is still nonnegative and stationary. Since all cycle costs
are nonnegative, the total-zero identity forces that specified cycle's
cost to be zero. Decomposition then covers every closed walk. There is no
assumption that a numerical optimizer has found all cycles.

The constant cycles `1 -> 3` with carry zero, `3 -> 9` with carry zero,
and `3 -> 0` with carry one equate the constant-window weights for
digits `0,1,3,9`. Calling the common value `c`, the ceiling on arbitrarily
long strings of 1s gives `c<=1`. Odd lengths alone suffice for this limit.

## 3. Padded multiplication really is a circular carry trace

Suppose a padded length-`L` input and its triple both fit in `L` digits.
Ordinary multiplication starts and ends with carry zero. Repeating the
input and carry sequence cyclically therefore gives a valid closed
walk in the interior graph. This remains true for windows crossing the
padding boundary: after the high end, the entering carry has returned to
the same zero used at the units end. Thus the cyclic window sums of the
input and output are equal.

For `L=3^t`, the integer

```text
q_t = (10^L-1)/3^t
```

exists by the elementary lifting identity. Modulo 20 its residue is
`-3^(-t)`, which lies in `D`; multiplication by 3 permutes the four
residues in `D`. Every intermediate triple fits in `L` digits and the
last word is all nines. Consequently the cyclic sum of the zero-padded
quotient is exactly `L*c`.

## 4. A fully uniform boundary estimate

Let `W` be the maximum absolute window weight and let `M` bound the
absolute value of the correction `E(n)`. Write the actual quotient length
as `m` and the number of leading padding zeroes as `h=L-m`. Once
`m,h>=k`, the padded cyclic word has:

- `m-k` unchanged interior windows of the canonical quotient;
- `h-k` all-zero windows, each with weight `c`;
- exactly `2k` boundary windows.

It follows directly that

```text
|F(q_t) - (L-h)*c| <= 3*k*W+M,
|F(10^L-1) - L*c| <= k*W+M.
```

The errors are independent of `t`, even when `E` depends on the entire
integer. Canonical digit-length inequalities give
`|h-t*log_10(3)|<1`. Both `m` and `h` tend to infinity, so any initial
small cases do not affect the limit.

Telescoping the universal gain over the `t` multiplication steps gives

```text
t*delta <= h*c + 4*k*W+2*M.
```

After division by `t`, the conclusion is
`delta<=c*log_10(3)<=log_10(3)`. No lower bound on the potential is needed.

The stated sharpness example is valid: constant window weights equal to
one give the interior sum `max(decimal_length(n)-k,0)`, and its difference
from `log_10(n)` is uniformly bounded. Thus `F(n)=log_10(n)` belongs to
the stated class and attains the upper bound.

## 5. Independent exact certificates and arithmetic audit

[audit_fixed_window.py](audit_fixed_window.py) imports no generator, model
builder, numerical optimizer, or third-party mathematical library. It
independently reconstructs all path inequalities by their mathematical
meaning, then checks both the supplied rational primal assignment and the
dual linear combination with exact `Fraction` arithmetic. The verified
LP optima are:

| Window model | Domain | Exact LP optimum |
|---|---|---:|
| Adjacent digits | Integers prime to 10 | `2/5` |
| Adjacent digits | `D` | `2/5` |
| Three consecutive digits | Integers prime to 10 | `8/17` |
| Three consecutive digits | `D` | `8/17` |

The graph checks use explicit digit tuples and column multiplication,
independently of the formula in the theory implementation. For memories
1, 2, and 3 they verify every asserted reachability path, indegree and
window multiplicity, and constant cycle. Six repunit-quotient examples
check every circular window across all multiplication steps, including
those crossing the padding boundary.

The auditor also checks the simple pair-potential witness

```text
F(n)=decimal_length(n)+b(leading_digit(n))/5,
b(1),...,b(9)=(0,1,2,2,2,3,3,3,4).
```

The exact leading-mantissa intervals show gain at least `2/5` for every
positive integer. Its correction is nonnegative, so `F(n)>=1`; for
`{1,3}` words the correction is zero when the leading digit is 1 and
only `2/5` when it is 3, below that digit's contribution above one.
Thus the simple witness meets the normalization independently of the
larger rational certificate.

The saved [fixed-window-independent-audit.json](fixed-window-independent-audit.json)
contains all input hashes and explicitly distinguishes finite arithmetic
checks from the unrestricted human theorem. Reproduce with:

```sh
python audit_fixed_window.py
```
