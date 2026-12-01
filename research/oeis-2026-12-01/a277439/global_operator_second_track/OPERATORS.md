# Ternary conjugation and a factorial cumulation obstruction

Date: 1 December 2026. **A277439 remains unsolved.** This note derives new
exact operator identities from the existing Lambert-series equation and
records a failed global integrality route. None of the auxiliary
counterexamples below is a counterexample to A277439.

The earlier dyadic identities and Artin–Schreier reformulation are already
in ../theory/square_boundary_and_series.md. They are not claimed as new
here. In particular that older note also already proves the own-prime
classification at the root p²+1; the later general near-square product
formula must not relabel that special case as new.

## 1. Operator conventions

Fix a prime p, write e_p(n)=v_p(c(n)), and set e_p(0)=e_p(1)=0. Define

    E_p(x)=sum_{n>=1} e_p(n)x^n,
    F_p(x)=sum_{n>=1} v_p(n)x^n,
    (D_q f)(x)=f(x^q),
    A(x)=x+x^(-1),     K(x)=A(x)-1.

The already reviewed canonical equation is

    E_p + A sum_{q>=2} D_q E_p = F_p.                 (1)

All series identities below are coefficientwise. The relevant series
start in degree at least two; the negative first power in A and K
therefore introduces no negative exponents in (1). Dilations compose
as D_q D_r=D_(qr), but do not commute with nonconstant multipliers.

## 2. A ternary conjugation

Put H_3=sum_{a>=0}D_(3^a)E_p. Then

    E_p=(I-D_3)H_3,
    sum_{q>=1}D_q E_p=sum_{q>=1, 3 not dividing q}D_q H_3.

Substitution into (1) gives

    H_3 + K D_3 H_3
      + A sum_{q>=2, 3 not dividing q}D_q H_3 = F_p.  (2)

Work in half-integral powers of x and define

    B_3(x)=x^(1/2)+x^(-1/2),
    J_3(x)=B_3(x)H_3(x).

The elementary identity

    B_3(x^3)=K(x)B_3(x)

turns (2) into

    J_3(x)+J_3(x^3)
      +sum_{q>=2, 3 not dividing q} R_q(x)J_3(x^q)
        =B_3(x)F_p(x),                              (3)

where

    R_q(x)=A(x)B_3(x)/B_3(x^q)
          =x^((q-3)/2)(1+x^2)(1+x)/(1+x^q).

In particular R_2=B_3. This removes powers of three exactly, including
the nonconstant substitution multipliers; there is still a residual.
The least degree of R_q J_3(x^q) is at least 2q-3/2, so the residual
is coefficientwise finite.

### A positive source does not imply positive transformed coefficients

In the variable y with x=y², the coefficient of y^13 in J_3 for p=2 is

    e_2(6)+e_2(2)+e_2(7)=1+1-3=-1.

These are immediate canonical values: c(2)=2, c(6)=6, c(7)=7/24.
The coefficient of y^13 in the source B_3 F_2 is nevertheless
v_2(6)+v_2(7)=1. In (3), the other contributions at that degree are
zero from J_3(y³), one from the q=2 residual, and one from q=4.
No q>=5 can reach degree 13. Thus the exact equation is

    -1 + 0 + 1 + 1 = 1.

This defeats the proposed positivity shortcut already in the small
2,3 dilation subsystem. It does not assert anything false about the
original noncancellation target.

## 3. Simultaneous removal of two and three, and a gauge obstruction

Let H=sum_{a,b>=0}D_(2^a 3^b)E_p. Uniqueness of the 2,3-free part of an
integer gives

    E_p=(I-D_2)(I-D_3)H,
    sum_{q>=1}D_q E_p=sum_{q>=1, gcd(q,6)=1}D_q H.

Consequently

    H+K(D_2 H+D_3 H-D_6 H)
      +A sum_{q>1, gcd(q,6)=1}D_q H = F_p.           (4)

The mixed D_6 term and its minus sign are essential.

No nonzero scalar gauge B can simultaneously turn the K D_2 and K D_3
coefficients into Laurent monomials, even allowing different constants
and half-integral or rational powers. Suppose otherwise that

    K(x)B(x)/B(x²)=c_2 x^a,
    K(x)B(x)/B(x³)=c_3 x^b,

with nonzero constants c_2,c_3. Computing B(x^6) in both orders forces

    K(x³)/K(x²)=x^(2a-b).                           (5)

But the left side equals

    x^(-1)(1-x³+x^6)/(1-x²+x^4),

which is not a monomial: its expansion at zero has more than one term.
Equivalently it has exponent -1 at zero and exponent +1 at infinity.
This contradiction proves the assertion. It concerns a single scalar
multiplication gauge; it does not exclude other operator transformations
or resolve the arithmetic cancellation problem.

## 4. A different rational gauge and an exact rounded Möbius recursion

There is a useful alternative to monomial normalization. Write

    T=sum_{q>=1}D_q,
    M=sum_{q>=1}mu(q)D_q,

where mu is the ordinary Möbius function. Coefficientwise Dirichlet
inversion gives MT=TM=I. Equation (1) can be factored exactly as

    [I-K(M-I)] T E_p=F_p.                           (6)

Now define a new integer sequence by

    J_p(x)=(T E_p)(x)/(1-x)=sum_{n>=0} j_p(n)x^n,
    j_p(n)=sum_{d=2}^n floor(n/d)e_p(d).             (7)

Thus j_p(n) is the valuation of the positive rational number

    Q(n)=product_{d=2}^n c(d)^floor(n/d).

This notation Q(n) is distinct from the source series F_p and from the
ternary J_3 of section 2. No integrality is assumed.

Dividing (6) by 1-x gives

    J_p(x)-sum_{q>=2}mu(q)L_q(x)J_p(x^q)
       =F_p(x)/(1-x),                              (8)

where a cancellation of the negative middle coefficient yields

    L_q(x)=K(x)(1-x^q)/(1-x)
          =x^(-1)+sum_{s=1}^{q-2}x^s+x^q.          (9)

All coefficients in (9) are nonnegative. Its q exponents form one
complete residue system modulo q. Hence coefficient extraction has
exactly one retained index:

    t_q(n)=floor(n/q)-1_(q divides n)+1_(q divides n+1)
          =floor((n-1)/q)+1_(q divides n+1).

For n>=2 and q>=2, t_q(n)<n. For q>n+1 it is zero, and j_p(0)=j_p(1)=0.
The boundary t_2(1)=1 is deliberate: strict descent is asserted only for
n>=2, and the values at zero and one are fixed separately.
The exact finite recursion is therefore

    j_p(n)=v_p(n!)+sum_{q=2}^{n+1}mu(q)j_p(t_q(n)).  (10)

For an integer r>=2, let the source-modulus response e_r be obtained by
replacing v_p(n) in the original recurrence with 1_(r divides n). Write
u_r(n)=sum_{d=2}^n floor(n/d)e_r(d). The identical proof gives

    u_r(n)=floor(n/r)+sum_{q=2}^{n+1}mu(q)u_r(t_q(n)). (11)

Here u_r is a source-modulus quantity, distinct from the full p-adic
valuation j_p. The latter is the sum of u_(p^k) over all positive powers
of p not exceeding n. The restriction r>=2 preserves the zero source
at index one used throughout the derivation.

Since (10) holds at every prime and all quantities are positive rational,
it also proves the exact multiplicative recurrence

    Q(0)=Q(1)=1,
    Q(n)=n! product_{q=2}^{n+1} Q(t_q(n))^mu(q), n>=2. (12)

This gives a second way to reconstruct Q(n), using exact rational
arithmetic and factorials without reusing the original valuation sieve.

### The punctured interval interpretation

The number t_q(n) counts the multiples of q in

    A_n={1,2,...,n-1,n+1}.

For n>=2 this set is closed under positive divisors. For q>=2, dividing its q-multiples
by q produces exactly the initial interval {1,...,t_q(n)}: if q divides
n+1 the extra quotient fills the next integer; otherwise there is no
extra quotient. This gives a concrete combinatorial interpretation of
the rounded argument in (10), but is not by itself a positivity proof.

## 5. The proposed global integrality invariant fails

The candidate was that Q(n) is an integer for every n. A still stronger
candidate was that every source-modulus cumulation u_r(n) is nonnegative,
equivalently that the q-integer deformation of Q(n) is a polynomial with
nonnegative cyclotomic exponents.

Precisely, replace each ordinary numerator source d in the canonical
recurrence by [d]_X=1+X+...+X^(d-1), producing c_X(d), and use the same
weighted product Q_X(n). The exponent of the cyclotomic polynomial
Phi_r(X) in [d]_X is 1_(r divides d) for r>=2. Thus its exponent in
Q_X(n) is exactly u_r(n). Distinct cyclotomic polynomials are coprime,
so a negative u_r(n) makes Q_X(n) nonpolynomial after full cancellation.
Specialization at X=1 recovers the canonical rational Q(n).

The stronger candidate already fails at

    u_3(284)=-3.

At that same n, the higher three-power source coordinates are

    u_9=9, u_27=7, u_81=1, u_243=1,

so the actual valuation is v_3(Q(284))=15. This distinguishes failure of
polynomiality from failure of integer specialization.

The integer candidate itself fails at

    v_2(Q(22575))=-18.

The independent implementation of (12) reconstructs the complete reduced
rational Q(22575). Its numerator has 150966 bits and its denominator is
exactly

    94633984 = 2^18 * 19^2.

The full numerator and denominator are saved in
factorial_cumulation_exact_fraction.json. Thus the rational audit also
gives v_19(Q(22575))=-2 at this same fixed input. It does not claim that
22575 is the first nonintegral Q at every prime.

The two-power source coordinates at this input, for r=2,4,...,16384, are

    1538, -3852, 307, 1501, 114, 209, 80,
    42, 22, 10, 7, 2, 1, 1.

Their sum is -18. Hence higher prime powers need not repair the negative
source-modulus coordinates. The original propagation and the independent
rounded-Möbius rational reconstruction agree exactly.

This was found by a single declared test of the primes up to 31 and
indices at most 100000. The test stopped during its first prime p=2,
at n=22575; no later prime or suffix was examined. This is a targeted
falsification of the new cumulation invariant, not an extension of the
original A277439 verification range. Exact independent arithmetic and
reproduction files accompany this note.

The positive residue coefficients in (9), the divisor-closed punctured
interval, and the factorial source therefore do not yield integrality.
The Möbius signs in (10) can still reverse the final valuation. The
canonical fixed-point question remains open.

## 6. Reproduction and verification scope

Run from the repository root:

    python research/oeis-2026-12-01/a277439/global_operator_second_track/factorial_cumulation_probe.py
    python research/oeis-2026-12-01/a277439/global_operator_second_track/factorial_cumulation_verify.py

The first script evaluates the canonical prime-valuation recurrence and
the weighted sum in (7) with arbitrary-precision integers. It records
the declared cap, the actual stopping point and the unvisited suffix.

The second imports neither that search script nor any kernel evaluator.
It computes Möbius values by trial division and evaluates (12) with
Fraction over 394 recursive states. It checks every source-power value
by (11), and independently checks the five three-power values at n=284
using complete trial-divisor lists. It also checks 10000 punctured-interval
instances, including n=1 and t_2(1)=1.

The operator identities are all-parameter written proofs. The two
auxiliary failures are exact computational certificates. Neither is a
Lean certificate, a new original-conjecture bound, or a full solution.

A separate mathematical review is saved in
../paired_arithmetic_second_track/OPERATOR_REVIEW.md. Its independent
review_operators.py eliminates the canonical c-sources downward directly,
without using the rounded-Möbius recursion. It reconstructs the complete
same Q(22575), including the exact numerator and reduced denominator,
and checks the source-modulus and ternary examples. Thus the rational
failure has both a transformed-recursion check and a direct canonical
source-expansion check.
