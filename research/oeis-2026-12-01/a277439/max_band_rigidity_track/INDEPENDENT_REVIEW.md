# Independent review of the endpoint and prime-companion families

Date: 1 December 2026. **The positive family deductions below are valid
with their stated hypotheses. They do not settle A277439.** No maximal
selected-index hypothesis is needed. The independent audit also records
two precise failures of overbroad variants.

The broad endpoint result in section 1 is the cleaner general theorem.
The prime-companion identity in sections 2-4 gives separate exact
valuation formulas and sign refinements. These are reviewed written
deductions using the existing global kernel formula and reviewed kernel
facts, not new Lean theorems.

## 1. A broad endpoint family with aligned neighboring coefficients

Write

    A=2^s*u,    u odd,    s positive and even,
    H=h(A),    lambda(A)=(-1)^Omega(A).

Thus **s is one of 2,4,6,...**; mere divisibility of A by 4 is not the
same condition. Let p be any prime with p>A.

**Reviewed theorem.** For B=H or -H,

    lambda(A) * v_p(c(Ap+B)) >= 1,
    p does not divide Ap+B.

If u>1, the same conclusions hold for B=H-2 and B=-(H-2).
Consequently all these indices satisfy c(n)!=n. When lambda(A)=-1,
the corresponding c(n) is nonintegral. When lambda(A)=+1, the positive
external valuation still excludes equality to n; it is not being
presented as a negative-valuation certificate.

### Proof of the alias restriction

For any integer B with 0<|B|<A and p>A, put n=Ap+B. Then

    p^2-n=p(p-A)-B >= p-B > 0,

so only the first prime-power source occurs in the global formula.
The strict bands k(p-1)<n<k(p+1) permit only k=A-1,A,A+1. For example,

    (A-2)(p+1)<Ap-A<n,
    (A+2)(p-1)>=Ap+A>n.

The A-band is present because |B|<A. Any omitted adjacent band can be
assigned coefficient zero, giving

    v_p(c(n)) = C(A-1,B+p) + C(A,B) + C(A+1,B-p).

### Proof of sign alignment

Let r=Omega(u). The descending-prime-prefix formula for h(u) has r odd
summands; for u=1 it is the empty sum. Hence h(u)=r modulo 2. The
reviewed dyadic endpoint formula gives

    H=(2^s-1)u+h(u) = r+1 modulo 2.

Since s is even,

    (-1)^(H+1)=(-1)^r=lambda(A).

The neighboring first arguments A-1 and A+1 are odd. For an odd first
argument, the reviewed kernel sign theorem gives

    (-1)^t*C(k,t) >= 0.

Their offsets B+p and B-p have parity B-1. Each of the four allowed B
has the same parity as H. Therefore both adjacent coefficients, when
nonzero, have the same sign lambda(A) as the desired central coefficient.

At B=+/-H the reviewed endpoint theorem gives C(A,B)=lambda(A). If u>1,
the reviewed protected second-offset theorem gives

    lambda(A)*C(A,+/-(H-2)) >= 1.

This theorem's largest-prime-factor-greater-than-two hypothesis is exactly
met by u>1. There is no zero-offset edge case: s>=2 and u>=3 imply
H=(2^s-1)u+h(u)>=10. Also H<=A-1. Thus all selected offsets are nonzero
and below A in absolute value. Summing the aligned terms proves the
inequality; 0<|B|<A<p proves p does not divide n.

### Checked examples and a necessary scope distinction

The independent canonical scalar recurrence gives:

| A | p | B | n | lambda(A) | v_p(c(n)) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 5 | -3 | 17 | +1 | 1 |
| 16 | 17 | -15 | 257 | +1 | 2 |
| 28 | 29 | -22 | 790 | -1 | -2 |
| 28 | 29 | -20 | 792 | -1 | -1 |
| 144 | 149 | -139 | 21317 | +1 | 2 |
| 144 | 149 | -137 | 21319 | +1 | 3 |

These examples include nonzero neighboring aliases, both orientations,
protected second offsets, and a composite odd part u=9. Thus the theorem
is a sign argument, not an assertion that the central alias is always
the only nonzero term.

The evenness of s cannot be dropped from the stated oriented inequality.
At A=224=2^5*7, H=218, p=227, n=51066,

    C(224,218)=1,
    C(225,-9)=-3,
    v_227(c(51066))=-2,
    lambda(224)=1.

This refutes the same oriented bound without the even-s hypothesis. It
does not by itself refute a weaker bare-nonvanishing conjecture for all
endpoints with odd s.

## 2. Exact prime-companion coefficient identity

Let s>=1, q be an odd prime, a=2^s, b odd with |b|<a, and
epsilon in {-1,1}. Set

    A=qa,    B=qb+epsilon,    n=Ap+B=q(ap+b)+epsilon.

The more general a=2^s*q^t, t>=0, is also valid if gcd(a,b)=1.

First, A and B are even and

    0<|B| <= q(a-1)+1 = A-q+1 <= A-2.

Nonzeroness follows because qb+epsilon cannot be zero for odd prime q.
The centered-kernel recurrence has source term zero at B, and

    gcd(A,B-epsilon)=gcd(qa,qb)=q,
    gcd(A,B+epsilon)=gcd(qa,qb+2epsilon)=1.

The second equality uses the fact that every prime factor of A is 2 or
q; qb+2epsilon is odd and is not divisible by q. The only nontrivial
divisor in the first gcd branch is q. Therefore

    C(qa,qb+epsilon) = -C(a,b).

This identity is exact independently of the prime p or any maximality
condition. If a has other odd prime factors, the displayed second gcd
need not equal one, so that broader extension has not been adopted.

## 3. Exact first-band isolation, including its boundaries

Assume p is prime and

    p >= A+|B+1| = qa+|qb+epsilon+1|.

Since B is even, |B+1|>=1, hence p>A. Section 1's elementary estimate
gives n<p^2. To exclude every coefficient below A, it is enough that

    n >= (A-1)(p+1),

which is equivalent to p>=A-B-1. To exclude every coefficient above A,
it is enough that

    n <= (A+1)(p-1),

equivalent to p>=A+B+1. These combine to the stated bound. Equality is
permitted because the alias bands are strict: an adjacent boundary point
does not contribute. The A-band remains present because |B|<A.

Consequently

    v_p(c(n)) = C(A,B) = -C(a,b),
    p does not divide n.

The independent audit includes exact equality at both neighboring band
boundaries. There is no missing strictness or p^2 endpoint exception.

### Dyadic corollaries

For a=2^s, the two stated corollaries are correct:

- b=+/-1 gives v_p(c(n))=ceil(s/2).
- b=+/-(a-1) gives v_p(c(n))=(-1)^(s+1).

For completeness, write K_s=C(2^s,1), with K_0=0. The kernel recurrence
gives K_s=-s-K_(s-1), since C(d,0)=1 for every d>=1. Hence
K_s=-ceil(s/2). Symmetry handles b=-1. The endpoint coefficient is
C(2^s,+/-(2^s-1))=(-1)^s by the reviewed endpoint theorem.

Both corollaries have nonzero valuations. The b=+/-1 valuation is
positive and excludes equality. The endpoint valuation is negative
when s is even and positive when s is odd.

In the extension a=2^s*q^t, the identity remains valid, but nonvanishing
must be established separately. The dyadic endpoint formula must not be
carried over unchanged. At a=6,q=3,b=5,epsilon=1,p=37, all the strict
isolation hypotheses hold, yet C(6,5)=0 and v_37(c(682))=0.

## 4. Two valid weaker refinements, and an invalid one

Keep the coefficient-identity hypotheses of section 2, and assume only
p>A. The same three-alias restriction applies. Since B is even, the
two adjacent odd-index kernel coefficients have odd offsets and are
nonpositive. Therefore

    v_p(c(n)) <= -C(a,b).

In particular, **C(a,b)>0** implies a strictly negative p-valuation,
without the stronger isolation bound. This is a valid sign-only family.
Its conclusion is an inequality, not generally an exact value: at
a=32,q=7,b=27,epsilon=1,p=227, the central value is -1 and the actual
valuation at n=51038 is -2.

For an exact value, a weaker sufficient support condition is

    p>A,    p >= A/2 + max(-B,B+1).

Indeed, the reviewed support bound for odd k is h(k)<=(k-1)/2. The two
extra inequalities give

    B+p >= A/2 > h(A-1),
    p-B >= A/2+1 > h(A+1).

Both adjacent coefficients therefore vanish, even if their strict bands
are eligible. This recovers the exact value -C(a,b). The condition is
sufficient; it is not asserted necessary, and p>A remains a separate
hypothesis.

It is false that p>A and C(a,b)!=0 alone guarantee noncancellation.
The independently checked counterexample is

    a=32, q=7, b=25, epsilon=-1, p=227,
    A=224, B=174, n=51022.

Here

    C(32,25)=-1,
    C(224,174)=1,
    C(225,-53)=-1,
    v_227(c(51022))=0.

The extra support bound would require p>=287 and the strict isolation
bound p>=399; neither holds. This is a counterexample to the overweak
coordinate statement, not to A277439. No claim is made that additional
maximality hypotheses could not exclude this particular cancellation.

## 5. Independent exact audit and dependencies

Run:

```sh
python research/oeis-2026-12-01/a277439/max_band_rigidity_track/independent_scalar_audit.py
```

The standard-library checker exited 0. It verifies 15 predeclared
prime-companion cases and seven endpoint cases, chosen for boundary
equalities, sign refinements, the q-power extension, protected offsets,
and the two failed overbroad claims. Its canonical side uses forward
integer scalar propagation from the original recurrence. Its coefficient
side constructs whole Laurent kernel polynomials. It imports no family
author's checker or gcd-kernel implementation. Results are in
`independent_scalar_audit.json` and `independent_scalar_run.log`.

The general proofs above use the exact global kernel formula, the
odd-index sign theorem, and the support/endpoint/protected-offset facts
recorded in `../KernelParity.lean`, `../GlobalValuation.lean`, and
`../kernel_polynomial_track/coefficient_bridge.md`. The latter written
coefficient results have their separate prior review. These finite
audits support the new deductions; they do not replace the all-parameter
arguments, constitute a new Lean formalization, or extend a consecutive
original-conjecture verification range.
