# A prime-basis square coefficient and a cube-neighbor exclusion

1 December 2026. **The unrestricted A277439 theorem remains open.**
The argument below is a new written deduction from the canonical recurrence
and the existing integral prime basis. The coordinating researcher and a
second independent researcher have reviewed and accepted the complete
argument, including the contracted-source edges and prime stops. The
separate review and literal rational audit are recorded in
`../squareclass_global_track/PRIME_BASIS_SQUARE_REVIEW.md`.
No additional Lean theorem is claimed.

## 1. The coordinate and its contracted recurrence

The existing triangular-basis proof in
`../integer_relation_track/README.md` shows that

    2, c(q) for odd primes q

is an integral multiplicative basis of the positive rationals. Fix an odd
prime p. Let B_p be its additive integer coordinate, characterized by

    B_p(2)=0,       B_p(c(q))=1 if q=p, and 0 otherwise.

Write b_p(x)=B_p(c(x)). Thus b_p(1)=b_p(2)=0, and a prime-index column
other than p is zero. The ordinary-prime weight is

    B_p(q)=1_(q=p) + sum_(d in A_q) b_p(d)                 (1)

for every odd prime q; here A_q is the canonical multiset of proper
divisors greater than one of q-1 and q+1. Formula (1) follows by applying
B_p to q=c(q)D(q-1)D(q+1). At q=2 the weight is zero.

For **composite** x, factoring its source integer and using (1) gives

    b_p(x) = v_p(x)
       + sum_(q|x, q odd prime) v_q(x) sum_(d in A_q) b_p(d)
       - sum_(d in A_x) b_p(d).                           (2)

Every argument on the right is smaller than x. Prime-index values are
the basis values above and must not be expanded by (2). This is the
essential difference from an ordinary p-adic valuation.

## 2. Affine paths, including the new positive edges

Expanding (2) gives finite signed paths terminating at a positive multiple
t of p. A composite terminal contributes v_p(t); the prime terminal p
contributes 1. Other prime terminals contribute zero.

There are two kinds of edge from x to d:

1. An original negative edge has x=k*d+epsilon, k>=2, epsilon=+/-1.
   Branch multiplicities are retained.
2. A positive factor-prime edge has x=h*q, with q an odd prime factor of
   the composite x, h>=2, and q=k*d+epsilon, k>=2. Thus

       x=(h*k)*d+h*epsilon.

   Its multiplicity is v_q(x). Its affine offset has the strict bound
   |h*epsilon|<=h*k-2.

Both types have x=a*d+b with a>=2 and |b|<=a-1. Composing any path gives

    x=Q*t+B,       |B|<=Q-1.                              (3)

Moreover, equality |B|=Q-1 requires every edge to attain its local bound,
and all offsets to have the same sign. Positive factor-prime edges never
attain that bound. An original edge attains it only when k=2. Hence an
extremal path consists entirely of original quotient-2 edges, all with
the same sign. There is no hidden multiplicity in such a path: every
edge has coefficient -1 and is uniquely specified by its child, and its
terminal p has source coefficient 1.

This proves, in particular, the support rule used in the scalar code:
b_p(x)=0 for x<2p-1 except x=p. For composite x in that range, every prime
factor is below p and every neighboring proper divisor is below p.

## 3. Proper divisors just below the square

The following strengthened closure statement holds for this new coordinate:

> If R is positive, R<=p^2-1, and R=+/-1 (mod p), then
> b_p(d)=0 for every proper divisor d>1 of R.

Indeed, suppose a path from d=R/k, k>=2, reaches a multiple t>=p of p.
By (3),

    R=k*(Q*t+B) >= k*Q*(p-1)+k.

Since R<=p^2-1 and k>=2, this forces kQ<=p. Consequently

    |kB|<=kQ-k<=p-2.

The congruence kB=+/-1 (mod p) now forces kB=+/-1 as an integer, which
is impossible because k>=2 divides kB. Thus there is no such source path,
independently of possible cancellation between paths. In particular,

    B_p(D(p^2-1))=0.                                     (4)

## 4. The upper boundary has at most one source path

Now let R=p^2+1 and d=R/k, k>=2. The same inequality gives kQ<=p+1 and
therefore |kB|<=p-1. Since kB=1 (mod p), either kB=1 or kB=1-p.
The first is impossible. The second implies

    k | gcd(p-1,p^2+1)=2.

Thus k=2, B=-(p-1)/2. The inequalities |B|<=Q-1 and 2Q<=p+1 force

    Q=(p+1)/2,    B=-(Q-1),    t=p.                       (5)

By the extremal classification in section 2, Q must be 2^s, and the
unique possible path consists of the successive nodes

    x_j=2^j*(p-1)+1,      j=0,...,s,
    x_0=p,               x_s=(p^2+1)/2.                  (6)

The path survives the contracted recurrence exactly when **every
nonterminal node x_1,...,x_s is composite**, including the starting child
x_s. If any of those nodes is prime, its basis value is zero and the
path is cut there. Let delta be 1 when Q is a power of 2 and all these
nodes are composite, and 0 otherwise. Then

    B_p(D(p^2+1)) = delta*(-1)^s,                         (7)

where the right side is understood as zero if Q is not a power of 2.
Every other proper divisor has zero coordinate. This is a complete path
classification, not a largest-path approximation.

For p=3, the sole candidate child is 5, which is prime, so delta=0.
For any larger prime p with p+1=2^(s+1), the exponent s+1 is prime:
if it were composite, the standard factorization of 2^(ab)-1 would
factor p. It is then odd, so s is even. Consequently (7) is either 0
or 1 for every odd prime p; the p=3 case is zero.

## 5. The square coefficient and the original cube-neighbor family

Since B_p(p)=1 and the only prime factor of p^2 is p, the canonical
recurrence together with (4)-(7) gives the exact formula

    b_p(p^2)=2-delta*(-1)^s in {1,2}.                    (8)

Equivalently, the extra positive sum in (2) is
2*sum_(d in A_p)b_p(d)=0: every such d is below p and has zero coordinate.

In particular,

    B_p(D(p^3))=b_p(p)+b_p(p^2) in {2,3}.                (9)

**Original-input consequence.** Let n>2 be even. Suppose one neighbor
is p^3 for an odd prime p, and the other neighbor is prime or semiprime,
where semiprime includes a prime square. Then c(n)!=n.

The proper divisors greater than one of p^3 are p and p^2. On the other
branch, a prime contributes an empty product, r^2 contributes c(r)
**once**, and distinct-prime r*s contributes c(r)c(s). Since the two
odd neighbors are coprime, all these other primes differ from p, and
their B_p coordinates are zero. Therefore (9) is also B_p(S(n)), which
is positive. The unit rational has every basis coordinate zero, so
S(n)!=1 and c(n)=n/S(n)!=n.

This extends the already known prime-opposite cube case to a semiprime
opposite neighbor. Ordinary p-valuations cannot justify this extension:
an odd prime-index value c(r) with r!=p can have a nonzero ordinary
p-valuation. Its B_p coordinate is zero by definition.

### A repeated largest prime also allows a semiprime opposite neighbor

Let q<p be distinct odd primes. Both pq-1 and pq+1 are congruent to
+/-1 modulo p, and

    pq+1 <= p*(p-2)+1 <= p^2-1.

The closure result of section 3 therefore gives zero for both neighboring
D coordinates at pq. Moreover B_p(q)=0 because q<p, whereas B_p(p)=1.
Hence

    b_p(pq)=1.

The proper divisors greater than one of p^2*q are p,q,p^2,pq, so

    B_p(D(p^2*q))=2+b_p(p^2) in {3,4}.                  (10)

Consequently the same original-input exclusion holds when one neighbor
is p^2*q with q<p, and the other is prime or semiprime. Coprimality of
the odd neighbors ensures that none of the other branch's prime-index
columns is c(p). Its B_p coordinate is exactly zero, including when
that neighbor is a prime square.

## 6. Consequence for a hypothetical small composite support

An actual even-root support with no composite child is a product of
distinct prime-index basis elements and cannot be a nonempty unit.
If it has exactly one composite child, that child's branch must be p^3:
the only odd integer having exactly one proper composite divisor is a
prime cube. The other branch has no proper composite divisor and is prime
or semiprime. Section 5 excludes this case.

Thus a non-twin even counterexample would require at least two composite
children. If it had exactly two, they cannot lie on separate prime-cube
branches, since distinct cubes greater than one cannot differ by two.
They must be on one branch, whose factorization is

    p^4  or  p^2*q,       p,q distinct odd primes.

The other branch must again be prime or semiprime. The classification
uses tau(m)-omega(m)-2 for the number of proper composite divisors of a
**composite** m:
value 2 gives exactly the displayed possibilities. These are precisely
the first kinds of branch where the saved own-prime cancellations occur.
Formula (10) excludes the p^2*q alternative when the repeated prime p
is the larger one. Thus with exactly two composite children the remaining
possibilities are p^4, or p*q^2 with q<p. The present argument does not
exclude either of those forms in general.

## 7. Computation and remaining scope

`verify_prime_basis_square.py` checks the exact contracted coordinate
against ordinary canonical valuation vectors reduced in the integral
basis, and against literal rational reconstruction, on fixed square
boundaries and original cube-neighbor examples. The path proof establishes
the all-parameter statement; these examples audit implementation and
prime-cut boundaries.

The separate `prime_basis_own_coordinate.py` retains four already saved
own-prime cancellation branches and the separately saved 3^9 family.
Their new own basis coefficients are
-2,-159,93,-8,-43, respectively for 7^4,17^6,3^9,953^4,4327^4. They are
finite observations, not a universal prime-basis survival theorem. The
ordinary own coordinate at D(3^9) is 119, so that case is **not** an
own-prime cancellation. The
file also records the frozen, inconclusive 19-prime fourth-power
diagnostic through 71; no larger range was attempted. The original
H2 cancellation gap is not closed.
