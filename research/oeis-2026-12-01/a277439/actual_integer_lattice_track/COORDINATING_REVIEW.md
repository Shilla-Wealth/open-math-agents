# Coordinating review: actual-support reconstruction and cone elimination

The coordinating agent independently checked sections 1–3 of `README.md`.
The reconstruction and prime-variable elimination are valid written
arguments. They characterize possible supports and relations; they do
not show that the resulting equations are impossible.

For an even H2 root, an odd composite neighbor with exactly two prime
factors can only be a lower prime square. The strict H2 inequality
excludes an upper square and either orientation of a distinct-prime
semiprime. Every other composite neighbor has at least three prime
factors counted with multiplicity. Consequently each of its prime
factors occurs in a composite proper divisor, and each pair of distinct
prime factors occurs together in such a divisor. This justifies the
clique components and the sole isolated-prime exception.

For a mixed-prime component, the largest proper divisors obtained by
removing two different prime factors are composite and have lcm equal
to the original neighbor. Thus the lcm of all composite children
recovers every exponent. For a prime-power component the maximum is
p^(e-1), so multiplying by p recovers p^e. The required saturation
check prevents an arbitrary clique from being mistaken for a full
proper-divisor set.

Two components determine both neighbors, which must differ by two.
One component determines a neighbor m, leaving only roots m-1,m+1;
the other neighbor can be prime, or a prime square only in the lower
position. Final H2 and exact-support checks are necessary and are
explicitly retained. If the composite support is empty, the only
non-twin H2 possibility has a single prime child and is already
nonunit. The statement applies to even roots, not all odd roots.

The prime-basis matching equation follows from uniqueness of the
integer triangular basis: selected primes occur once, the composite
children occur once, and the possible isolated prime is disjoint from
the recovered prime set. The resulting required coefficients are
exactly -1 on those primes and zero elsewhere, with scalar T=0.

For the broader divisor-monotone cone, the forced prime exponent
`a_p=-Gamma_p(b)` must dominate every selected composite exponent
with p dividing its index. This is precisely
`Gamma_p(b)<=-max({b_m:p divides m} union {0})`. Together with the
composite-divisibility inequalities and scalar equation it is both
necessary and sufficient, over the reals as a valuation-kernel
statement. The distinction between that kernel statement and a
single arbitrary-real logarithmic product equation is correct.

The separate independent review in
`../unit_descent_continuation/MONOTONE_DUAL_REVIEW.md` certifies the
finite 5001-domain dual. No uniform extension, integral-valued product
claim, or unit-preserving descent follows from either review.
