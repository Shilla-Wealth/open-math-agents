# Independent audit of the odd-prime basis residual

1 December 2026. **The two fixed H2 residual values are accepted.** They
refute a fixed-sign shortcut for this particular canonical homomorphism;
they do not refute A277439 or the full prime-basis representation.

## 1. Definition and well-definedness

For every odd prime p, the canonical rational c(p) has p-valuation one
and no prime support above p. Every denominator child is smaller than p,
and induction on the original recurrence bounds its source primes by its
own index. Thus the rational numbers

    2, c(3), c(5), c(7), c(11), ...

form a multiplicative integer basis of the positive rationals. A finite
relation cannot survive its largest prime coordinate; conversely each
ordinary prime is obtained inductively from its c(p) and smaller primes.

There is therefore a unique additive integer-valued homomorphism T on
the multiplicative positive rationals with

    T(2)=1,       T(c(p))=0 for every odd prime p.

If t_p=T(p), the exact triangular construction is

    t_2=1,
    t_p=-sum_{q<p} v_q(c(p)) t_q.

No numerical optimization or sign assumption is used in this definition.

## 2. Two independently reconstructed actual root products

At n=26, the neighbors are 25 and 27, so this is an even H2 input. Its
literal canonical denominator is

    S(26)=27/32.

Since t_2=t_3=1, one has

    T(S(26))=-5+3=-2.

At n=18230, the neighbors are the prime 18229 and
18231=3*59*103. The largest composite-neighbor prime square is
103^2=10609<18231, so this is also H2. The independent literal Fraction
computation gives

    S(18230)=
      3688466208606545372063963584121796449424548245051088298556005465331291688791436674140733440000
      /
      847602064170331582716998252708594187077273510362523896932322969.

The saved coordinate-by-coordinate weighted sum is exactly

    T(S(18230))=8.

For example, the positive contributions at primes 2,3,17,19,59,103
are 52,52,70,84,64,102, while the negative contributions at
11,13,29,31,337,1013 are -60,-54,-60,-60,-52,-84. The JSON file
records all 25 prime-coordinate contributions, whose total is 8.
The largest prime needed in that sum is 1013; its independently derived
weight is t_1013=42. The relevant weights t_337=52, t_103=34 and t_59=16
also agree with the triangular construction.

Consequently T(S(n)) is neither always nonpositive nor always
nonnegative on even non-twin H2 roots. The prime-other-neighbor condition
does not repair the proposed nonpositive inequality, because 18229 is
prime in the positive example. A claim that T alone always detects a
non-twin root is weaker than neither sign claim and also needs separate
care: already S(10)=3/2 has T(S(10))=0 while S(10)!=1.

## 3. Reproduction and scope

Run from the repository root:

    python research/oeis-2026-12-01/a277439/six_step_track/review_prime_basis.py

The implementation imports no originating evaluator, saved valuation
record or factorization certificate. It computes the two products by
memoized proper-divisor Fraction arithmetic and factors them by trial
primes bounded by their actual canonical child support. It then builds
the weights independently from the rational c(p) values and checks all
169 odd-prime basis constraints up to 1013. It saves the complete
fractions, exact prime coordinates, prime weights and every weighted
contribution in `prime_basis_independent_checks.json`.

Only the two specified root products are computationally audited here.
No new interval search, universal residual bound, or Lean certificate is
claimed. The basis argument itself is an all-parameter written proof.
