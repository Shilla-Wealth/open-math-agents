# A weighted divisor-poset sign theorem for the universal kernel

Date: 1 December 2026. This is an independently reviewed internal written
argument, not a Lean-checked result or a solution of A277439. The separate
`INDEPENDENT_REVIEW.md` confirms the proof and supplies a shorter resolvent
argument and an explicit nonnegative multiaffine coefficient formula.

## 1. The Laurent coefficient polynomial

For the centered universal kernel C(a,b), put

\[
P_a(z)=\sum_{|b|<a}C(a,b)z^b,\qquad a\ge1.
\]

The kernel recurrence gives the finite Laurent-polynomial identity

\[
P_a(z)=1-(z+z^{-1})
 \sum_{\substack{q\mid a\\q\ge2}}P_{a/q}(z^q).
\]

In particular P_1=1. Induction shows reciprocity P_a(z)=P_a(z^{-1})
and support in [1-a,a-1]. For an edge with quotient q, a child exponent
has absolute value at most a/q-1, so its new exponent is at most a-q+1.

Write lambda(a)=(-1)^Omega(a), where Omega counts prime factors with
multiplicity. Let R(a) count ordered factorizations of a into squarefree
integers at least 2, including the empty factorization for a=1.
Thus R(1)=1, and

\[
R(a)=\sum_{\substack{s\mid a,\ s\ge2\\s\text{ squarefree}}}R(a/s)
\quad(a>1).
\]

Every a has at least one such factorization (list its prime factors),
so R(a)>0.

## 2. Exact total coefficient sum

The total f(a)=P_a(1) satisfies

\[
f(a)=1-2\sum_{\substack{d\mid a\\d<a}}f(d).
\]

Let **1** denote the constant-one arithmetic function, epsilon the
Dirichlet-convolution identity, and mu the ordinary Moebius function.
Then (2**1**-epsilon)*f=**1**. Pointwise multiplication by the completely
multiplicative lambda is a convolution automorphism. Hence

\[
(2\lambda-\epsilon)*(\lambda f)=\lambda.
\]

The convolution inverse of lambda is mu^2, the indicator of squarefree
integers. Convolving gives

\[
(2\epsilon-\mu^2)*(\lambda f)=\epsilon.
\]

With h=mu^2-epsilon, the inverse of epsilon-h is the coefficientwise
finite sum \(\sum_{j\ge0}h^{*j}\). Its value at a counts exactly R(a).
Therefore

\[
\boxed{P_a(1)=\lambda(a)R(a).}
\]

For example R(p^r)=1, R(pq)=3 for distinct primes, and R(p^2q)=5.
These are total polynomial sums, not individual kernel coefficients.

## 3. A stronger theorem with independent vertex weights

Fix a>=1 and index matrices by its positive divisors in increasing order.
Let Z be the incidence zeta matrix, Z(d,e)=1 if d divides e and 0 otherwise.
Put B=Z-I. Choose an independent real weight w_d>=2 at every divisor d,
write W=diag(w_d), and define

\[
M=I+WB,\qquad Q=M^{-1}\mathbf1.
\]

The inverse exists because M is upper triangular with diagonal 1.
Equivalently, solve the descending triangular recurrence

\[
Q_d=1-w_d\sum_{\substack{d\mid e\mid a\\e>d}}Q_e.
\]

**Theorem.** For every choice of these weights,

\[
\boxed{\lambda(a)Q_1\ge R(a)>0.}
\]

The proof uses two elementary incidence-matrix facts rather than a
positivity assumption about the original rational recurrence.

### 3.1 Signs of inverse matrix entries

Let J=Z^{-1}, so J(d,e)=mu(e/d) when d divides e. Set T=W-I. Direct
multiplication gives

\[
M=(I-T(J-I))Z,
\qquad
M^{-1}=J\sum_{k\ge0}[T(J-I)]^k.
\]

The sum is finite because J-I is strictly upper triangular. Every
nonzero summand of the (d,e) entry follows a divisor chain with squarefree
successive quotients. The product of their Moebius signs is lambda(e/d).
All remaining factors are nonnegative when w_d>=1. Thus

\[
\lambda(e/d)(M^{-1})_{d,e}\ge0\quad(d\mid e).
\]

When every w_d>=2, this inequality is strict: a chain of successive prime
quotients exists, and all its T factors are at least 1. Entries for
incomparable d,e vanish.

### 3.2 Increasing one weight

Suppose w_d is raised by t>=0. Write u for the d-th basis vector and v^T
for row d of B, so the new matrix is M+tuv^T. Upper triangularity implies
v^T M^{-1}u=0. The exact rank-one inverse formula therefore gives

\[
Q'_1-Q_1=-t(M^{-1})_{1,d}(BQ)_d.
\]

This formula has no approximation or convergence hypothesis.

Proceed by strong induction on a; a=1 is immediate. For d>1, the
subproblem on the interval [d,a] is precisely the same construction on
the divisors of a/d, with relabeled weights. The induction hypothesis gives

\[
\lambda(a/d)Q_d\ge R(a/d)\ge1.
\]

Since (BQ)_d=(1-Q_d)/w_d, its sign is opposite to lambda(a/d), allowing
zero when Q_d=1. Combining with the inverse-entry sign shows

\[
\lambda(a)(Q'_1-Q_1)\ge0\quad(d>1).
\]

Start with all weights equal to 2. Then Q_1=f(a)=lambda(a)R(a).
Keep w_1=2 and increase the other finitely many weights to their desired
values one at a time. The displayed inequality preserves the bound.

Finally vary w_1. The quantities Q_e for e>1 do not depend on w_1,
so Q_1=1-w_1 L for the fixed L=sum_{e>1}Q_e. At w_1=2 the established
bound implies L<=0 when lambda(a)=1, and L>=1 when lambda(a)=-1.
Increasing w_1 consequently preserves the same bound. This completes
the induction.

## 4. Consequences for the Laurent kernel

For any real z>0 choose w_d=z^d+z^{-d}>=2. The triangular recurrence
identifies Q_d with P_{a/d}(z^d). In particular,

\[
\boxed{\lambda(a)P_a(z)\ge R(a)>0\qquad(z>0).}
\]

Thus P_a has no positive real zero and its sign there is determined by
Omega(a). Its signed magnitude is minimized at z=1. The same proof
shows coordinatewise monotonicity in the weights, so the signed magnitude
is nondecreasing as |log z| increases.

The assumption z>0 matters: P_96(-1)=-1. There is no asserted uniform
positive sign after replacing z by -z.

## 5. What this does not prove

The global valuation of c(n) selects one coefficient from each relevant
prime-power alias band and then sums over a and the prime-power exponent.
It does not evaluate a complete P_a at a positive real argument. Moreover,
different a have different Liouville signs. Therefore the theorem above
does not exclude cancellation in the fixed-n valuation, prove binary odd
nonintegrality, or establish the original fixed-point conjecture.

It supplies a global, unrestricted sign and magnitude statement about
the full coefficient polynomials, including even a. Any proposed use
for A277439 still needs an explicit bridge from these whole-polynomial
evaluations to the particular coefficient selections. No such bridge
is claimed in this note.

## 6. Checks

`kernel_polynomial.py` independently builds the Laurent polynomials,
counts ordered squarefree factorizations, compares coefficient recurrence
values, and checks weighted divisor systems by exact integer arithmetic.
Its finite outputs are supplementary checks of the written proof, not
a proof of the unrestricted theorem or a Lean certificate.
