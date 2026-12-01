# Final focused attack on a stronger quotient claim

## Claim investigated and outcome

Investigated the stronger statement:

> For every decimal word on `{3,5,7,9}`, if its product `P` divides its
> value `N` and `9` divides its sum `S`, then `3` does not divide `N/P`.

**For the intended nonempty-word claim, no proof or counterexample was obtained.**
Taken literally with the empty word included, the claim is false: its value
is0, product is1, sum is0, and quotient is0. This domain issue is irrelevant
to the original positive odd target. All substantive discussion below concerns
nonempty words. The completed earlier tests
support this statement only on their explicitly bounded domains. I did not
run another large search or infer the claim from the data. The exact checks
below clarify why two tempting algebraic routes do not currently settle it.

The proposed claim includes even lengths and the 5/7-only branch; it is
stronger than what is needed for the original odd-length mixed branch.
That additional scope should not be silently assumed to be harmless.

## Modulo-20 character cannot separate the quotient's 3-part

For a multi-digit word containing no 5, the digit product belongs to the
multiplicative subgroup

    G={1,3,7,9} in (Z/20Z)^*.

The value belongs to `{13,17,19}` modulo 20, because the last two digits
are odd and the final digit is 3,7,or9. Thus, if `P|N`, the quotient must
lie in the other coset

    H={11,13,17,19}.

However multiplication by 3 permutes both `G` and `H`. In particular 11
and 33 have the same character, although only the latter is divisible by
3. The character condition therefore cannot distinguish the wanted cases.
This is a limitation of this proposed invariant, not a claim that all
possible uses of congruences modulo20 are exhausted.

## Division by3 does not give a closed descent

In decimal long division by3, an incoming remainder `r=0,1,2` and input
digit `d` produce the quotient digit `floor((10r+d)/3)`. For allowed input
digits all quotient digits are nonzero; this follows because `d>=3` and
`10r+d<=29`. But the quotient digits can be1,2,4,6,or8, so the alphabet is
not preserved.

The natural attempt to induct over all product-divisible, sum-9 words
already leaves that class for the known example:

    N=357937935933375,
    P=22785532875, S=81,
    N/3=119312645311125,
    P(N/3)=194400,
    (N/3) mod P(N/3)=91125.

This example's original quotient is not divisible by3. It consequently
**does not refute** a hypothetical closure theorem assuming that extra
condition. It shows that such a theorem would need a further argument;
it is not a consequence of the ordinary division transducer. No valid
product-preserving descent was found.

The complete 12-transition table is recorded in
`quotient-invariant-checks.json`.

## A stronger exact restriction in the 5/7-only subbranch

The sum-9 hypothesis gives an additional, rigorously derived congruence.
For a word containing only 5 and7, product divisibility permits at most
two5s. No zero-5 or one-5 word has both product divisibility and sum
congruent to0 modulo9. Here the zero-5 assertion for even lengths follows
from

    v_7(7 R_L)=1                  if6 does not divide L,
    v_7(7 R_L)=2+v_7(L/6)         if6 divides L,

which is smaller than L for L>=2; the single-digit case has sum7.
The one-5 case has its unique5 at the end and value `7R_L-2`, nonzero
modulo7 if any7 occurs; the single-digit case has sum5.

With two5s, let j be the position of the nonfinal5, measured from the
units position. Then

    9N=7*10^L-18*10^j-25,
    P=25*7^(L-2), S=7L-4,
    j=3 (mod6), 0<j<L.

The sum-9 condition gives `L=7 (mod9)`. In particular L>=7, so
product divisibility forces the displayed expression to vanish modulo49.
The order of10 modulo49 is42, with `10^6=8 (mod49)`. Checking the seven
possible residues j=3,9,...,39 gives exactly:

| Length class | Forced other-5 position | Minimum possible length |
|---|---|---:|
| `L=7 (mod18)` | `j=39 (mod42)` |43|
| `L=16 (mod18)` | `j=27 (mod42)` |34|

These are unrestricted **necessary congruences**, not an exclusion of the
subbranch. They leave infinitely many parameter pairs before the
higher-adic requirements are imposed. In this subbranch, `P` is coprime
to9, so `P|N` and `9|S` would actually imply `9|(N/P)`. Thus proving the
proposed stronger claim requires ruling out this entire subbranch too.

The modulo49 calculation is independently reproduced by
`quotient_invariant_checks.py`; it is a finite residue computation within
a general mathematical derivation, not a decimal-length search.
