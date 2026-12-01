# Final independent review of the coupling attempt and large exception

Date: 1 December 2026. **Both reviewed mathematical arguments are valid
within their stated scope. A277439 remains unsolved.**

Reviewed material:

- `COUPLING_ATTEMPT.md` and `exceptional_coupling_probe_results.json`;
- [`EXCEPTIONAL_SQUARE_FAMILY.md`](../binary_carry_track/EXCEPTIONAL_SQUARE_FAMILY.md),
  its certificate source, and its saved JSON;
- the independently checked near-square and offset-one classifications
  in this directory.

No parameter bound was extended in this audit. The new executable audit
checks only the supplied large input at exponent 43.

## 1. Review of the mixed cofactor coupling attempt

For odd primes \(q<p\) with \(q^2=10p-1\), the four proper divisors
of \(pq^2\) have \(p\)-valuations \(0,1,-2,1\), in the order
\(q,p,q^2,pq\). The cofactor theorem and the offset-one classification
justify this for all admissible parameters. In particular the first
own-prime coordinate is identically zero in the specified family.

The second-coordinate identity is also correct:

\[
v_q(D(pq^2))=3+J(q+1)+e_q(pq).
\]

The vanishing \(e_q(p)=0\) can be seen directly from the near-square
support proof. The integer \(p=(q^2+1)/10\) is the proper child with
quotient ten of \(q^2+1\). At offset one, the only possible contributing
quotient is two, so this quotient-ten child has no nonzero alias.

The exact counterexamples at \((p,q)=(1613,127)\) and \((2657,163)\)
are supported by the literal rational audits already saved in
`coupled_failures_independent_audit.json`. In the second case the two
own coordinates are zero while the 2- and 3-coordinates are -3757 and
-1707. These facts refute the proposed one-neighbor coupling lemma,
and the note correctly declines to infer anything about the uncomputed
other neighbor of an arbitrary original root.

The 163 saved records were reconciled with the six-row table: index
identities, reported sums of nonzero alias terms, sums across the four
proper divisors, and every displayed factor of \(pq^2+2\) agree. Each
factor is strictly between one and the factored number and divides it
exactly. The identity

\[
pq^2-2=(2p-1)(5p+2)
\]

is exact and always exhibits a composite opposite lower neighbor.
This reconciliation is not an additional independent rational audit of
all 163 records. The separate literal audits retain their stated
two-critical-example scope.

No general conclusion about prime opposite neighbors follows from the
six saved zeros. In particular, the absence of a prime opposite neighbor
in that finite list is not a new theorem.

## 2. Exact primality and H2 classification for the supplied large input

The independently recomputed constants are

\[
p=26388279066623=3\cdot2^{43}-1,
\qquad
n=p^2+1=696341272097973628072624130.
\]

The new checker certifies \(p\) by exhaustive trial division using
the \(6k\pm1\) candidates after excluding factors two and three.
It independently certifies every factor of

\[
n+1=3^5\cdot491\cdot883\cdot470689\cdot3691403\cdot3804067
\]

and multiplies them back to the exact upper neighbor. The lower neighbor
is \(p^2\). Both are composite, and each neighboring prime has square
strictly below \(n+1\). Thus H2 is established from complete factorizations,
not from a probable-prime test or a partial list of small factors.

The near-square theorem already audited in this directory applies to
this prime \(p\), and gives

\[
S_p(n)=1+(-1)^{43}=0.
\]

Consequently this is a valid counterexample to the proposed
automatic-large-prime shortcut for exceptional primes beyond five.
It is not a counterexample to A277439.

## 3. Independent audit of the complementary prime certificate

Set

\[
\ell=17197934878705583,
\qquad
u=101\cdot181\cdot369143,
\qquad A=6u=40489819098.
\]

The checker verifies \(n=A\ell-4\) exactly and certifies the three
distinct prime factors of \(u\) by trial division.

### Primality of the valuation witness

The complete factorization

\[
\ell-1=2\cdot229\cdot37550076154379
\]

is independently multiplied and its prime factors are independently
trial-certified. Recomputed modular powers for base five give

\[
5^{\ell-1}\equiv1\pmod\ell,
\]

and, for each prime \(q\mid\ell-1\),

\[
\gcd(5^{(\ell-1)/q}-1,\ell)=1.
\]

These are sufficient for primality without assuming \(\ell\) prime
in the modular calculations. For any prime divisor \(v\) of \(\ell\),
the order of five modulo \(v\) divides \(\ell-1\). The gcd conditions
force it to contain every prime-power factor of \(\ell-1\), so its
order is \(\ell-1\). Thus \(\ell-1\mid v-1\), forcing \(v\ge\ell\)
and proving \(v=\ell\). This proves the claimed primality certificate.

### Exact isolation and coefficient evaluation

The exact integer checks give

\[
0<n<\ell^2,
\qquad
\left\lfloor\frac n{\ell+1}\right\rfloor+1
=\left\lfloor\frac{n-1}{\ell-1}\right\rfloor=A.
\]

Thus only the first prime-power source occurs, and only its coefficient
at \((A,-4)\) occurs. No boundary coefficient or overlapping band has
been omitted. This yields

\[
v_\ell(c(n))=C(A,-4).
\]

Since \(\gcd(A,5)=1\) and \(\gcd(A,3)=3\), the recurrence has exactly
one contributing quotient:

\[
C(A,-4)=-C(A/3,-1)=-C(2u,-1).
\]

The independent coefficient calculation does not call the originating
recursive kernel evaluator. It constructs the eight divisors of the
squarefree odd integer \(u\), then the sixteen divisors of \(2u\).
The offset-one recurrence gives

\[
C(u,-1)=-7,
\qquad C(2u,-1)=-15-(-7)=-8,
\]

and therefore

\[
\boxed{v_\ell(c(n))=8.}
\]

The integer \(n=A\ell-4\) is not divisible by \(\ell>4\), so
\(v_\ell(n)=0\). The exact nonzero coordinate proves \(c(n)\ne n\).
No literal expansion of the enormous rational number is needed for
this rigorously certified valuation.

## 4. Reproduction and limits

Run the independently written, fixed-input audit:

```sh
python research/oeis-2026-12-01/a277439/cofactor_coupling_track/audit_large_exception.py
```

Its source imports neither the original certificate nor its kernel
evaluator. The complete independent output is
`large_exception_independent_audit.json`. All checks passed.

The conclusion is an exact independently verified exclusion of one
specific H2 root and a decisive failure of the automatic-H1 shortcut.
It is not a new interval verification, an all-parameter complementary
prime theorem, a new Lean certificate, or a complete proof of A277439.
