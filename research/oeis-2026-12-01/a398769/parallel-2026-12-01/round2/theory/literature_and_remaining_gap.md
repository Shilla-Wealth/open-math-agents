# Round 2: what the logarithmic estimates settle, and what remains

## Primary results actually used

Yann Bugeaud, *On the digital representation of integers with bounded prime
factors*, Osaka Journal of Mathematics 55 (2018), 315–324:

https://www.i-repository.net/contents/osakacu/sugaku/00306126-55-2-315.pdf

Theorem 2.3 supplies an explicit rational p-adic logarithmic-form estimate,
attributed there to Yu. Its specialization, with every constant and every
hypothesis checked, proves the length cutoff in
`fixed_edge_single_nine.md`. This is the primary reusable tool found in
this round: it turns a fixed-position infinite family into one exact
congruence calculation.

The same paper's Theorem 1.1 gives an ineffective S-part estimate for a
fixed number of nonzero base-b digits. Theorem 1.2 gives an effective
estimate of the form N^(1-c), with a small positive c, for three nonzero
digits. Its Problem 4.2 asks for a much stronger explicit exponent in a
particular binary three-term family. These are distinctions between
different quantitative conclusions, not evidence that A398769 is
equivalent to that problem or that the problem is still open in 2026.

Kwok Chi Chim, *Lower bounds for linear forms in two p-adic logarithms*,
Journal of Number Theory 266 (2025), 295–349, Theorem 2.1:

https://tugraz.elsevierpure.com/ws/portalfiles/portal/92346766/1-s2.0-S0022314X24001793-main.pdf

Theorem 2.1 applies to algebraic numbers, which is useful after factoring
the polynomial obtained when a position is tied to the length. The root
agent uses it for a sole central 9. I independently checked its local
field parameters, height bounds, multiplicative independence, numerical
constant enlargement, and modular root certificate. That argument is
recorded separately by the root agent and is not incorporated here as
an unverified premise.

## Why the fixed-edge result does not prove the entire single-9 case

For a length-m number of 3s with one 9 in units-indexed position j,

    F=3N=10^m+18*10^j-1,
    P|N implies v_3(F)>=m+2.

With j fixed, the p-adic logarithmic form has fixed rational coefficient
18*10^j-1; with m-j fixed, it has fixed coefficient 10^(m-j)+18.
Yu's theorem then bounds v_3(F) by a constant times log m, and a
congruence can eliminate the resulting finite interval. If j and m-j
both vary, the coefficient height grows with the nearer edge distance.
The established estimate is only

    v_3(F) < 6*10^12*h*(log(max(m,3))+60),
    h=1+min(j,m-1-j).

For h proportional to m, the right side is much larger than the required
m+2. Replacing the fixed K by a quantity comparable to m in the proved
cutoff m<10^15*(K+1)^2 gives a true but useless inequality. This is the
precise gap in any attempt to let the verified edge width tend to
infinity without new reasoning.

The general three-term S-part theorem cited above cannot be substituted
without checking its exponent. Here F is of size 10^m and the required
3-part is about 3^m, so an effective S-part estimate would need an exponent
strictly below log(3)/log(10), approximately 0.4771, to give a direct
contradiction. A generic exponent 1-c with a very small c does not do so.
There is a further formal issue: F has a signed constant and a coefficient
18, so a positive-digit theorem does not apply verbatim in base 10.

## The exact remaining no-7 proposition

For any odd length m and any word A with decimal digits in {1,3}, write
d for its number of 3s. The original no-7 branch asks to prove

    3^(m+d)*(m+2d) does not divide A.

Equivalently, for N=3A (whose digits are in {3,9}), the digit product
times the digit sum does not divide N. The stronger proposed statement
that no multi-digit such N has P|N remains unproved. The present result
settles a family with d=1 and a bounded edge distance, rather than this
quantifier over all d and all positions.

An arbitrary-length theorem would still have to control the valuation
when the number of exceptional digits or the number of runs grows with
m. The original checkpoint already contains exact counterexamples to
the shortcut v_3(N)<=v_3(S), as well as arbitrarily high fixed-precision
obstructions; neither shortcut is being reused here.

## A failed carry-potential route

One natural proposal is to make repeated division by 3 decrease an
additive digit potential W, with W(1)=1, W(3)=2, and positive weights
for all nonzero decimal digits. Such a universal one-unit decrease would
bound the number of allowed divisions by the starting weighted length.
It cannot hold: 111/3=37, whereas

    W(111)=3,
    W(37)=2+W(7)>=3.

Thus W(111/3)<=W(111)-1 is impossible with those weights. This only
refutes the specified additive potential; it does not refute a stateful
carry invariant, a nonadditive potential, or a different proof.

The canonical Lean target has not been changed. No result in this
directory is presented as a complete solution of it.
