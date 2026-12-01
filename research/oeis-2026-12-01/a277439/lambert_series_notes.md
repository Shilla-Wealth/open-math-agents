# A277439: formal series formulation and rejected invariants

Research notes, 1 December 2026. These identities do not resolve the conjecture.

For a prime p put e_p(n)=v_p(c(n)), and let

    E_p(x) = sum_{n>=1} e_p(n) x^n,
    B_p(x) = sum_{m>=1} (sum_{d|m, 1<d<m} e_p(d)) x^m.

Since e_p(1)=0, rearranging coefficientwise finite sums gives

    B_p(x) = sum_{k>=2} E_p(x^k).

The canonical recurrence therefore yields the formal identity

    E_p(x) + (x+x^(-1)) sum_{k>=2} E_p(x^k)
      = sum_{j>=1} x^(p^j)/(1-x^(p^j)).

There is no negative-degree or constant boundary term: B_p starts at degree
at least four. Let T(F)=(x+x^(-1)) sum_{k>=2} F(x^k). On series of order at
least two, T raises the order from r to at least 2r-1. Consequently the
coefficientwise inverse is well defined:

    E_p = sum_{r>=0} (-T)^r F_p,
    F_p = sum_{j>=1} x^(p^j)/(1-x^(p^j)).

This is another expression for the signed divisor-path expansion. In
characteristic two the alternating signs disappear, suggesting an exact
squareclass calculation. It does not itself show that a non-twin index has
a nonzero coefficient for some prime p.

## Exact counterexamples to tempting shortcuts

The full prime-exponent recurrence through 50,000 rejects these proposed
invariants. They must not be used as lemmas in a proof.

- The greatest prime factor of n always has positive valuation in c(n):
  at n=63, v_7(c(n))=0; at n=175, v_7(c(n))=-1.
- For composite m, its greatest prime factor always has positive valuation
  in D(m): at m=875, v_7(D(m))=-1; at m=2401, v_7(D(m))=0.
- The largest prime occurring in D(n-1)D(n+1) always has positive valuation:
  at n=17 the product is 2^5 * 3^4 / 5, so its largest prime has valuation -1.

These are exact vector calculations. They are distinct from floating-point
logarithms used only to suggest numerical size patterns in exploratory code.

## Literature check

The related OEIS A276835 uses a different recurrence, involving n and n-2.
Its commentary still labels the twin-prime characterization a conjecture.
Its informal justification of the converse does not control cancellation
and supplies no proof of A277439. A283265 is a Boolean sieve recurrence;
its absence of rational cancellation prevents a direct transfer to this
problem. Sources:

- https://oeis.org/A277439
- https://oeis.org/A276835
- https://oeis.org/A283265

## Open direction

The prime-support interval and the large-prime lemma explain a broad class
of non-twin inputs. The remaining case involves composite neighbors with
all prime factors below sqrt(n+1). The observed two-valuation and primitive
vector patterns require proofs of their own; larger finite searches alone
do not establish them.
