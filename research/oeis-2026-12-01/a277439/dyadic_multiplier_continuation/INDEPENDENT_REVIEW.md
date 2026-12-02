# Independent review of the dyadic extremal-ray multiplier theorem

2 December 2026. Reviewed against the checkpoint
`4d682d3015c7e42fa24f31bddf5eb239ef30a5ec` and the earlier centered-kernel,
support-endpoint, and three-alias arguments. This is an independent written
mathematical review, not a Lean compilation or a solution of A277439.

## Verdict

The ray identity, the complete multiplier formula (including its exceptional
boundary), and the stated valuation and half-slope guards are correct.
The result classifies one entire family of coordinates, including zero
coordinates; it does not establish the unrestricted noncancellation claim.

## Points checked explicitly

1. For odd `d`, every divisor of `gcd(2^s*d,(2^s-1)*d +/- 1)` is a
   power of two. The odd part of `d` cannot divide either shifted offset.
   At quotients `2^i`, `i>=2`, the saved support comparison has the strict
   positive excess `(2^(i-1)-1)*d+2^(i-1)-1`. There is therefore no omitted
   quotient-four contribution in the *ray* calculation. Quotient two has
   precisely one eligible child, and it is at the support endpoint exactly
   for `d=3^j`. For even `d`, both gcds are one and the noncentral coefficient
   vanishes. These facts prove the stated ray formula.

2. In the *root* calculation at `L=2u`, quotient four is different and must
   be kept. For `epsilon=-sigma` its child offset reaches the endpoint
   exactly for `u=3^j`, with contribution `-R_s(u)`. For
   `epsilon=sigma` it is outside the support. Quotient four always divides
   the relevant pair, because `u` and `2^s-1` are odd. Quotients at least
   eight are outside support by the strict excess in the note. This also
   covers `s=1`, when the quotient-four child has odd coefficient `u`.

3. At the auxiliary boundary `L=1`, the inward offset is `2^s-2`.
   Its coefficient vanishes for `s>=2`: it is a nonzero even offset in
   a power-of-two coefficient, so both gcds are one. At `s=1` the offset
   is zero and the coefficient is one. Thus the boundary correction `J`
   is necessary and has the sign given in the saved formula.

4. For `v_2(L)>=2`, the opposite gcd has valuation exactly one at two,
   and has no odd prime factor. Its sole quotient is two; hence
   `F_t=H_s(u)-F_(t-1)` exactly. Solving this recurrence yields the stated
   odd/even formulas, including all-dyadic multipliers.

5. The strict-band isolation threshold is
   `p >= A+|B+1|`. Because `A` is even and `0<|B|<A`, it implies `p>A`,
   `n<p^2`, and `p` does not divide `n`. There are no higher-power sources.
   Under the weaker `p>A` bound, the two adjacent odd-coefficient kernels
   have sign `(-1)^(B+1)` or vanish. The two reinforcement cases in the
   saved note agree with this sign and the relation `C(A,B)=-F_t`.

6. For the half-slope case, the adjacent lower coefficient has offset
   magnitude at least `L`, larger than its support endpoint `L-1`.
   The upper one has magnitude at least `L`, and its endpoint is at most
   `L`. Equality in all inequalities requires `p=A+1` and `B=L+1`.
   Then `A+1=p` is prime and its actual support endpoint is one, which is
   less than `L>1`. Thus this apparent equality case also vanishes.

The subsequent generalization in `GENERAL_DYADIC_MULTIPLIERS.md` gives
an alternative derivation of the multiplier recurrence, without assuming
the primitive offset is extremal.
