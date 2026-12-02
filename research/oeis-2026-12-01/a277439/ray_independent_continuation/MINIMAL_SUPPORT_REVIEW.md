# Independent review of the minimal-support continuation

The written claims in `../minimal_support_continuation/README.md` are
accepted with their stated hypotheses and scope. The unrestricted A277439
conjecture remains open. This review covers the near-multiple lemma,
prime-power inheritance, the exact `p=269` cancellation, the smaller size
formula, and the stronger sharp size theorem.

## 1. Near-multiple lemma: accepted

For an odd target prime `r`, `1<=a<r`, and either sign, the asserted formula
at a **composite** outer index is

\[
b_r(ar+\epsilon)=-(\tau(a)-1)
 -\mathbf1_{2\mid a}\,b_r((a/2)r+\epsilon).
\]

The separate zero rules at `a=1` and at prime outer indices are necessary.
I checked the source term as well as both neighboring branches:

- The ordinary integer source is zero. Since `ar+epsilon<=r^2-1`,
  the affine closure argument excludes a source path from each proper
  prime factor, including its positive factor-prime substitution edges.
- At `ar`, the support inequality forces `kQ<=r-1`, and its residue
  modulo `r` forces offset zero. Only proper divisor indices `r*j`
  survive. For `j<r`, each has coordinate one, giving `tau(a)-1`.
- At `ar+2epsilon`, a cofactor `k>=3` would give
  `|kB|<=r-k<=r-3` and `kB=2epsilon (mod r)`. The only possible
  integer representative is `2epsilon`, which is not divisible by
  `k>=3`. Thus only cofactor two can survive, precisely when `a` is even.

Induction on `a` gives

\[
-(\tau(a)-1)\le b_r(ar+\epsilon)\le-1
\]

at each composite index with `a>=2`. For even `a`, the upper bound follows
from `tau(a)>tau(a/2)`. A smaller prime stop gives zero and is already
included in the induction interval. The small boundary `r=3` does not
create a residue exception: its permitted cofactor interval excludes
both nonzero representatives altogether.

## 2. Prime-power inheritance: accepted with the stated guards

Under odd primes `q,r`, `j>=3`, `r|(q^j+/-1)`, and `r^2>=q^j+1`,
write `q^j=a*r+epsilon`. Parity gives even `a`; the square bound gives
`a<=r`, and `r` is odd, so `2<=a<r`. The preceding lemma gives
`b_r(q^j)<0`. Every lower power is a proper divisor of `q^j`, so closure
sets its coordinate to zero. Consequently

\[
B_r(D(q^{j+1}))=b_r(q^j)<0.
\]

The claimed extension to a prime or semiprime opposite neighbor is valid.
The square bound and `j>=3` imply `r>q+2`; the opposite neighbor is
`epsilon*q+/-2 (mod r)`, which is nonzero. Its proper-divisor columns
are therefore prime-index basis columns different from `r`.

The `j>=3` condition is not dropped. Nor is this advertised as new H2
quartic coverage: the prime-opposite inheritance was already established,
and a semiprime opposite a quartic branch is H1.

## 3. Exact quartic scalar failure: independently confirmed

`review_minimal_support.py` builds ordinary canonical prime-valuation
columns directly from the original recurrence, with proper divisors
enumerated by trial division. It then performs descending elimination
using the canonical columns at odd prime indices. This shares neither
the reviewed recursive source-substitution implementation nor its
descending composite-column rewrite.

The entire saved basis vector for `D(269^4)` agrees, including:

| Index | `B_269(c(index))` | Ordinary `v_269(c(index))` | Residual height |
|---:|---:|---:|---:|
| 269 | 1 | 1 | 0 |
| 72361 | 2 | 2 | -1250 |
| 19465109 | -3 | -7 | -30923 |
| Product `D(269^4)` | 0 | -4 | -32173 |

The cubic neighboring products have basis coordinates `17` and `-11`.
The fixed actual root is

\[
n=5236114320,\qquad n-1=71\cdot73748089,\qquad n+1=269^4.
\]

Both factors of `n-1` are prime. The two composite children are `269^2`
and `269^3`, and the full `B_269(S(n))` is zero. However this root is
H1, and its large-prime ordinary coordinate is

\[
v_{73748089}(S(n))=1.
\]

The example refutes the unrestricted own-basis quartic scalar lemma,
including an actual semiprime opposite branch. It does not refute the
H2-only or prime-opposite scalar question and is not an original unit.

The independent check also confirms all 68 already-declared near-multiple
offset examples. Its saved result is `minimal_support_review_checks.json`.
Reviewed artifacts:

- `audit_minimal_support.py` SHA-256:
  `981e0688eb1d3a3df4c2f0d692e1786edc51d7a68ca1cb743b6e371a875ec4fe`.
- `minimal_support_checks.json` SHA-256:
  `8e1cbc977adc9c9490fb59c9d28b358e1751aa4914a70d38107b779c5c916204`.

## 4. Size exclusions and the H2 structural conclusion

The exact formula under `q^2<4p` is correct. The only potentially
contributing children are `p` and `2p-1`, leading to

\[
b_p(q^2)=-\mathbf1_{q^2=2p-1}
 +\mathbf1_{q^2=4p-3,\ 2p-1\text{ composite}}.
\]

The stronger theorem `q^2<10p-1 => B_p(D(pq^2))>=1` has a complete
independent path proof in `SHARP_SUPPORT_REVIEW.md`. It retains all
positive factor-prime edges and both inner and outer prime stops. That
theorem works for either orientation and any prime or semiprime opposite
neighbor, without H2.

The separate purely arithmetic H2 semiprime exclusion is proved in
`MINIMAL_SEMIPRIME_REVIEW.md`. Combined with the existing support
classification, it leaves a prime opposite neighbor for a hypothetical
H2 unit with exactly two composite children. The remaining mixed size
condition is `q^2>=10p-1`. The endpoint factorization of the **lower**
opposite does not remove the upper-prime endpoint.

`review_sharp_support.py` independently checks 64 declared support
boundary values and nine declared size cases, including all prime-stop
types used by the proof. It also checks the scope boundary `n=362`,
an actual H2 semiprime configuration in the previously excluded
repeated-largest-prime class. Results are in
`sharp_support_review_checks.json`; every assertion passed.

No original-root search interval was extended by this review. These
finite checks audit the implementation and boundary cases; the uniform
statements rest on the written proofs. No new Lean verification is claimed.
