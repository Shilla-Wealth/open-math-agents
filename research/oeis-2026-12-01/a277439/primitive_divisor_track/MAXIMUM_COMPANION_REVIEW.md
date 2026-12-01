# Independent review of the largest actual companion-child obstruction

1 December 2026. Reviewed
`../integer_relation_track/ACTUAL_SUPPORT_DESCENT.md`.
**The conditional obstruction, automatic composite-maximum corollary,
all four infinite families, and the later square-bound generalization
are accepted.** These are partial results
for the original statement, not an unrestricted solution.

## 1. Complete-support valuation

At an even root the two odd neighbors are coprime. Their proper-divisor
sets are therefore disjoint, and every selected odd index occurs once.
For `M=2ell+/-1`, every selected index is below `3ell`, so the direct
canonical upper-band identity gives

\[
v_\ell(S(n))=a_\ell-a_{2\ell-1}-a_{2\ell+1}.
\]

This identity is valid at the exact endpoints `2ell-1` and `2ell+1`.
One way to check it directly is to note that every child of such an
index is below `2ell-1`, where only the ordinary source at ell can
contribute. The only possible even neighboring multiple is `2ell`.

Write the branch containing M as `m=qM`. Properness and oddness give
`q>=3`. With `q+2<ell`, the residues of the two branches modulo ell
are nonzero representatives of signed `q` and `q+/-2`; none has
absolute value reaching ell. Thus ell is absent from both complete
branches. The corresponding signed `q+/-1` representatives show
`ell` does not divide n either.

If `M=2ell-1`, the other companion exceeds the global maximum. If
`M=2ell+1`, put `r=2ell-1`. The relevant residues modulo r are
`2q,2q-2,2q+2`, all strictly between zero and r under the same bound.
Thus r is absent from both branches. Exactly one companion occurs,
and its multiplicity is one. Consequently

\[
v_\ell(S(n))=-1,\qquad v_\ell(n)=0,
\qquad v_\ell(c(n))=1.
\]

No assertion about the signs of other coordinates is used. The result
proves S(n) nonintegral and c(n) unequal to n; it does not infer that
c(n) itself is nonintegral from its positive ell-coordinate.

## 2. Composite maximum and family boundaries

Since M is the largest proper divisor of its branch, q is the branch's
least prime factor. If M is composite, all its prime factors are at
least q and it contains at least two such factors, so `M>=q^2`.
For `ell>=7`,

\[
(\ell-2)^2-(2\ell+1)=(\ell-3)^2-6\ge10>0.
\]

Hence `q^2<=M< (ell-2)^2`, giving exactly `q+2<ell`. This argument
does not apply automatically to a prime maximum, and the note does
not assert otherwise.

For each `n=6ell+delta`, `delta` in `{-4,-2,2,4}`, the selected
branch is `3M` with `M=2ell-1` or `2ell+1`. The other branch is odd
and not divisible by three. If composite, its largest proper divisor
is at most `(3M+2)/5<M`; if prime, it contributes no child. This proves
the required *global* maximum, not merely a maximum within one branch.
Now q=3 and `ell>=7` supplies the strict inequality. All four signs
and the least admissible prime are covered.

The strict boundary is necessary for the uniform assertions. At
`ell=5`, the roots 26 and 34 have q=3, so `q+2=ell`, and their
five-coordinate in S is zero. In particular 26 has composite maximum
9 and is H2, so the composite-maximum corollary cannot simply lower
its prime bound to five.

## 3. Independent exact audit

`review_maximum_companion.py` imports only this reviewer's literal
quotient-indexed canonical Fraction evaluator. It imports no originating
actual-support implementation. Its inputs are exactly the four minimal
family roots `38,40,44,46` at ell=7, the declared q=5 example
`126` at ell=13, and the two excluded endpoints `26,34` at ell=5.
All checks passed: complete branch supports, their disjointness and
maximum, companion absence, exact S and c fractions, and all displayed
valuations. The results are in `maximum_companion_review_results.json`.

No prefix or prime-parameter scan was performed. The infinite conclusions
rest on the preceding argument, not on these seven fixed checks. The
argument still requires the maximum to have the specified prime
companion form; it supplies no descent for every remaining maximum.

## 4. Generalization using the square bound at the original root

The later section 3 of the originating note is also accepted. Its
hypotheses are an even root with global maximum M, an odd prime ell
dividing M-1 or M+1, and `ell^2>=n+1`. The resulting conclusion is
`v_ell(S(n))<0` and `v_ell(c(n))>0`; the positive valuation need not
equal one in this more general statement.

### Generalized source exclusion

Let `0<R<=ell^2-1`, with `R == epsilon*r (mod ell)` and
`1<=r<ell`. Suppose `d|R`, with cofactor `k=R/d>r`. A hypothetical
path from d to an ell-divisible source has
`d=Qt+B`, `t>=ell`, `|B|<=Q-1`. The same square argument as the
earlier support theorem yields `kQ<=ell`. Thus

\[
|kB|\le\ell-k<\ell-r.
\]

Every representative of the required congruence other than the selected
`epsilon*r` has absolute value at least `ell-r`. The only possible
remaining equality, `kB=epsilon*r`, contradicts `k>r`. This excludes
the entire source closure, not just its signed total.

The boundary statement requires **odd d>1** explicitly. If `k=r`,
then `r(d-epsilon)` is divisible by the prime ell; since `0<r<ell`,
one has `d == epsilon (mod ell)`. Oddness and `d>1` make
`d-epsilon` a positive even multiple of ell, with quotient at least
two. Together with `ell^2>=d+1`, this allows the checked large-prime
theorem and gives a strictly negative coordinate. The extra `d>1`
condition must not be dropped merely by calling d a proper divisor.

### Verification of both actual branches

Write the selected branch as `m=qM` and the opposite branch as
`R=m+2eta`. Maximality makes q the least prime divisor of m, so
q is odd and at least three. Since M is odd, greater than one, and
congruent to epsilon modulo ell, `M>=2ell-1`. The root bound implies
`ell^2>=3(2ell-1)`, forcing `ell>=7`. If `q>=ell-2`, then

\[
m\ge(\ell-2)(2\ell-1)>\ell^2,
\]

a contradiction. Hence `q+2<ell`. The residues of both branches and
of n are therefore nonzero modulo ell. This also excludes the possible
equality `n+1=ell^2`, so both branches satisfy the strict square bound
required by the support lemma.

Every cofactor in the selected branch is at least q. With residue
magnitude q, all cofactors above q are excluded; only M remains, with
strictly negative coordinate.

For the opposite branch, a cofactor at most `q-2` would give a divisor
larger than M. Cofactor q would imply `q|2`, which is impossible.
Oddness therefore forces every cofactor to be at least `q+2`.
Its residue has magnitude `q-2` or `q+2`. In the first case every
child is excluded. In the second, only cofactor `q+2` can remain.
When present, its child is odd and congruent to epsilon modulo ell.
It also exceeds one: `R>=qM-2>q+2`. The qualified boundary argument
therefore makes this additional coordinate strictly negative too.
This verifies the exact one-or-two-child formula (7), with no missing
positive contributor or equality endpoint.

### Independent mechanism checks and remaining H2 limitation

`review_square_maximum.py` uses a separate literal canonical Fraction
recurrence and verifies three fixed roots. At n=18230, ell=1013,
the only nonzero selected coordinate is `e_1013(6077)=-2`. The prime
other neighbor 18229 and `103^2<18231` certify that this previously
saved root is H2. At the two explicit roots n=926 and n=934, ell=31,
the surviving pairs are respectively `{309,185}` and `{311,187}`.
Each child has coordinate -2, so the complete S-coordinate is -4.
The full child sets and exact S and c fractions were checked.

The same script independently verifies the factorization-only limitation

\[
n=311468,\quad n-1=13^2\cdot19\cdot97,
\quad n+1=3\cdot47^3.
\]

All factors are prime, their squares are below n+1, and the branch
maxima are 23959 and `M=103823=47^3`. Thus this is a genuine H2 root
with the claimed global maximum. The factorizations

\[
M-1=2\cdot23\cdot37\cdot61,
\qquad M+1=2^4\cdot3^2\cdot7\cdot103
\]

show that every available neighboring prime misses the required root
square threshold. No canonical value at 311468 or 103823 was computed
in this scope check. The certificate is saved in
`square_maximum_review_results.json`.

The generalized criterion therefore retains a concrete availability gap
inside H2. Its correct proof does not establish that every remaining
maximum supplies a qualifying prime.
