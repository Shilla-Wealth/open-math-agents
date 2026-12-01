# An obstruction from the largest actual denominator child

1 December 2026. **A277439 remains unsolved.** This note gives a new
conditional obstruction for an actual neighboring-divisor support, an
automatic composite-maximum case, and four infinite prime-parameter
families. It does not give a descent for every composite maximum.

Write S(n)=D(n-1)D(n+1), and for even n>2 let A_n be its nonempty
set of odd proper-divisor children. The two branches are disjoint.

## 1. The actual support forbids a prime coefficient forced by equality

**Theorem.** Let n>2 be even, and let M=max A_n. Suppose an odd prime
ell satisfies

    M=2ell-1 or M=2ell+1.

Let m be the root neighbor containing M, and put q=m/M. If

    q+2<ell,                                                     (1)

then

\[
v_\ell(S(n))=-1,\qquad
v_\ell(n)=0,\qquad
v_\ell(c(n))=1.
\tag{2}
\]

In particular S(n) is nonintegral and c(n)!=n.

### Proof

Every selected index is odd and at most M<3ell. The already reviewed
upper-band identity, obtained directly from the canonical recurrence,
is

\[
v_\ell(c(d))={\bf1}_{d=\ell}
             -{\bf1}_{d=2\ell-1}
             -{\bf1}_{d=2\ell+1}
\quad(d\text{ odd},\ d<3\ell).
\tag{3}
\]

Thus a unit product on A_n would require its binary coefficients to
satisfy

    a_ell=a_(2ell-1)+a_(2ell+1).                                 (4)

Since M occurs, the right side is at least one. The actual neighboring
divisibility structure contradicts that forced prime coefficient.

Indeed m=qM is odd and q>=3. Its other root neighbor is m+2 or m-2.
Modulo ell, these three possible integers have residues of the form
plus or minus q, q+2, or q-2. They are nonzero: q>=3 and (1) bound
their absolute values between one and ell-1. Thus ell divides neither
root neighbor, so ell is absent from A_n. The same argument with
q+1 and q-1 shows ell does not divide n.

Exactly one companion index occurs. If M=2ell-1, the other companion
2ell+1 is larger than the maximum and is absent. If M=2ell+1, put
r=2ell-1=M-2. Modulo r, the branch m=qM has remainder 2q, and its
possible opposite neighbors have remainders 2q+2 and 2q-2. All three
are strictly positive and smaller than r, since

    0<2q-2<=2q+2<2ell-2<r.

Therefore r divides neither root neighbor and is also absent. Summing
(3) over the complete actual support proves v_ell(S(n))=-1. The
canonical quotient then gives the remaining assertion in (2).

This uses the actual pair of neighboring integers, not merely an
arbitrary divisor-closed subset: it excludes the prime ell by the two
specific residues m and m+/-2.

## 2. Composite maxima make the cofactor condition automatic

**Corollary.** If the largest actual child M is composite and
M=2ell-1 or 2ell+1 for a prime ell>=7, then (2) holds.

Because M is the largest proper divisor of its root branch m, its
cofactor q=m/M is the least prime divisor of m. Every prime factor of
M also divides m, so

    q<=least_prime_factor(M)<=sqrt(M).

For ell>=7 and M<=2ell+1 one has

    M < (ell-2)^2.

Consequently q<ell-2, which is exactly (1). This supplies an actual
composite-maximum obstruction without a hypothesis that the other
neighbor is prime and without a fixed low-prime sign rule.

The bound ell>=7 cannot simply be lowered to five. At the genuine H2
root n=26, M=9=2*5-1 is composite and q=3, so q+2=ell. The other
neighbor is 25 and supplies the missing prime coefficient at five:
v_5(S(26))=0. The complete value is S(26)=27/32!=1, so this is a
failure of the proposed smaller bound, not an original counterexample.

## 3. A general external-prime criterion at the root square threshold

The maximum need not be 2ell+/-1 if a stronger size condition is
available. The following extension retains the exact full support.

**Theorem.** Let n>2 be even, A_n nonempty, and M=max A_n. If an odd
prime ell satisfies

\[
\ell\mid M-1\ \text{or}\ \ell\mid M+1,
\qquad \ell^2\ge n+1,
\tag{6}
\]

then v_ell(S(n))<0, ell does not divide n, and v_ell(c(n))>0.
Consequently c(n)!=n. No primality or compositeness hypothesis on M
is needed.

The size threshold in (6) is imposed at the original root, rather than
merely at M. It is not asserted that every H2 maximum has such a prime.

### A residue-and-cofactor support lemma

Let 0<R<=ell^2-1, with R congruent to either r or -r modulo ell, where
1<=r<ell. If d is a proper divisor of R with cofactor k=R/d>r, then
no multiple of ell occurs in the canonical dependency closure of d.
In particular e_ell(d)=0.

To prove this, compose a hypothetical path to an ell-divisible index t
as

    d=Qt+B,    Q>=1,    |B|<=Q-1.

This includes the zero-length path Q=1,B=0. Since t>=ell,

    R=kd>=kQ(ell-1)+k.

The size bound forces kQ<=ell, and therefore

    |kB|<=ell-k<ell-r.

But kB is congruent to the selected sign of r modulo ell. The wrapped
representative has absolute value ell-r, which is too large; the only
possible representative is the selected sign of r itself. That would
give kB=+/-r, impossible for k>r. Thus the entire ell-source support
is absent. This generalizes the r=1 source-closure theorem in
../primitive_divisor_track/README.md.

At the boundary k=r, if the divisor satisfies 1<d<R and is odd,
then d is congruent to the same sign of one modulo ell. Its selected
neighbor is an even positive multiple of the odd prime ell, hence a
composite multiple with quotient at least two. The known large-prime
theorem applies because ell^2>=d+1, and gives e_ell(d)<0. The case
r=1 cannot occur at a proper-divisor boundary k=r.

### Proof for the actual root, with at most two contributing children

Let m=qM be the root branch containing M, and let R be the other
neighbor. Maximality makes q the least prime divisor of m; in particular
q>=3. Choose s in {-1,1} so M is congruent to s modulo ell, and write
R=m+2epsilon with epsilon in {-1,1}.

Because M is odd and greater than one, its congruence implies
M>=2ell-1. Thus

    ell^2>=m=qM>=3(2ell-1),

which forces ell>=7. If q>=ell-2, then

    m>=(ell-2)(2ell-1)>ell^2,

a contradiction. Hence q+2<ell. The residues sq, sq+2epsilon and
sq+/-1 show that ell divides neither root neighbor nor n. Therefore
the possible equality n+1=ell^2 is impossible: in fact both root
neighbors are at most ell^2-1.

In the m branch every proper-divisor cofactor is at least q. The
residue-and-cofactor lemma kills all children with cofactor greater
than q. Its single cofactor-q child is M, and the large-prime theorem
gives e_ell(M)<0.

In the other branch every proper-divisor cofactor k is at least q+2.
Indeed k<=q-2 would imply

    R/k >= (qM-2)/(q-2) > M,

contradicting global maximality. Also k=q is impossible, since q
would then divide both odd root neighbors and hence their difference
two. All cofactors are odd, so k>=q+2 follows.

The residue of R has absolute representative q-2 if epsilon=-s,
and q+2 if epsilon=s. In the first case every child is killed by the
support lemma. In the second case the only possible survivor has
cofactor q+2. If present, that child is again odd, congruent to s
modulo ell, and has strictly negative ell-coordinate. This proves the
exact formula

\[
v_\ell(S(n))=e_\ell(M)
 +{\bf1}_{\epsilon=s,\ q+2\mid R}
       e_\ell\!\left(\frac{R}{q+2}\right).
\tag{7}
\]

The second term is defined as absent when its indicator is zero. Its
quotient, when present, exceeds one and is a proper divisor. Every
term present in (7) is strictly negative. This completes the proof.

### Two specified checks and a genuine H2 limitation

At the previously saved H2 example n=18230, the branch
18231=3*59*103 has global maximum M=6077=6*1013-1. The other
neighbor 18229 is prime. The criterion with ell=1013 leaves exactly
one contributing child, with coordinate -2. This explains a coordinate
already present in that example's complete rational audit; it is not
a newly discovered original counterexample or a new verification range.

The two-child mechanism occurs at n=934, ell=31. Here

    m=933=3*311,   M=311=10*31+1,
    R=935=5*187,   R/(q+2)=187=6*31+1.

The threshold is 31^2=961>935. Both surviving coordinates equal -2,
so v_31(S(934))=-4. This is a fixed mechanism check in H1, not a
new H2 example.

The criterion does not cover every H2 maximum. Take the single
prescribed example

    n=311468,
    n-1=13^2*19*97,
    n+1=3*47^3,
    M=47^3=103823.

Both root neighbors are composite, and each of their prime factors
has square less than n+1. The upper branch has least prime three and
largest proper divisor M. The lower branch's largest proper divisor
is (n-1)/13=23959<M, so M is the global maximum. But

    M-1=2*23*37*61,
    M+1=2^4*3^2*7*103.

The largest available prime is 103, whose square 10609 is smaller
than n+1=311469. Thus no prime at either M-neighbor satisfies (6).
Only these factorizations, primalities and size bounds are checked;
no c-value or full denominator product at 311468 is evaluated or
claimed. This explicit H2 case outside the criterion prevents an unwarranted
availability assumption.

## 4. Four families with cofactor three

**Corollary.** For every prime ell>=7 and each
delta in {-4,-2,2,4},

\[
n=6\ell+\delta
\quad\Longrightarrow\quad
v_\ell(S(n))=-1,\quad v_\ell(c(n))=1,\quad c(n)\ne n.
\tag{8}
\]

For delta=-4,-2, the selected branch is
m=6ell-3=3(2ell-1), with largest proper divisor M=2ell-1. For
delta=2,4, it is m=6ell+3=3(2ell+1), with largest proper divisor
M=2ell+1. In either case q=3.

The opposite neighbor is odd and not divisible by three. If composite,
its least prime factor is at least five, so its largest proper divisor
is at most (3M+2)/5<M. If it is prime, it contributes no child. Thus
M is the maximum of the entire actual support, regardless of which
branch is larger. Finally 3+2<ell, and section 1 applies.

No assertion that M is composite is needed for these four families.
They include H1 and H2 inputs. The first prime ell=7 already satisfies
all four conclusions. At ell=5 the endpoint roots 26 and 34 have
zero five-coordinate, so that prime is not part of the uniform claim.

## 5. Relationship to the other routes and remaining limitation

Equation (4) is a particularly sparse prime-coordinate consequence of
the integer relation parametrization in README.md, written in the
original prime basis. The new input is that the cofactor q and the
distance two between the root neighbors prevent its required prime
coefficient from occurring. Thus this result retains both the full
actual support and its binary coefficients.

The upper-band formula is already established in
../integrality_track/README.md and is compatible with the checked
general valuation/kernel identities. No new isolation assumption or
finite kernel pattern is used here.

The branch m=6ell-3 also appears in
../six_step_track/README.md, where its coordinate supplies a triangular
generator of the correction subgroup. The present corollary adds the
opposite-neighbor argument, evaluates the full original S(n), covers
the plus branch, and proves the general composite-maximum criterion.
It does not replace that group's proof or relabel its branch calculation
as new.

The source-closure theorem in ../primitive_divisor_track/README.md
isolates all proper divisors of a selected M under its square threshold.
Section 3 generalizes its residue-one argument and uses the threshold
at the full original root to control both branches. Section 1 instead
uses the tighter M=2ell+/-1 band and the explicit cofactor bound.

Most composite maxima need not have (M-1)/2 or (M+1)/2 prime, and the
root square-threshold witness of section 3 also need not exist. Neither
criterion nor the explicit integer basis proves a descent for those
remaining maxima. All unrelated positive and binary relation questions
remain open, and this note does not settle the canonical theorem.

## 6. Exact targeted audit

`audit_actual_support.py` computes the canonical recurrence with literal
Fractions and exhaustive trial divisors. Its declared cases are exactly
the twelve roots supplied by ell=7,11,13 and the four offsets in (8),
the composite-maximum example n=126,ell=13,q=5, and the two failed
endpoint extensions n=26,34 at ell=5. The q=5 example is a previously
known prime-cube-neighbor exclusion; it audits the broader cofactor
hypothesis and is not claimed as a newly excluded individual input.

For every positive case it verifies the complete child set, its maximum,
both root factorizations relevant to the hypothesis, absence of the
other companion, and the complete exact rational S(n) and c(n). It
checks the displayed valuations and the failed endpoint coordinates.
It performs no prefix or parameter scan. Output is
`actual_support_audit.json`.

```sh
python research/oeis-2026-12-01/a277439/integer_relation_track/audit_actual_support.py
```

These are written all-parameter proofs with exact bounded audits, not a
new Lean module or a complete proof of A277439.

The separate `audit_root_square_criterion.py` checks only the two
specified general-criterion examples 18230 and 934, including the
absence of ell-sources in every noncontributing child's full canonical
closure and the complete literal rational products. It separately
checks the prescribed factorization-only limitation at 311468. Its
output is `root_square_criterion_audit.json`.

```sh
python research/oeis-2026-12-01/a277439/integer_relation_track/audit_root_square_criterion.py
```

A separate mathematical review accepted the narrow and general criteria,
the two-child formula, the strict d>1 boundary condition, and the four
families. Its independent literal rational implementation checks the
specified one- and two-survivor mechanisms and independently verifies the
factorization-only H2 limitation. The review and reproduction files are
`../primitive_divisor_track/MAXIMUM_COMPANION_REVIEW.md`,
`review_maximum_companion.py`, `review_square_maximum.py`, and their
corresponding JSON outputs in that same directory.
