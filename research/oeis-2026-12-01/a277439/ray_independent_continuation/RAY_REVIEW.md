# Independent review of the all-multiplier dyadic-ray theorem

2 December 2026. Reviewed source: `../dyadic_ray_multiplier_track/README.md`.
The new coordinating research pass independently reviewed the mathematical
argument. **The stated ray formula and its complete-valuation conclusions
are valid with their written hypotheses.** No new Lean compilation is
claimed. This review does not approve universal witness existence or the
unrestricted A277439 conjecture.

## 1. The dilated ray and the endpoint equality

Put a=2^s with s>=1. For odd d, the two gcds of ad and (a-1)d±1
have no odd prime factor: such a prime would divide d and ±1. Thus
only powers 2^i, 1<=i<=s, can occur in the kernel recurrence.

For i>=2, the established support bound gives

    2^i h(ad/2^i) <= (a-2^(i-1))*d-2^(i-1).

The difference between the smaller offset (a-1)d-1 and this bound is
`(2^(i-1)-1)d+2^(i-1)-1`, strictly positive. Both signs vanish.
For i=1, the smaller offset reaches support exactly when
`h(d)=(d-1)/2`, namely d=3^j, including d=1. The larger offset is
strictly outside support. The negative recurrence sign gives
`(-1)^(s+j)`. At s=1,d=1 the surviving child is C(1,0)=1, so the
boundary is included rather than excluded by an implicit positivity
assumption on the offset.

For even d, both gcds are one: their arguments are odd, and every odd
prime factor of ad divides d. The offset is nonzero, so the value is
zero. This justifies using only odd divisors in later sums.

Summing the ray over divisors of odd u leaves precisely the alternating
sum on 1,3,...,3^v3(u). Therefore

    H_s(u)=(-1)^s * 1_(v3(u) even).

No multiplicativity or whole-polynomial sign inference is used.

## 2. The exact multiplier recurrence, including the central exception

For L=2^t u, A=La and B=L sigma(a-1)+epsilon, the own gcd is L.
The opposite gcd has no odd prime factor. When L is odd it is one;
when t>=2 it is exactly two. This gives the claimed proper-divisor
sum for t=0 and `F_t=H_s(u)-F_(t-1)` for t>=2.

At t=1, quotient two gives -F_0. Quotients at least eight are killed
by the strict difference

    (2^(i-1)-2)u+2^(i-1)-2 > 0.

Quotient four is the equality case. It contributes only for
epsilon=-sigma and u=3^j, with endpoint value `-R_s(u)`. Quotient
four really divides both relevant arguments because u and a-1 are
odd. The proof accounts for this term; it cannot be merged into the
strictly excluded higher quotients.

The auxiliary L=1 case has offset ±a, or ±(a-2). The latter is a
central source exactly at a=2. Thus

    J=1_(u=1, s=1, epsilon=-sigma)

is necessary, and the displayed formulas for odd and positive even t
follow. Fixed direct kernel checks in `verify.py` exercise both signs
of this exception, t=1 and t=2, and its disappearance for s=2.

## 3. Complete valuations and strict-band endpoints

For L>1, `0<|B|<A`, A is even, and p>=A+|B+1| forces p>A because
p is prime. It follows that n<p² and p does not divide n. Smaller
first-source bands are excluded exactly by p>=A-B-1, and larger ones
by p>=A+B+1. Their conjunction is the written bound; equality is
allowed because the bands are strict. All higher prime-power sources
vanish. This proves the full coordinate, rather than just its central
summand.

Under p>A, the existing three-band lemma leaves only A-1,A,A+1.
The adjacent indices are odd and their offsets have parity B+1.
For odd L, B is even, so both adjacent coefficients are nonpositive;
they reinforce a negative central coefficient when F>0. For even L,
B is odd and they are nonnegative, reinforcing the case F<0. The
orientation of every inequality is correct.

## 4. The half-slope improvement

For s=1, A=2L and |B|<=L+1. The A-1 offset has magnitude at least L,
strictly above h(A-1)<=L-1. The A+1 offset has magnitude at least L,
while h(A+1)<=L. Equality can arise only at p=A+1 and B=L+1. In that
case A+1 is the prime p, so its actual support endpoint is one, strictly
below L because L>1. Thus both adjacent **coefficients vanish**, and
the exact formula holds under p>2L.

There is one wording distinction in the reviewed note: “both adjacent
aliases are absent” should be read as zero coefficient contributions,
not as ineligibility of their strict-band indices. At L=2,p=5,
sigma=epsilon=1, the root is n=23. The complete first-source interval
contains both a=4 and a=5, with coefficients C(4,3)=1 and C(5,-2)=0.
This does not change the theorem or its proof.

## 5. Exact cancellation classification and limits

For odd L>1, the nonzero half-slope denominator coordinate is always
-1. It vanishes precisely when L is a positive even power of three,
or L has another prime factor and v3(L) is odd. Both categories force
3|L and L>3. This exact zero classification supports the companion
theorem in the adjacent `README.md`.

The independently evaluated fixed boundary cases, six literal root
products, and one large short certificate in this directory supplement
the written review. They do not replace the all-parameter proof and
do not extend an original-conjecture interval. The original note's
400 coefficient / 2000 multiplier / 226 root audit counts remain its
own recorded counts; this review does not relabel them as a new run.
