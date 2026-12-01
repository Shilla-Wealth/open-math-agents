# Bounded proof attempt: H2 and two-coordinate sector separation

Date: 2026-12-01. The original conjecture remains unsolved. This note records a
structural proof attempt, exact failures, and the remaining gap. It does not
promote the finite H2 separation observation to a theorem. No frozen Lean file
or earlier checked output was changed.

## 1. What the H2 hypothesis actually adds

For each composite neighbor m=n-1 or n+1, H2 says every prime p dividing m
satisfies p²<n+1. It gives the following elementary restrictions.

- A composite upper neighbor cannot be a semiprime, including a prime square:
  if m=pq=n+1 and p≤q, then q²≥m=n+1, contrary to H2.
- A semiprime lower neighbor must be a prime square. If m=pq=n-1 with p≤q,
  then q²<pq+2 implies q(q-p)<2, hence p=q.
- The two proper-divisor sets have their actual principal-ideal structure.
  They cannot be replaced by arbitrary divisor-closed sets. Their indices
  have gcd 1 across the two sets when n is even; when n is odd their only
  possible common divisor index greater than 1 is 2.

The first two facts ensure additional multiplication relations among the
proper divisors of most H2 neighbors. They do not give a sign to the rational
values c(d), or to either of their two valuation coordinates.

## 2. The exact sector geometry in terms of the neighboring divisor sets

Use the independently checked positive recurrence O_p from the adjacent
README. Let D(n) be the multiset of pairs (m,d), where m is n-1 or n+1 and
1<d<m divides m. Let O(n) be the submultiset for which m/d is odd (and thus
at least 3). Define the nonnegative integers

\[
P(n)=\sum_{(m,d)\in O(n)}O_2(d),\qquad
Q(n)=\sum_{(m,d)\in O(n)}O_3(d).
\]

Writing e_p(d)=v_p(c(d)), the full denominator vector is

\[
S(n)=\left(\sum_{D(n)}e_2(d),\ \sum_{D(n)}e_3(d)\right).
\]

Its odd-coefficient part is particularly simple:

\[
U(n)=(-1)^{n+1}(P(n),-Q(n)),\qquad V(n)=S(n)-U(n).
\]

This follows by subtracting the zero-length source from O_p(n), including
the different odd/even source conventions at p=2 and p=3. For n even,
both neighbors are odd, so O(n)=D(n). For n odd, O(n) retains just those
divisors containing the full 2-part of their corresponding neighbor.

The determinant controlling collinearity is therefore exactly

\[
\Delta(n)=\det(U,V)=\det(U,S)
 =(-1)^{n+1}\big(P(n)S_3(n)+Q(n)S_2(n)\big).
\]

For every non-twin n>10, P(n)>0. The small exceptions were settled in the
adjacent README. Thus the two-coordinate equality S=(0,0) would require a
nonzero U to be cancelled by V.

### What a gcd argument would still have to prove

Put g=gcd(P,Q)>0. If Δ=0, elementary integer arithmetic gives

\[
S=r(P/g,-Q/g),\qquad r\in\mathbb Z.
\]

Consequently

\[
U=(-1)^{n+1}g(P/g,-Q/g),\qquad
V=\big(r-(-1)^{n+1}g\big)(P/g,-Q/g).
\]

The desired exclusion of exact cancellation is precisely r≠0. The stronger
candidate that U and V never point in opposite directions would require
(-1)^{n+1}r≥g whenever they are collinear. None of the divisor-closure or
H2 inequalities above presently supplies such a divisibility, congruence, or
sign condition on r. Reducing to this integer r does not prove it is nonzero.

Unconditional separation of the coordinate gcds is already false in H2.
For n=31, U=(3,-1) and V=(7,3), and both coordinate gcds equal 1. The
conditional statement at Δ=0 could still be true, but has not been derived.

## 3. Fixed determinant signs fail inside H2

These exact examples satisfy H2 and were recomputed by the independent
recursive functions in `verify_sector_examples.py`:

| n | Factorization of n-1 | Factorization of n+1 | U | V | Δ |
|---:|---|---|---|---|---:|
| 99 | 2 · 7² | 2² · 5² | (6,-2) | (-6,1) | -6 |
| 351 | 2 · 5² · 7 | 2⁵ · 11 | (14,-6) | (47,-4) | 226 |
| 374 | 373 (prime) | 3 · 5³ | (-13,5) | (6,-1) | -17 |
| 568 | 3⁴ · 7 | 569 (prime) | (-16,19) | (-7,16) | -123 |
| 3101 | 2² · 5² · 31 | 2 · 3 · 11 · 47 | (72,-41) | (1,-25) | -1759 |
| 9859 | 2 · 3 · 31 · 53 | 2² · 5 · 17 · 29 | (164,-77) | (-242,31) | -13550 |

The first two indices are in the same residue class modulo 6, so a sign
depending only on that residue also fails. Positive H2 determinants in the
other listed residue classes already occur at n=10,17,26,31. Thus each of
the residue classes 1,2,3,4,5 modulo 6 has both determinant signs in the
saved data. This observation is being used to reject those sign rules,
not to prove any rule for the sixth class.

The subsequent bounded falsification found the missing sixth-class failure:
n=59562 has lower neighbor 59561 prime and upper neighbor 59563=7·67·127,
with 127²<59563. Here U=(-194,129), V=(45,20), S=(-149,149), and
Δ=-9685. Independent trial-divisor recursion and literal Fraction arithmetic
both confirmed it. Together with the positive n=126 example, determinant
signs therefore vary in **all six residue classes modulo 6 even under H2**.
See `../independent-track/balanced_h2_falsification.md` and its saved checks.
No fixed-residue determinant-sign argument remains available.

The class n≡0 mod6 is more constrained: all direct proper-divisor indices
are odd and coprime to 3. A pointwise child inequality still fails: at d=83,
O=(5,3) and e=(2,-1), so O₂(d)e₃(d)+O₃(d)e₂(d)=1>0. The independently
checked examples d=131 and d=301 give the positive values 45 and 22 as well.
Nor does the individual 3-coordinate have a fixed negative sign in balanced
H2: n=10104 has S=(-92,24), with neighbors the prime 10103 and 5·43·47.

Even aggregation over a single smooth neighbor fails. For

\[
m=42545=5\cdot67\cdot127,
\]

every prime factor has square below m. The odd sector of its proper-divisor
product D(m) is (-161,114), its even sector is (72,46), and their determinant
is -15614. This is an example about one smooth neighbor, not a counterexample
to the H2-only two-neighbor candidate. At the adjacent index n=42546 the
other neighbor is 157·271 and H1 applies. It shows why proving an inequality
separately for each smooth neighbor is insufficient.

A bounded construction also tried inserting a negative-determinant child
into an H2-sized principal divisor ideal: for example 3101=7·443 was
multiplied by 67, giving n=207768 with neighbors 7·67·443 and the prime
207769. The added divisor terms changed the determinant to +238008.
The attempted local embedding therefore gives no invariant or descent;
the full principal-ideal closure has to be controlled, including its new
cross terms.

## 4. Dyadic elimination: a useful disjointness fact and its limitation

The independently derived elimination in
`../independent-track/dyadic_elimination.md` uses

\[
B_q f(n)=\sum_{\substack{\epsilon=\pm1\\q\mid n-\epsilon\\(n-\epsilon)/q\ge2}}
 f((n-\epsilon)/q),
\]

and

\[
A_q f(n)=\sum_{\substack{\epsilon=\pm1\\2q\mid n-3\epsilon\\(n-3\epsilon)/(2q)\ge2}}
 f((n-3\epsilon)/(2q)).
\]

Then B₂B_q=B_(2q)+A_q gives

\[
e_p=w_p-B_2w_p-\sum_{q\ge3\text{ odd}}B_qe_p
       +\sum_{q\ge2}A_qe_p.
\]

For odd n, the 2-source is 2-v₂(n²-1)<0 and the 3-source is
v₃(n)-v₃(n²-1). Also gcd(n²-1,n²-9)=8, so the odd parts of the
two families of root divisor indices are coprime.

A direct child d in both branches must satisfy

\[
(\text{odd}-\text{even})d\in\{\pm2,\pm4\},
\]

so it is 2 or 4. For every odd n≥13, child 2 occurs once in each branch;
child 4 occurs once in each precisely when n≡3 or5 modulo 8. Their
contributions cancel. The small n=11 case is the child-4 boundary exception.
This refinement was independently confirmed by the dyadic-elimination agent.
It leaves disjoint direct child index sets.

It does **not** leave disjoint prime-valuation supports. Already at the H2
input n=17 the positive A-product is c(2)c(5)=5/3, even though
3 does not divide n²-9=280. The denominator of c(5) reintroduces that prime.
Another explicit H2 instance is n=3609: B_361 contains child 10 and A_301
contains child 6, since 3610=361·10 and 3612=2·301·6. Their odd index parts
5 and 3 are coprime, but c(10)=20/3 and c(6)=6 both have nonzero 3-valuation.
Here 3608=2³·11·41 and 3610=2·5·19² satisfy H2.

More generally, the already saved exact unit relation

\[
c(13)c(16)c(24)c(25)=1
\]

uses indices whose odd parts are pairwise coprime (all pairwise full gcds
are at most 8). It is not a unit relation for the two particular branch
sets above, and does not refute the conjecture. It does refute a proposed
generic multiplicative-independence argument based only on this gcd bound.

## 5. Outcome and exact outstanding step

No proof or structural counterexample to the H2-only antiparallel-sector
candidate was obtained in this attempt. The focused 100M falsification run
is preserved separately, and was not extended here. Its lack of an H2
antiparallel row remains a finite observation.

The useful reductions are now explicit: the neighboring proper-divisor
sets determine the positive integers P,Q, collinearity reduces the full
two-coordinate question to an integer r, and dyadic elimination removes
the only shared direct children. A completed proof would still need a
constraint on r or on the cross-branch prime supports that survives all
descendant substitutions and uses both neighboring principal divisor sets.
The saved H2 sign counterexamples, smooth-single-neighbor example, and
support-leakage examples rule out several shorter substitutes for that step.
