# Why the independently checked lattice certificates exclude their profiles

The five certificate files name particular digit-count and fixed-position
profiles. They do not cover all words of their lengths. Every remaining
position in a profile is either 3 or 7; write its choice as a bit x_i,
with digit 3+4x_i. The fixed counts make the digit product P and sum S
constant throughout that profile.

The checker independently reconstructs the value as

    N = B + sum_i 4*10^(p_i)*x_i,

and the exact count condition sum_i x_i=c. After dividing the congruence
by the checked common divisor, P*S|N becomes

    sum_i w_i*x_i = T (mod M).

For positive integers scale q and embedding height h, the reconstructed
integer row basis consists of:

- a row (2e_i, 2q*w_i, 2q, 0) for every free position;
- a row (0,...,0,2q*M,0,0);
- a row (1,...,1,2q*T,2q*c,h).

If a valid word existed, an integer combination of these rows would be

    (2x_1-1,...,2x_n-1,0,0,-h).

This vector is nonzero and has squared Euclidean norm exactly n+h^2.
Its existence follows from the congruence and count equations; it does
not require LLL to find it.

For every certificate the independent checker verifies an integer matrix
identity R=U*B and det(U)=1 or -1. Hence R and B generate the same integer
lattice. These identities are checked directly from the saved matrices;
no claim made by the LLL implementation is trusted.

Let r_i^* be the orthogonal Gram–Schmidt vectors of the rows of R. Any
nonzero integer lattice vector has a last nonzero integer coefficient c_k
in that row basis. Its orthogonal component in the r_k^* direction is
c_k*r_k^*, so its squared norm is at least ||r_k^*||^2, and therefore at
least min_i ||r_i^*||^2.

The checker recomputes these squared norms as ratios of consecutive
leading principal Gram determinants. All determinants are calculated by
exact fraction-free elimination; exact divisibility and positivity are
checked at every step. Thus no floating-point rounding is used.

The preferred certificates now use the full 5-adic suffix required by P*S,
and their filenames end in `-full5.json`. Their independently obtained
bounds are:

| Profile label | Free positions | Candidate norm squared | Floor of minimum orthogonal norm squared | Profile words excluded |
|---|---:|---:|---:|---:|
| L25-b3-d3-seed20263734-full5 | 17 | 42 | 167 | 24,310 |
| L25-b4-d2-seed20263743-full5 | 17 | 42 | 202 | 24,310 |
| L51-b3-d17-seed20266348-full5 | 29 | 65 | 421 | 4,292,145 |
| L75-b3-d25-seed20268756-full5 | 45 | 94 | 418 | 166,871,334,960 |
| L99-b3-d33-seed20271164-full5 | 61 | 125 | 409 | 6,236,646,703,759,395 |

Each lower bound exceeds the norm of any valid profile word. The profile
is consequently empty. Exact rational values, full profile definitions,
matrix checks, and certificate hashes are recorded in
`lattice-independent-audit.json`.

**Interpretation correction retained.** The earlier certificates without
the `-full5` suffix remain in the audit. Both earlier 25-digit profiles
have S=135, and the earlier 99-digit profile has S=585. The extra factor
of 5 in S requires a longer suffix than the product alone; those three
earlier profiles already violate that necessary suffix. Their lattice
certificates are sound but redundant. All five corrected profiles in the
table survive this elementary check. The independent checker explicitly
enumerates the short 5-adic projection, with the count constraint, and
records the distinction for all ten certificate files.

Reproduce without importing SymPy or either generator:

```sh
python audit_lattice_certificates.py --output lattice-independent-audit.json
```

This is an exact computational proof for each listed finite profile. It
is not a formal Lean proof and does not prove the unrestricted conjecture.
