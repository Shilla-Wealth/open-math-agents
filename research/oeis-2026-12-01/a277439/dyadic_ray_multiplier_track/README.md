# All multipliers on the dyadic extremal ray

2 December 2026. Started from remote a226a7a255394db243c126d0f9637f00be84f022.
The unrestricted A277439 theorem remains open. No new Lean certificate is
claimed. This note classifies an entire two-parity family of complete prime
coordinates, including exact cancellation classes, rather than assuming that
a prime-cofactor extremal witness survives composite multiplication.

## 1. Exact kernel on an odd dilated dyadic extremal ray

Use the checked global centered-kernel identity and its recurrence
`C(A,B)=1_{B=0}-sum C(A/k,(B±1)/k)`, where each of the two sums runs over
k>1 dividing both A and B±1. The reviewed support endpoint is h(A), with
C(A,±h(A))=lambda(A); for odd u, h(u)<= (u-1)/2, equality iff u is a
power of 3, including u=1. Also h(2^s u)=(2^s-1)u+h(u).
Reflection C(A,-B)=C(A,B) follows from the recurrence.

For s>=1, a=2^s, and every positive odd d define

    R_s(d) = (-1)^(s+j) if d=3^j, j>=0; 0 otherwise.

**Ray theorem.** C(a*d, ±(a-1)*d)=R_s(d).

Proof: by reflection consider B=(a-1)d. The gcds of ad and B±1 have
no odd prime factors since gcd(d,B±1)=1. Thus the only allowed quotients
are 2^i, 1<=i<=s. For i>=2 the exact support bound gives

    2^i h(ad/2^i) <= (a-2^(i-1))*d - 2^(i-1).

Subtracting from B-1 gives (2^(i-1)-1)d+2^(i-1)-1>0. Both signs in
this quotient therefore vanish. For quotient 2 the smaller offset is

    (B-1)/2=(a/2-1)d+(d-1)/2 >= h(ad/2).

The larger offset is outside support. The smaller is at the endpoint
exactly when d=3^j; otherwise it is outside support as well. The kernel
recurrence supplies a minus sign, so the surviving endpoint contributes
- lambda(2^(s-1)*3^j)=(-1)^(s+j). This includes d=1,s=1, where the
child kernel is C(1,0)=1. For every even d the same ray has C(ad,(a-1)d)=0:
B is nonzero even, every odd factor of ad divides d and hence neither
B±1, and the even factor cannot divide B±1. Both gcd sums are empty.

Consequently the **full** divisor sum on an odd u is

    H_s(u)=sum_{d|u} R_s(d)=(-1)^s * 1_{v_3(u) even}.

This is a complete all-multiplier classification of ray coefficients,
not a sign inference from the whole Laurent polynomial.

## 2. Exact formula for both parities and arbitrary multiplier

Let s>=1, a=2^s, L>1 an arbitrary positive integer, sigma,epsilon in
{-1,+1}, p prime, and put

    n=L*(a*p+sigma*(a-1))+epsilon,
    A=L*a, B=L*sigma*(a-1)+epsilon,
    L=2^t*u, u odd.

Define F_t=-C(A,B), viewing u,s,sigma,epsilon as fixed. Let h0=H_s(u),
r0=R_s(u), and J=1_{u=1,s=1,epsilon=-sigma}. The exact closed form is

    t=0, u>1: F_0=h0-r0;
    t=0, u=1: F_0=-J (auxiliary recursion boundary only);
    t odd:    F_t=r0*1_{epsilon=sigma}+J;
    t>=2 even: F_t=h0-r0*1_{epsilon=sigma}-J.

In particular this permits repeated odd primes, nonrough multipliers,
and any multiplicity of 2.

Proof: for every L the gcd of La and L*sigma*(a-1) is L, and the
opposite gcd of La and L*sigma*(a-1)+2epsilon is a power of 2, because
its odd primes would divide L and 2. For L>1 the root offset B is
nonzero. Its own-branch kernel sum is over d=L/k, d|L, d<L. By section
1 only odd d can contribute. For odd L this sum is H_s(u)-R_s(u)
and the opposite gcd is 1. For L=1 the offset is either ±a (outside
support), or ±(a-2); the latter has empty gcd sums, and is a central
source only at s=1. This gives the stated boundary.

For t>=1 the own sum is H_s(u), since every odd divisor of u is a
proper divisor of L. For t>=2 the opposite gcd is exactly 2, giving

    F_t=H_s(u)-F_(t-1).

At t=1 the opposite gcd is a power of 2, and the quotient 2 contributes
-F_0. For quotient 2^i with i>=2, the possible offset magnitude before
division is at least 2u(a-1)-2. On the other hand

    2^i h(2*a*u/2^i) <= (2a-2^(i-1))*u-2^(i-1).

Their difference is (2^(i-1)-2)u+2^(i-1)-2. It is positive for i>=3,
so these terms vanish. For i=2 it is zero. The quotient 4 always
divides both relevant arguments (u,a-1 odd), and it contributes only
when epsilon=-sigma and u=3^j, precisely at the endpoint, with sign
(-1)^(s-1+j)=-R_s(u). Thus

    F_1=H_s(u)-F_0-1_{epsilon=-sigma} R_s(u)
        =R_s(u)*1_{epsilon=sigma}+J.

Iterating the two-step recurrence gives the closed form. The exceptional
J is necessary at u=1,s=1; omitting that central boundary would give
the wrong values for L=2,4,8,... . No proper divisor or opposite branch
has been discarded.

## 3. Complete canonical valuations, including adjacent aliases

For L>1 we have 0<|B|<A. If

    p >= A+|B+1|,

then p>A (A is even, p odd), n<p^2, p does not divide n, and the only
eligible first-source alias is A: excluding smaller aliases is equivalent
to p>=A-B-1, and excluding larger aliases to p>=A+B+1. Therefore

    v_p(D(n-1)D(n+1))=F_t,   v_p(c(n))=-F_t.

Every nonzero F_t is an unconditional original-index exclusion within
these parameter guards, not merely a partial coefficient. Positive F_t
proves nonintegrality of c(n); negative F_t proves nonintegrality of S(n).

For the weaker bound p>A, the only possible additional aliases are A-1
and A+1 (the established three-band lemma in max_band_rigidity_track).
Their offsets have parity B+1, and both coefficients have sign (-1)^(B+1)
or are zero, by the checked odd-coefficient sign rule. Thus if L is odd
and F_t>0, or L is even and F_t<0, the additional aliases reinforce
the central obstruction. In the latter case v_p(c(n))>=-F_t>0.
No sign inference is made when the guards do not hold.

**Half-slope improvement.** For s=1 the exact complete valuation formula
holds for every p>A=2L, without any stronger isolation guard, for all
multipliers L>1 and both signs. Indeed |B|<=L+1. The A-1 alias has
offset p+B>=L>h(A-1), since h(A-1)<=L-1. The A+1 alias has offset
B-p of magnitude >=L, while h(A+1)<=L. Equality in the size bound
could occur only when p=A+1 and B=L+1. But then A+1=p is prime and
h(A+1)=1<L. Both adjacent aliases are absent in all cases.

## 4. Classification of the cancellations and consequences

For odd L, F_0 is (-1)^s if the number of powers of 3 properly dividing
L is odd, and zero otherwise. Equivalently, if L=3^e>1 then F_0 is
nonzero iff e is odd; if L has a prime factor other than 3, F_0 is
nonzero iff v_3(L) is even. In particular multiplying by 9 destroys the
primitive ray witness even with exact single-alias isolation, while
multiplying by 27 preserves it. This failure is within one alias and
cannot be repaired merely by imposing stronger band isolation.

For even L, the formula distinguishes t odd, t positive even, and the
exceptional all-dyadic s=1 boundary. For example, if L=4*u with odd
u>1 not a power of 3 and v_3(u) even, then F_2=(-1)^s for all signs.
For odd s and p>L*a, the adjacent odd aliases reinforce the positive
valuation of c(n), and the corresponding odd roots are excluded with
no prime-opposite-neighbor assumption.

Some audited H2 roots (all already within existing finite coverage):

| n | s | L | p | sigma | epsilon | F | mechanism |
|---:|---:|---:|---:|---:|---:|---:|---|
|568|1|9|31|+1|+1|0|pure 3-power cancellation|
|1574|1|15|53|-1|-1|0|mixed multiplier cancellation|
|17826|2|25|179|-1|+1|1|composite multiplier, prime opposite|
|20924|2|27|193|+1|-1|1|both neighbors composite|
|2661|1|20|67|-1|+1|-1|odd root, both neighbors composite|
|5849|1|30|97|+1|-1|0|even-multiplier cancellation|
|39761|3|18|277|-1|-1|-1|odd root, both neighbors composite|

For example 567=3^4*7, 569 prime; 1573=11^2*13 and 1575=3^2*5^2*7;
17825=5^2*23*31, 17827 prime. All the displayed roots were checked
with literal rational arithmetic, including nonunity in the zero-coordinate
cases. They are not original counterexamples. The proof gives a uniform
classification for all allowed multipliers, not just these examples.

## 5. Reproducibility and scope

Run python audit.py from this directory. Two independent kernel
implementations (gcd recursion and forward Laurent polynomial recurrence)
audit the ray identity at 400 signed inputs. The closed multiplier formula
is checked at 2,000 signed parameter combinations. Two further methods,
memoized integer prime-valuation recursion and literal rational products
using a different divisor enumeration, check 132 exact-isolation root
cases, 16 even-root reinforcement cases, 14 odd-root reinforcement cases,
and 64 half-slope weak-bound cases. Some parameter cases overlap; these
are check counts, not claims of distinct roots or a new consecutive scan.
The all-parameter proof above is the justification for the theorem.

No separate review agent or prepared Lean executable was available in
this session. Independent algorithmic cross-checks are not an independent
mathematical review or Lean verification. The existing nine checked
modules and their logs are untouched.

The unrestricted H2 gap remains: a given n need not have a dyadic
extremal-ray representation with a sufficiently large prime. Even when
such a representation exists, the exact multiplier formula may be zero.
A further proof must control a different coordinate for those cases,
or find a genuinely global noncancellation argument. In particular
neither a maximum-child witness nor a single-band nonzero primitive
coefficient survives arbitrary multiplication.
