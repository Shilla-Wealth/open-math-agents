# Arbitrarily high sparse valuations with coprime exponents

## The proved diagnostic result

For every integer K>=3, there are arbitrarily large odd L and integers
0<j<L such that

    gcd(L,j)=1,    j=3 (mod 6),    v_7(F(L,j))=K,
    F(L,j)=7*10^L-18*10^j-25.

Both j and L-j can be arbitrarily large. These pairs are **not**
counterexamples to A398769: we choose them with K<L-2, so they fail the
required product divisibility. The result rigorously refutes any proposed
upper bound for this valuation depending only on gcd(L,j), and shows why
fixed precision cannot settle the arbitrary-length condition.

This is an elementary human proof, with reproducible exact examples. It
does not assert that the ratio v_7(F)/L can be large.

## 1. A polynomial parameter family

For n>=0, define

    L(n)=84n^2+1,
    j(n)=42n^2+42n+81,
    H(n)=F(L(n),j(n)).

For n>=17, the length is odd, j=3 (mod 6), 0<j<L, and both j and L-j
exceed 10,000. Also L-2j=-84n-161 is unbounded, so this is not the
previously proved central-position family.

Put q=10^6. Then

    H(n)=70*q^(14n^2)-18000*q^(7n^2+7n+13)-25.

We have q=1+7u with u=1 (mod 7). Furthermore q^7=1+49 (mod 343),
and H(0)=0 (mod 343). Expanding the displayed powers modulo 343 gives

    H(n)/49 = 4n(n+1) (mod 7).                           (1)

In particular 49 divides H(n) for all n, and n=0 modulo 7 is a simple
root of this divided congruence.

## 2. An exact lifting identity

For t>=1 and an integer c in {0,...,6}, elementary binomial expansion gives

    H(n+c*7^t)-H(n)
      =4(2n+1)c*7^(t+2)  (mod 7^(t+3)).                 (2)

Here is the valuation accounting. Write h=c*7^t. The exponent increments
for the powers of q are

    Delta_L=14h(2n+h),
    Delta_j=7h(2n+h+1).

Since q-1 has valuation 1, q^Delta_L-1 is divisible by 7^(t+2),
and multiplication by 70 makes its contribution vanish modulo 7^(t+3).
For the second term,

    q^Delta_j-1 =49u*h*(2n+h+1) (mod 7^(t+3)).

All higher binomial terms have valuation at least t+3. Reducing the
remaining coefficient modulo 7 uses -18000=4 (mod 7), q=1 (mod 7),
u=1 (mod 7), and h=0 (mod 7), yielding (2).

Starting with n_3=0 modulo 7, suppose

    n_K=0 (mod 7),    H(n_K)=0 (mod 7^K),
    0<=n_K<7^(K-2).

Identity (2), with t=K-2, shows that exactly one of
n_K+c*7^(K-2), c=0,...,6, gives divisibility by 7^(K+1): its next
residue changes by the unit coefficient 4c. This constructs n_K for
every K. Conversely, each of the other six choices gives valuation
exactly K. Further changes by multiples of 7^(K-1) preserve that exact
valuation, by the same identity or its binomial proof.

## 3. Enforcing coprimality independently

Write m=12n+23. The two polynomial identities

    L-2j=-7m,
    12L=7m(m-46)+3715,
    3715=5*743

show that gcd(L,j) divides 3715: the gcd is prime to 7 because L=1
(mod 7), so the first identity makes it divide m, and the second then
makes it divide 3715.

The integer 743 is prime. A common factor 5 is possible only when
n=1 (mod 5), and a common factor 743 is possible only when
n=60 (mod 743), as follows by solving m=0 modulo those primes.
Avoiding these two residue classes therefore ensures gcd(L,j)=1.

After fixing the desired 7-adic lift and choosing a nonroot next digit to
make the valuation exactly K, the Chinese remainder theorem lets us avoid
both bad classes independently. Its moduli are coprime. Adding arbitrary
positive multiples of their product preserves all three conditions and
makes n, L, j, and L-j arbitrarily large. We can in particular impose
K<L-2. This proves the stated diagnostic result.

## 4. Exact implementation and scope

`coprime_lifts.py` constructs examples for every K=3,...,40 by default.
It checks coprimality, the next nonzero residue, the unrestricted modulo-49
table, and a finite cross-check of (2). Those finite tests check the
implementation; the general proof of (2) is the binomial argument above.
The large decimal numbers are represented by their exponents rather than
materialized.

```sh
python coprime_lifts.py --max-precision 40 --output coprime-lifts.json
```

Every output record explicitly shows the achieved valuation K and the much
larger required valuation L-2. None is a candidate surviving the original
divisibility condition. The construction is a stress test of potential
lemmas, not a new length search and not evidence of an actual counterexample.
