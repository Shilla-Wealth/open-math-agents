# Independent review of the exceptional square source theorem

Date: 1 December 2026. Reviewed
`../exceptional_square_continuation/README.md`, section 2, independently
of its computational implementation. **The stated identity and cutoff
are correct with the guard `r=3 (mod 4)`.** This is a written review,
not a new Lean check or a proof of the full exceptional family.

## Scope and dependencies

For natural `r=3 (mod 4)`, `t=2^r>=8`,
`n=9t^2-6t+2`, and `w=3t/2-1`, the reviewed statement is exactly

\[
F_{2t}(n)=\tau(w)-1\ge1,
\qquad F_{2^j}(n)=0\quad(j\ge r+2).
\]

It uses the existing source-modulus alias formula and support bounds.
It does not require `3t-1` to be prime. A positive highest source does
not imply positivity or nonvanishing of the complete 2-coordinate.
The remaining lower-source sum is correctly retained in the author note.

## Alias and gcd checks

At `Q=2t`, set `A=9t/2-3`. The two differences excluding all aliases
outside `A-2,...,A+2` are exactly `3t/2+8` and `3t/2-2`, positive
already at `t=8`. Since `A` is odd, the outer aliases are odd and their
offsets have magnitude at least `4t-2`, greater than the odd support
bound `(A+1)/2=9t/4-1`.

For the central term, `gcd(A,1)=1` and `gcd(A,3)=3` leave exactly
`-C(w,1)=tau(w)-1`. Here `w` is odd and at least 11.

For the lower adjacent term, the integer combinations giving 25 and
43 are correct. The 25 case uses the full congruence guard:
`r=3 (mod 4)` gives `t=3 (mod 5)`, hence `5` does not divide `2t+1`.
For the 43 case, `43|(2t+3)` would imply `t=20 (mod 43)`, while every
power of two has fourteenth power one and `20^14=36 (mod 43)`.
Thus both gcds equal one.

For the upper adjacent term, the integer combinations are `-1` and
`-19`. The potential residue is correctly `t=11 (mod 19)`. Its ninth
power is one, whereas `t^9=(2^9)^r=-1 (mod 19)` for odd `r`.
Thus both adjacent coefficients vanish. This step needs odd `r`; the
previous factor-5 exclusion needs the stronger `3 (mod 4)` guard.

## Cutoff checks

At `Q=4t`, the claimed exclusion differences are exactly
`15t/4+5` and `15t/4-2`. Thus only `a0=9t/4-2` and `a0+1` need be
considered. The latter is odd and has offset magnitude `2t-2`, larger
than `a0/2=9t/8-1`.

The exceptional value `r=3` really must be separated: `(a0,b)=(16,18)`
is outside strict support, while `a0/2=8` is even. At every subsequent
allowed parameter `r>=7`, `u=9t/8-1` is odd and

\[
h(a0)=h(2u)\le(3u-1)/2=27t/16-2<2t+2.
\]

For `8t<=Q<=t^2`, divisibility `Q|t^2` follows because both are powers
of two. The remainder is exactly `Q-6t+2`; its two distances to adjacent
multiples are at least `2t+2`. The bound

\[
\frac{n-1}{Q-1}<\frac{9t}{8}
\]

is valid: at the smallest denominator `Q=8t`, cross multiplication
reduces it to `39t>8`. Thus the required strict support cannot occur.

For `t^2<Q<=n`, the complete power-of-two list is
`2t^2,4t^2,8t^2`: indeed `8t^2<n<9t^2` for `t>=8`. At each source
the smaller remainder distance is `t^2-6t+2>=18`, while any eligible
alias would have `a<5`. Finally, integer `Q>n` gives
`a(Q-1)>=Q-1>=n` for every `a>=1`, excluding the strict band.
No omitted source or boundary term remains.

## Independent arithmetic audit

`review_exceptional_arithmetic.py` checks the four modular residues,
the four exact boundary-difference identities, and all stated remainder
bounds using integer arithmetic at the six declared parameters
`r=3,7,11,15,19,43`. It imports no author code and does not evaluate
the enormous original dependency graph at `r=43`.

Those checks audit arithmetic and endpoints. The uniform conclusion
rests on the all-parameter inequalities above. The separate `r=1`
calculation in the author note is not needed by section 2 and is not
being silently folded into its `t>=8` proof.
