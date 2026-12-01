# Independent review of round-five constructions and the failed valuation budget

## Verdict and scope

The terminal-quotient language argument and both concatenation constructions
pass independent mathematical review. The accompanying saved instances pass
`audit_round5.py`, which imports none of the generating programs. These are
unrestricted **human proofs about auxiliary constructions and proof methods**.
They have not been formalized in Lean and do not settle A398769.

The proposed combined valuation inequality is false. Its finite refutation,
including the distinction from the original conjecture, is proved in
`CombinedBudgetCounterexample.lean`. The portable formal audit checks all eight
public declarations, their axiom dependencies, the pinned Lean/mathlib versions,
and the unchanged canonical statement. The only reported axioms are the usual
`propext`, `Classical.choice`, and `Quot.sound`.

The exact reviewed source hashes and all finite audit results are in
`round5-independent-audit.json`. The canonical file's verified SHA256 remains
`54c1921a4b2ef85893ea2779816cb83c4a0b9107ed1cb8406e1df34141be51d0`.

## 1. The simultaneous 3/7 budget fails under its full proposed hypotheses

Write the digit counts as \((a,b,c,d)=(\#3,\#5,\#7,\#9)\), the sum as
\(S=3a+5b+7c+9d\), and the product as \(P=3^{a+2d}5^b7^c\). The proposed
inequality was

\[
6v_3(N)+9c\le S+6b+3,
\]

conditioned on oddness, the restricted alphabet, \(9\mid S\), the full
5- and 7-primary divisibility conditions

\[
5^{b+v_5(S)}\mid N,\qquad 7^{c+v_7(S)}\mid N,
\]

and the established budget \(b+v_5(S)\le8\). Computation found

\[
N=933993337373333333397
  =3^{13}7^3\cdot1707942898273.
\]

The final factor is coprime to 21, so these two valuations are exact. Its 21
digits have counts \((14,0,3,4)\), sum 99, and product 10763703445887. Thus all
the proposed hypotheses hold, but the inequality reads \(105\le102\).
The word is also primitive; that extra structural restriction cannot rescue
this particular proposed inequality.

This is not an original counterexample:

\[
N\bmod P=9279544976541,\qquad
N\bmod(PS)=838084710309840.
\]

Indeed the required 3-adic exponent in \(PS\) is 24, whereas the actual exponent
is 13. The Lean file proves both failures of divisibility as well as the
explicit negation of the auxiliary universal statement. No theorem from the
canonical statement file is used.

### What the false inequality would have achieved

For a genuine counterexample containing a 3 or 9, one has \(v_3(S)\ge2\).
Combining the false candidate inequality with the original divisibility would
have given

\[
3(a+d)+2c+6v_3(S)\le11b+3,
\qquad 3(a+d)+2c\le11b-9.
\]

This explains why the candidate was worth testing. Exact count bookkeeping,
also independently reproduced, would reduce this mixed 3/9 branch to 313 count
profiles, 197 above length 24, with maximum length 43 after the full forced
five-adic suffix is imposed. The maxima by \(b=0,\ldots,8\) would be
`none, none, 7, 11, 19, 25, 31, 35, 43`.

**These are discarded conditional consequences of a false premise, not bounds
on the original problem.** They are preserved to document exactly where this
approach failed. The bookkeeping also says nothing about the pure 5/7 branch.

## 2. Terminal quotients: all finite patterns and all admissible endpoints

The reviewed note is `../theory/quotient_language.md`. Its domain is precisely

\[
\mathcal Q_*=
\{A/3^{v_3(A)}: A\text{ is an odd-length word over }\{1,3\},\ |A|\ge3\}.
\]

Every quotient is a 3-adic unit and has residue in
\(D=\{11,13,17,19\}\pmod{20}\). The proof does not assert that every integer
in \(D\) is such a quotient.

### Suffix coverage and exact terminal valuation

The crucial group calculation is correct. For \(k\ge4\), the order of 3 modulo
\(10^k\) is \(2^{k-2}5^{k-1}\). Consequently its generated subgroup is exactly
the inverse image of \(\{1,3,9,27\}\pmod{80}\). Four distinct cosets represented
by the 1/3 words 1131, 1133, 1113 and 1111 cover \(D\pmod{80}\).
This four-coset argument is necessary: powers of 3 alone form a subgroup of
index eight in all decimal units and would not give the asserted coverage.

After choosing a source suffix \(s\) and exponent \(r\) with
\(3^r u\equiv s\pmod{10^k}\), the source
\(A_L=10^kR_L+s\) can be given **exactly** valuation \(r\). The map
\(L\mapsto R_L\pmod{3^r}\) is bijective because
\(v_3(R_{L+T}-R_L)=v_3(T)\). At the next precision, increasing \(L\) by
\(3^r\) advances the normalized residue by one modulo 3. Two of the three
lifts therefore have exact valuation \(r\). A further increment of
\(3^{r+1}\) preserves exactness and flips source-length parity. Repeated
increments allow arbitrarily long odd sources.

This checks the terminal-quotient requirement, not merely divisibility by some
power of 3. Short suffix widths reduce from width four; admissible low digits
are 1, 3, 7 and 9. The independent auditor evaluates repunits through binary
affine-map composition, rather than the generator's division of a modular
power by nine.

### Universal blocks, including removal of padding and circular wrapping

For \(L=3^r\), \(M=3^{r+2}\), and \(q_r=(10^L-1)/M\), the source is \(R_L\)
and its removed valuation is exactly \(r\). The decimal remainder cycle of
\(1/M\) visits each of the \(L\) residues congruent to 1 modulo 9 once.

For a prescribed length-\(k\) block, the acceptable remainders form a half-open
interval of length \(M/10^k\). In the grid \(1+9i\), this interval contains at
least \(\lfloor L/10^k\rfloor\) points. The first and last intervals do not
lose an extra grid point: all admissible points already lie in \([0,M)\).
Thus the bound includes blocks beginning with zeros and the all-nine block.

If the padded period begins with \(h\) zeros, then \(h\le r+2\). Removing those
zeros and rejecting wraparound substrings removes at most \(h+k-1\) starting
positions in total. For \(r=3k+3\), the proved growth inequality gives at least
\(r+k+2\) occurrences of every block before deletion, so at least one remains
in the canonical decimal expansion. The stated induction for that growth
inequality is valid.

The independent auditor reconstructs the periods by long division in base
\(10^9\), rather than the generator's one-digit recurrence. The canonical
decimal hashes and all block counts agree for widths 1, 2 and 3: one quotient
in each case contains all 10, 100 or 1000 blocks. Those finite records audit
the formulas; the remainder-grid and deletion arguments prove the arbitrary
window-size assertion.

### Simultaneous leading and trailing blocks

The suffix congruence permits \(r\) to range through an infinite arithmetic
progression. Since \(\log_{10}3\) is irrational, the fractional parts of
\(-(r+2)\log_{10}3\) along that progression are dense. Any prescribed leading
block with nonzero first digit has a nonempty open mantissa interval. Once an
exponent lands strictly inside it, the arbitrarily long exact-valuation
sources make the error term

\[
\frac{9s-10^k}{10^{L+k}}
\]

small enough to retain that leading block. The source can also be chosen long
enough that the prescribed endpoints do not overlap. Thus no finite-precision
endpoint obstruction beyond the stated suffix condition is available for the
unrestricted terminal-quotient language.

This does not rule out an endpoint argument conditioned on sufficient removed
valuation relative to source cost. That extra condition is the unresolved
part of the original problem.

## 3. Compression preserves a precise deficit only under a growing-prefix condition

For a 1/3 source of length \(m\), with \(d\) threes and digit sum \(W=m+2d\),
the original divisibility for \(N=3A\) is exactly
\(3^{m+d}W\mid A\). Therefore a necessary condition is

\[
\Delta(A)=m+d+v_3(W)-v_3(A)\le0.
\]

The rewrite `u111v` to `u3v`, with suffix length \(\ell\), has exact difference
\(18(55u+6)10^\ell\). It preserves \(W\), lowers \(m+d\) by one, and preserves
length parity. If \(r=v_3(A)\), it does not increase \(\Delta\) precisely when
\(v_3(A')\ge r-1\), equivalently when the difference has valuation at least
\(r-1\). For \(r\ge3\), this requires
\(55u+6\equiv0\pmod{3^{r-3}}\). The equivalence follows simply by subtracting
two integers divisible by \(3^{r-1}\); no equality-of-valuations exception
has been overlooked.

The diagnostic `313111111111111131111` has \(r=12\) and \(\Delta=15\). All
thirteen possible single compressions have deficit at least 19. The auditor
checks each exact difference and valuation. This defeats the unconditional
rewrite rule, while leaving open a rule whose hypotheses already include
\(\Delta\le0\).

## 4. Both two-run concatenation families have unbounded valuation gain

The notes `../computation/concatenation_lifts.md` and
`../computation/dual_concatenation_lifts.md` use elementary three-choice lifts.
For a unit coefficient congruent to 1 modulo 9, the identity
\(v_3(10^h-1)=2+v_3(h)\) makes the next three exponent lifts differ by three
distinct residues at the next precision. Exactly one has increased valuation;
choosing either other lift makes the intended valuation exact. Choosing even
representatives and then imposing a multiple-of-35 condition is legitimate:
the proposed shift is a period at the higher precision and is invertible
modulo 35. The exponent remains positive and even.

The first family gives

\[
N=334\cdot10^n-1=\texttt{333}\underbrace{\texttt{99...9}}_{n},
\quad v_3(N)=r+1,\quad v_3(S(N))=4
\]

for every \(r\ge4\), with \(n\equiv0\pmod{70}\). Its normalized source is
`111` followed by \(n\) threes, so the number of normalized ones stays three.
The identity
\(N=(10^{n+1}-1)+324\cdot10^n\) forces \(v_3(n+1)=2\).
Both original concatenated blocks have valuation two, yet their concatenation
has arbitrarily high valuation.

The dual family gives

\[
A=(2998\cdot10^n-1)/9
 =\texttt{333}\underbrace{\texttt{11...1}}_{n},
\quad v_3(A)=r,\quad v_3(s(A))=5
\]

for every \(r\ge6\), again with \(n\equiv0\pmod{70}\). Here the number of
normalized threes stays three. The exact identities
\(10^9-2998=3^7\cdot457246\) and \(2998-1=3^4\cdot37\) force
\(v_3(n+9)=5\) and \(v_3(n)=2\), respectively. Both normalized blocks have
valuation two. Multiplying by three gives the original word `999` followed
by \(n\) threes.

The fixed digit counts and two runs do not bound
\(v_3(A)-v_3(s(A))\): it equals \(r-3\) in the first family and \(r-5\) in
the second. Both families meet the full 5/7-primary conditions of the original
divisibility, because neither contains a five or seven and their sums are
coprime to 35.

Their digit products nevertheless require exponents \(2n+3\) and \(n+6\),
respectively, far larger than \(r+1\). Every word in both families is therefore
proved to fail even \(P\mid N\). The construction does not challenge a bound
that uses total source length or both digit counts quantitatively.

The independent exact audit checks all 77 first-family records and 79 lift
steps, all 75 dual-family records and 81 lift steps, and materializes the first
3503-digit word as an additional direct check. Arbitrary \(r\) follows from
the reviewed induction, not from these finite ranges.

## Remaining mathematical gap

No general descent preserving the necessary source deficit has emerged.
Unrestricted terminal quotients permit every finite interior block and every
admissible finite pair of endpoints. Concatenation can gain arbitrarily much
valuation with fixed block valuations and fixed minority digit count. The
attempted simultaneous valuation budget fails even under the full 5/7-primary
conditions.

These findings identify concrete information that a successful argument must
retain: the correlation between the complete source word, its digit-product
cost, the digit sum's own valuation, and the simultaneous required prime
divisibilities. They do not imply that no such argument exists. The original
canonical conjecture remains unresolved in this checkpoint.
