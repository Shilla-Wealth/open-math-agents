# Independent review of the weighted kernel theorem

Date: 2026-12-01. Reviewed source: `WEIGHTED_KERNEL.md`.

## Verdict

**The weighted divisor-poset theorem is correct as a written mathematical
argument.** The matrix factorization, signs of the inverse entries,
rank-one update, induction on proper quotient intervals, and treatment of
the first weight are all valid. No correction is required.

There is a shorter direct proof by a resolvent identity. It also leads to
an explicit multiaffine expansion with nonnegative integer coefficients
in the independent increments w_d-2. Those deductions are proved below
and independently checked in `independent_review.py`.

This is not a Lean certificate and does not settle A277439. The gap
between full polynomial evaluations and fixed-index coefficient selections
remains explicit in Section 7.

## 1. Definitions and the value at constant weight 2

Fix a positive integer a, and index matrices by its positive divisors in
increasing order. Set

    Z(d,e) = 1_{d|e},   B=Z-I,
    M_W=I+WB,          Q(W)=M_W^(-1) 1,

where W=diag(w_d). For the asserted inequality, every w_d is at least 2.
The matrix M_W is upper triangular with diagonal 1, independently of the
weights. Its inverse therefore always exists, with entries polynomial in
the weights.

Write lambda(n)=(-1)^Omega(n). Let R(n) count ordered factorizations into
squarefree integers greater than 1, with the empty factorization counted
at n=1. Every n has such a factorization, so R(n)>=1.

At W=2I, write Q^0=Q(2I). The divisor-interval symmetry gives

    Q^0_d = f(a/d),
    f(n) = 1 - 2 sum_{e|n,e<n} f(e).

To verify the stated count identity independently, let zeta be the
constant-one arithmetic function and epsilon the Dirichlet identity.
The recurrence is

    (2 zeta-epsilon)*f = zeta.

Convolving with the arithmetic Moebius function mu gives

    (2 epsilon-mu)*f = epsilon.

Pointwise multiplication by lambda is a convolution automorphism, and
lambda*mu pointwise equals mu squared. Thus

    (2 epsilon-mu^2)*(lambda f) = epsilon.

The inverse of epsilon-(mu^2-epsilon) counts ordered products of
nontrivial squarefree factors. Consequently

    f(n)=lambda(n)R(n),
    Q^0_d=lambda(a/d)R(a/d).

The same recurrence shows f(n) is odd. Therefore R(n) is an odd positive
integer. In particular,

    s(n) := (R(n)-lambda(n))/2

is a nonnegative integer for every n, with s(1)=0.

## 2. Audit of the inverse-entry sign statement

Let J=Z^(-1), whose comparable entries are J(d,e)=mu(e/d), and set
T=W-I. The stated factorization is exact:

    (I-T(J-I))Z = (I+T)Z-T = I+W(Z-I) = M_W.

Hence

    M_W^(-1) = J sum_{k>=0} [T(J-I)]^k.

The sum is finite, because J-I is strictly upper triangular.

One can see the signs especially transparently by putting
Lambda=diag(lambda(d)). Define the strictly upper-triangular nonnegative
matrix H by

    H(d,e)=mu(e/d)^2  if d|e and d<e,
    H(d,e)=0         otherwise.

Then Lambda J Lambda=I+H, while Lambda(J-I)Lambda=H. Diagonal matrices
T and Lambda commute, so

    Lambda M_W^(-1) Lambda = (I+H) sum_{k>=0}(TH)^k.

For w_d>=1, every entry on the right is nonnegative. Thus

    lambda(e/d) (M_W^(-1))_(d,e) >= 0    when d|e,

and incomparable entries are zero. When all w_d>=2, comparable entries
are strictly positive after this sign change: a chain of prime quotients
connects d to e, each H edge is 1, and each T factor is at least 1.
The diagonal entries are already 1.

This confirms both the weak assertion at weights at least 1 and the
strict assertion at weights at least 2. No sign assumption on Q(W) was
used to prove it.

## 3. Direct proof of the weighted lower bound

Put V=W-2I, so its diagonal entries v_d=w_d-2 are nonnegative. Since
M_W=M_2+VB, the exact resolvent identity yields

    Q(W) = Q^0 - M_W^(-1) V B Q^0.

The constant-weight recurrence gives

    (BQ^0)_d = (1-Q^0_d)/2
              = -lambda(a/d) s(a/d).

Let

    K_W(d,e) = lambda(e/d) (M_W^(-1))_(d,e)

on comparable pairs. Section 2 proves K_W(d,e)>=0. Taking row 1 in the
resolvent identity and using lambda(d)lambda(a/d)=lambda(a) gives the
exact, nonnegative correction formula

    lambda(a) Q_1(W)
      = R(a) + sum_{d|a} v_d K_W(1,d) s(a/d).

Every summand is nonnegative. Therefore

    lambda(a) Q_1(W) >= R(a) > 0.

This proves the claimed theorem directly. It avoids an induction on a
and avoids treating w_1 separately. The original induction remains valid:
its use of the hypothesis is only on the proper quotient a/d for d>1,
and triangularity does make the rank-one denominator exactly 1.

The edge case a=1 is included: B=0, Q_1=1, R(1)=1, and the correction
sum vanishes because s(1)=0. The weight w_a is always irrelevant, as
the top divisor row has no strict successors.

## 4. Explicit nonnegative multiaffine coefficients

The correction formula gives positivity, and the full polynomial in the
increments v_d=w_d-2 has a simple coefficient description.

Let G=M_2^(-1). Incidence convolution gives

    G(d,e) = lambda(e/d) (2R(e/d)-1_{d=e})    if d|e,
    G(d,e) = 0                               otherwise.

For example, the arithmetic coefficient sequence of G is 2f-epsilon:
multiplying it by 2 zeta-epsilon gives epsilon. Moreover,

    BG = (I-G)/2.

In particular BG has zero diagonal and, for d<e with d|e,

    (BG)(d,e) = -lambda(e/d) R(e/d).

Now expand the finite inverse about M_2:

    Q(W) = sum_{j>=0} (-GVB)^j Q^0.

Strict triangularity makes the series finite. A monomial of degree k
can only come from a strict divisor chain

    d_1 | d_2 | ... | d_k,   d_1<d_2<...<d_k.

There is only one possible ordering of a given chain. No variable can
repeat. Consequently Q_1 is multiaffine, and monomials indexed by
incomparable divisor sets have coefficient zero.

For a nonempty strict divisor chain, its coefficient in lambda(a)Q_1 is

    [v_{d_1}...v_{d_k}] lambda(a)Q_1

      = (2R(d_1)-1_{d_1=1})
        * product_{i=1}^{k-1} R(d_{i+1}/d_i)
        * s(a/d_k).

The constant coefficient is R(a). This formula follows by substituting
the preceding expressions into

    (-1)^k G(1,d_1)
      (BG)(d_1,d_2)...(BG)(d_{k-1},d_k)(BQ^0)_{d_k}.

The signs multiply to lambda(a); all remaining factors are nonnegative
integers. Thus **every coefficient of lambda(a)Q_1, as a polynomial in
the increments w_d-2, is a nonnegative integer**.

This proves coordinatewise monotonicity for all weights at least 2 and
strengthens the original lower-bound statement. It is not an assertion
that the Laurent coefficients C(a,b) have one sign.

## 5. Consequences for positive real arguments

For z>0 set w_d=z^d+z^(-d). The triangular recurrence identifies

    Q_d(W)=P_{a/d}(z^d),
    Q_1(W)=P_a(z).

The proved inequality therefore gives

    lambda(a)P_a(z) >= R(a) > 0.

There are no positive real zeros. A strict refinement also follows:

    a>1 and z!=1  imply  lambda(a)P_a(z)>R(a).

Indeed, choose any prime p|a and put d=a/p. The coefficient of the
single variable v_d in Section 4 is

    (2R(d)-1_{d=1}) s(p) = 2R(d)-1_{d=1} > 0,

since s(p)=1. For z>0 with z!=1, v_d=z^d+z^(-d)-2>0. All other terms
are nonnegative. Thus z=1 is the unique minimizer of the signed
polynomial for a>1. The signed value strictly increases with |log z|.

There is also an exact moment consequence. Put z=exp(t). Each increment
has the expansion

    v_d = 2 sum_{j>=1} d^(2j) t^(2j)/(2j)!.

The nonnegative multiaffine expansion, together with the strictly positive
linear coefficient just identified, proves for every a>1 and k>=1 that

    lambda(a) sum_b C(a,b) b^(2k) > 0.

For a=1 these moments are zero. Odd moments vanish by reciprocity of P_a.

For completeness, deleting the central coefficient gives only

    lambda(a)(P_a(z)-1) >= R(a)-lambda(a) >= 0.

At z=1 this need not be strict: a=4 already has P_4(1)-1=0. This is
relevant because the original denominator valuation excludes the central
aliases.

## 6. Independent exact checks

The review program imports neither the originating implementation nor its
saved outputs. It uses:

- Inclusion-exclusion on binary incidence matrices to count ordered
  squarefree factorizations. For prime exponents alpha_i, the number with
  k factors is

      sum_{j=0}^k (-1)^j binom(k,j) product_i binom(k-j,alpha_i).

- Direct symbolic recurrence in the independent increments w_d-2, checked
  against the explicit coefficient formula for every strict divisor chain.
- Generic exact SymPy matrix inversion, including rational weights between
  1 and 2 for the inverse-entry sign assertion and rational weights at least
  2 for the resolvent lower bound.
- A separate recursive gcd/divisor evaluation of C(a,b) for the positive
  rational evaluations and moment checks.

All checks passed:

| Check | Exact cases |
|---|---:|
| Independent R counts, a<=300 | 300 |
| Explicit shifted-weight chain coefficients | 24,742 |
| Generic exact matrix-inverse entries | 15,249 |
| Direct resolvent identities | 106 |
| Positive rational evaluations | 500 |
| Strict even-moment checks | 400 |

The script, results, and log are `independent_review.py`,
`independent_review_checks.json`, and `independent_review_check.log`.
These computations check the transcription and examples; the all-index
justification is the algebraic proof above. No Lean formalization is
claimed here.

## 7. Remaining gap to A277439

The positivity is in the variables v_d=z^d+z^(-d)-2. These increments
contain a negative constant when expanded as Laurent polynomials, so
their positive coefficient expansion does not force positivity of the
individual C(a,b). Already

    P_4(z)=1+(z+z^(-1))(z^2+z^(-2)-2)
          =1-z-z^(-1)+z^3+z^(-3)

has mixed Laurent coefficients while being positive on every z>0.

The original fixed-index valuation extracts individual coefficients from
different P_a and different prime-power bands. It does not evaluate a
whole polynomial at a positive real number, and the Liouville signs vary
with a. The known cancellation

    v_3(c(14)) = C(5,-1)+C(6,-4) = -1+1 = 0

remains entirely compatible with the new theorem.

Accordingly, the weighted theorem, its resolvent proof, the explicit
nonnegative expansion, and the stated analytic consequences are accepted.
No coefficient-selection noncancellation theorem, binary odd
nonintegrality result, or proof of the original fixed-point conjecture
follows without a further argument.
