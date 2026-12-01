# Independent coordinating review of the all-band calculation

The coordinating agent checked the complete written argument, then
reran `verify_all_band.py` successfully on its six declared inputs.
The reviewed result is an exact identity and a strictly negative
zero-wrap sector. It does not prove that the remaining wraps cannot
cancel it, nor does it construct a smaller unit root.

## Reindexing and finite support

The substitution `A=a*p^j` is a bijection between an original source
term at p^(j+1) and a summand of
`K_p(A,b)=sum_(0<=j<=v_p(A)) C(A/p^j,b)`. It retains the offset b and
every prime power. Support of each component implies
`A(p-1)<d<A(p+1)`, which makes the reindexed sum finite.

For a child R/k, defining t by `k*A=A0-t` gives
`k*b=r+t*p`. Divisibility by k is equivalent to
`k|gcd(R,A0-t)`. The displayed strict wrap interval follows by solving
`|r+t*p|<A0-t`. Conversely every such term has a positive coefficient,
and a contributing cofactor satisfies `1<k<R`, so no forbidden child
1 or R enters the formula. Both neighboring branches remain complete.

## Why the zero-wrap sector has the stated sign

For the owning neighbor, `gcd(q*(a*p+s),q*a)=q`, because s is ±1.
Thus its only zero-wrap cofactor is q. In the opposite neighbor,
actual maximality requires every cofactor to be at least q+2. Such a
cofactor must divide `s*q+2*epsilon`. The residue of magnitude q-2
gives none; the residue of magnitude q+2 gives only q+2. Since p>q+2
and q is odd, its existence is equivalent to q+2 dividing a.

Both resulting kernel arguments have a positive even coefficient.
Summing the established offset-one identity over all powers of p gives
the triangular factor `(e+1)(e+2)/2` exactly. The closed form is strictly
negative for odd v because its positive term is zero, and for even
v>=2 because its negative coefficient is at least twice e+1.

The final identity `v_p(S)=W-B`, with B a positive integer, is therefore
valid without the previous root-square bound. The unit condition forces
`W=B` at every eligible prime, but a single such equality is realizable
at n=25440. The sign reversal at n=18258 independently shows that a
universal `W<B` cannot be substituted for the missing unit argument.

## Verification scope and boundary wording

The two H2 examples were checked with literal canonical fractions,
scalar recurrence, complete original alias bands and the new cofactor
grouping. Both have prime opposite neighbors, and their stated
coordinate cancellations involve only the first prime-power source.
The other four fixed examples exercise an opposite zero-wrap term and
higher source powers. No interval scan or new Lean result is inferred.

Under M<p² the central offset-one term is the sole nonzero contribution
at M. At the possible boundary `M=(p-1)*p+1`, an adjacent eligible
coefficient p can still occur, but it vanishes by odd support. The
argument must not silently replace this fact by a singleton-interval
claim. This wording point was sent to the author for clarification.
