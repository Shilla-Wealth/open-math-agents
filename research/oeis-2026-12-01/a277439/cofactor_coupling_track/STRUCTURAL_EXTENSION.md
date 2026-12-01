# Cofactor reduction without a fixed band cutoff

Date: 1 December 2026. **Partial structural result and exact failed lemmas;
the original conjecture remains open.**

This continues the independently reconstructed result in
`COFACTOR_INDEPENDENT_REVIEW.md`. Let

\[
e_p(t)=v_p(c(t)),\qquad
v_p(D(pt))=\tau(t)-1+e_p(t),
\]

where \(p\) is prime, \(t>1\), \(p\nmid t\), and every proper divisor
of \(t\) is below \(p\).

## 1. Composite cofactors automatically lie below the square threshold

If \(t\) is composite, write \(t=uv\) with \(2\le u\le v<t\).
Then both factors are proper divisors, so \(v<p\), giving

\[
t=uv\le v^2<p^2.
\]

Therefore the full prime-valuation alias identity for \(e_p(t)\) has only
its first prime-power source, without imposing any fixed ratio bound
\(t<Lp\). Its eligible coefficients form

\[
\frac{t}{p+1}<a<\frac{t}{p-1}.
\]

The interval has length

\[
\frac{2t}{p^2-1}\le2,
\]

and both endpoints are excluded. It contains at most two integers, which
must be consecutive. Also \(a\le p\), because
\(a(p-1)<t\le p^2-1=(p+1)(p-1)\). Thus the cofactor obstruction always
reduces to at most two adjacent coefficients:

\[
v_p(D(pt))=\tau(t)-1+
\sum_{a=\lfloor t/(p+1)\rfloor+1}^{\lfloor(t-1)/(p-1)\rfloor}
C(a,t-ap).
\]

This improves the structural description, but it does not bound the
negative size of those coefficients. The following exact examples show
why replacing the missing bound by a sign guess fails.

## 2. A prime-square cofactor can make the own-prime valuation negative

Take

\[
p=127,\quad q=107,\quad t=q^2=11449,\quad pt=1454023.
\]

Both primes are verified by trial division and \(q<p\), so all proper
divisors of \(t\) lie below \(p\). The alias interval consists only of
\(a=90\), with offset 19, and

\[
e_{127}(11449)=C(90,19)=-4.
\]

For an explicit finite coefficient calculation, the two branches in the
kernel recurrence are

\[
\begin{aligned}
C(90,19)={}&-[C(45,9)+C(30,6)+C(15,3)+C(10,2)+C(5,1)]\\
&-[C(45,10)+C(18,4)+C(9,2)]\\
={}&-[-1+2+0+0-1]-[1+2+1]=-4.
\end{aligned}
\]

Each displayed child is evaluated by the same terminating smaller-first-
argument recursion. Independent literal rational arithmetic gives the
same value. Consequently

\[
v_{127}(D(127\cdot107^2))=2-4=-2,
\qquad v_{107}(D(127\cdot107^2))=4.
\]

This refutes the proposed unrestricted nonnegative bound
\(e_p(t)\ge1-\tau(t)\) under the cofactor hypotheses, even with \(t\)
a prime square. The ten-band result retains its exact stated scope.

## 3. Squarefree three-prime neighbors also lose their largest prime

One might retain the stronger conjecture

> \(e_p(qr)\ge-2\) for distinct odd primes \(r<q<p\).

That would force the largest own-prime valuation of \(D(pqr)\) to be
positive. The conjecture is false at

\[
p=37,\quad q=29,\quad r=23,\quad qr=667=18p+1.
\]

The unique alias coefficient is

\[
e_{37}(667)=C(18,1)=-3.
\]

Indeed \(C(9,1)=-2\), because 9 has two nontrivial divisors and the
opposite offset branch is empty. The zero-offset branch at \((18,1)\)
has five divisors, and the other branch has only quotient two. Hence
\(C(18,1)=-5-C(9,1)=-3\).

This gives an actual original-target example:

\[
n=24678,\quad n-1=24677\ \text{prime},\quad
n+1=24679=23\cdot29\cdot37.
\]

It is in H2, because \(37^2=1369<24679\). Trial division certifies the
prime neighbor. The complete proper-divisor valuation table is

| \(d\) | \(e_{37}(d)\) | \(e_{29}(d)\) | \(e_{23}(d)\) |
|---:|---:|---:|---:|
| 23 | 0 | 0 | 1 |
| 29 | 0 | 1 | 0 |
| 37 | 1 | 0 | 0 |
| 667 | -3 | 1 | 1 |
| 851 | 1 | -2 | 2 |
| 1073 | 1 | 2 | -1 |
| **Sum** | **0** | **2** | **3** |

Thus \(v_{37}(D(24679))=0\), while the smaller primes have nonzero
valuations. In particular \(e_{29}(n)=-2\) and \(e_{23}(n)=-3\), so
the original conjecture is not refuted.

This is a sharper failure of the largest-own-prime rule than a mixed
prime-square neighbor: it already occurs for a squarefree three-prime
neighbor and a prime other neighbor. It does not show simultaneous
cancellation of all three own-prime coordinates.

The targeted test was capped at \(p\le200\) and stopped on its first
failure, at \(p=37\), after 156 prime triples. Nothing about the
unvisited triples is asserted. Run

```sh
python research/oeis-2026-12-01/a277439/cofactor_coupling_track/audit_squarefree_failure.py
```

The locating algorithm uses the alias formula. Separate scalar divisor
recursion and literal `Fraction` evaluation verify every table entry.
The exact fraction at the original root has a 333-bit numerator and
123-bit denominator; both integers are saved in
`squarefree_failure_independent_audit.json`.

## 4. Audit of simultaneous cancellation in the mixed family

The coordinating track supplied the two exceptional-family candidates
\((p,q)=(1613,127)\) and \((2657,163)\), each satisfying
\(q^2=10p-1\). The independent checker `audit_coupled_failures.py`
evaluates them from the literal rational recurrence and separately from
integer valuations, and compares own-prime coordinates with the alias
formula.

At the first,

\[
v_{1613}(D(1613\cdot127^2))=0,
\qquad v_{127}(D(1613\cdot127^2))=-1.
\]

At the second, put \(m=2657\cdot163^2=70593833\). Then

\[
v_{2657}(D(m))=v_{163}(D(m))=0,
\]

so both primes dividing the mixed three-factor neighbor disappear.
Nevertheless,

\[
v_2(D(m))=-3757,\qquad v_3(D(m))=-1707,
\]

which proves \(D(m)\ne1\). The literal fraction has a 2542-bit numerator
and an 8554-bit denominator, both saved in
`coupled_failures_independent_audit.json`. For this particular \(m\),
both \(m-2\) and \(m+2\) are composite:

\[
\begin{aligned}
m-2&=3^2\cdot7\cdot11\cdot23\cdot43\cdot103,\\
m+2&=5\cdot13^2\cdot19\cdot4397.
\end{aligned}
\]

Accordingly this is a failure of a one-neighbor coupled-own-prime rule,
not an isolated two-neighbor original-target example. Any statement
about the original root must also evaluate its other neighboring
divisor product. No further scan was made by this independent audit.

## 5. Scope

The automatic square threshold and two-alias reduction are all-parameter
written deductions. The examples rigorously reject three tempting
stronger lemmas. They do not establish noncancellation of the full prime
vector for arbitrary neighboring proper-divisor sets, and none of them
is a counterexample to A277439.
