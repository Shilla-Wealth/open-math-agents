# Independent mathematical and computational review

## Verdict

The reviewed versions of the following arguments are mathematically sound
at their stated scope:

- `../fixed_precision_and_carries.md`: simultaneous fixed-precision
  constructions and the binomial-moment carry recurrence;
- `../theory/rotation_spacing.md`: at most two good rotations, the stronger
  bound of one, and the reference to the primitivity argument;
- `../theory/sparse_branch_finiteness.md`: finiteness of the two-5 sparse
  branch, using the p-adic Subspace Theorem;
- the supporting human proof `../theory/primitive_words.md`.

None proves the original A398769 conjecture. This review is a human
mathematical review plus the independent exact computation described below.
It is **not Lean certification** of those arguments. In particular, the
Subspace-Theorem application remains separate from any Lean theorem in the
checkpoint.

No hidden effective cutoff was found in the sparse-branch proof. Its stated
ineffectivity is real: the argument gives finitely many possible exceptions
without identifying a maximal length. Combining it with a finite search,
including the existing ten-million-digit search, would not establish
emptiness.

## Fixed-precision construction

The totient is correctly computed as
`phi(3^r*7^s)=12*3^(r-1)*7^(s-1)`. It is even, so the displayed length is
odd. The selected positions are distinct and lie strictly below the length;
indeed the greatest selected position is at most `(2M-2)h`, whereas the
length is `(2M-1)h+1`. Thus the formula describes an actual finite positive
decimal integer with exactly the stated digit counts, even when that word
is too long to materialize.

The congruence follows from Euler's theorem and the invertibility of 4
modulo the odd integer `M`. The count inequalities are valid, and `9|M`
forces the digit sum to be divisible by 9. The conclusion concerns a fixed
modulus; it does not supply the digit-count-dependent exponents required
by `P*S`.

### Independent numerical verification

`review_fixed_precision.py` verifies every reported 3- and 7-adic valuation
of all four examples by a different calculation from root's `geom_mod`:

1. The repunit modulo `q` is computed as
   `(pow(10,L,9*q)-1)//9`. Division is exact before reduction, so no inverse
   of 9 modulo a power of 3 is used.
2. Writing `u=10^h-1 (mod q)`, the sparse geometric sum is evaluated through
   the identity
   `sum_{i=0}^{m-1}(1+u)^i = sum_{k=0}^{m-1} binom(m,k+1)*u^k`.
   Terms vanish modulo `p^e` once the corresponding power of `u` vanishes.
3. For each reported valuation `e`, the resulting integer is zero modulo
   `p^e` and nonzero modulo `p^(e+1)`.

The exact audit is saved in `review-fixed-precision.json`. It includes the
compact example with `317963919367935095653379773` digits. That word was
not materialized; the formulas define it and the modular evaluations prove
the reported valuations.

### Unrestricted strengthenings now incorporated by root

The construction produces primitive words. In cyclic order, the gaps
between successive 7s are `h` repeated `m-1` times and a single remaining
gap

    L-(m-1)h = h*(2M-m)+1 >= h+1.

Any rotation preserving the word would have to preserve the unique larger
gap and its endpoints. It therefore fixes an occurrence of 7 and is the
identity. Thus no nontrivial word period is possible. Fixed precision
therefore remains insufficient even if primitivity is added to the listed
necessary conditions.

There is also an explicit way to show that **every** word in this
construction, rather than just the four examples, fails the full target.
Let `R_t=(10^t-1)/9` and
`T=sum_{i=0}^{m-1}10^(hi)`. The lifting identity gives
`v_3(10^h-1)=r+2`, because `v_3(h)=r`; Euler's theorem gives
`7^s | 10^h-1`. Hence

    9M | 10^h-1,       M | R_h,       M | R_L-1.

The last fact follows from `L-1=h*(2M-1)` and the geometric-series
factorization. Consequently the modular solution used to define `m` is
explicit:

    m=(5M-3)/4   if M=3 (mod 4),
    m=(7M-3)/4   if M=1 (mod 4).

Write `a=5` or `7` accordingly, so `4m=aM-3`. The **correct full identity**
is

    N = aM + 3*(R_L-1) + 4*(T-m).

Every term `10^(hi)-1` is divisible by `10^h-1`, so `9M | T-m`.
Therefore `N=aM (mod 3M)`. Since `3` does not divide `a`, this proves
`v_3(N)=r`. Similarly the exact identity

    S = aM + 3h*(2M-1)

proves `v_3(S)=r`, because `v_3(h)=r`. The digit product has a positive
3-adic valuation equal to the number of threes. Thus `v_3(P*S)>r=v_3(N)`,
and none of the constructed words is an original counterexample.

**Correction record:** an initial informal message omitted the term
`4*(T-m)` when displaying the identity for `N`. Root identified the
omission. The corrected identity above includes it and proves that it
vanishes modulo `3M`; no false equality is used in this review.

## Carry recurrence

The binomial expansion of `10^i=(1+9)^i` gives the stated moments exactly.
Successively removing the lowest base-9 coefficient gives precisely
`C_(j+1)=(T_j+C_j)/9` when the corresponding divisibility condition holds.
An odd remaining 3-adic exponent is correctly handled by one further
modulo-3 condition. The near-miss residue 5 at index 6 is not divisible by
3, so it proves valuation exactly 12, not merely a failure of valuation 14.

The warning about unbounded moment/carry states is appropriate: none of the
recurrences alone establishes a uniform finite-state bound.

## Rotation-spacing proof

The prime-factor calculation of `gcd(9P,10^L-1)` is exact. In particular,
the exclusion of 7 uses that odd `L` cannot be divisible by the order 6 of
10 modulo 7. Gcd cancellation in the rotation identity proves that each
moved prefix is a positive multiple of `Q`; positivity is essential and
is supplied by the allowed digits.

Multiplying the three cyclic gap inequalities is valid even if more than
three good offsets exist: choose any three and use their successive cyclic
gaps. The argument concerns distinct offsets and does not silently assume
distinct rotation values. The induction for `27^L >= L^3*10^L` starts at
5 and is valid thereafter. The length-1 and length-3 cases close the small
exceptions. The two-gap argument under the stronger product hypothesis is
also valid.

This only bounds the number of good offsets; it leaves open the possibility
of a single primitive original counterexample.

## Sparse-branch finiteness proof

I checked the source theorem and its stated limitation against
[Jan-Hendrik Evertse, *The p-adic Subspace Theorem*, May 2011, Theorem 1.1
and the following remark](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf).
The standard equal-number-of-forms case applies here. The source explicitly
identifies the theorem's proof as ineffective in determining its exceptional
subspaces.

The first application uses primitive vectors `(10^L,10^j,1)` and independent
forms at all four places. At 7 the determinant is nonzero because the
coefficient of the third coordinate in `F` is `-25`. Cancellation of the
infinite, 2-adic, and 5-adic coordinate contributions leaves exactly
`|F(x)|_7`, with the claimed negative power of the height.

The plane classification is complete. When `A,C` are nonzero, `10^j|C`
bounds `j`, and the remaining equation fixes `L`. The only possible infinite
plane intersections have a fixed `j` or a fixed `L-j`. The cases with two
zero coefficients introduce no omitted infinite family.

For each residual family, the second Subspace-Theorem application has
independent two-variable forms and primitive vector `(10^t,1)`. Its norm
bound is valid with a fixed positive constant. A rational line contains at
most one such vector, so each family contributes finitely many points.
There are only finitely many planes to begin with. This proves finiteness
without proving a cutoff or identifying all points.

The theorem is established external mathematics, not a hypothesis about
A398769. Nevertheless, using it in this human proof does not create a
Lean proof or satisfy the user's exact canonical-target requirement.

## Final version refresh

After root incorporated the primitivity and uniform valuation arguments, I
re-read the updated construction, script, results, and all three theory
files. The updated proof correctly retains the term `4*(T-m)`. I also
checked that the new formal-reference headers name existing declarations
and that the saved independent compiler log reports only standard Lean
axioms for those declarations. This review did not rerun the Lean compiler;
the independent compiler run and its dependency audit are recorded in the
verification directory. `reviewed-file-hashes.json` identifies these current
approved versions.
