# Independent source audit of DivisorClosure.lean

1 December 2026. **The mathematical argument and stated partial scopes
are accepted at source level. The coordinating agent subsequently
verified compiler acceptance, as recorded below.** No
duplicate compilation was launched by this reviewer, and neither the
Lean source nor the verifier was edited.

The repository and staged pinned-project copies matched at review time,
with SHA256

    f6b66a5a6ee78bd762698911ed719c71d684d4bea7c377f65589f6555a252192

## Canonical definitions and hypotheses

The sole direct import is `OMAResearch.A277439.PrimeSquareValuation`.
Its checked prerequisites ultimately import `OMAStatements.S_oeis_a277439`.
The opened namespace therefore supplies the original guarded rational
definition of c; this file does not redefine or shadow it. The imported
properDivisorProduct is the product over Nat.properDivisors, which
includes the divisor 1 where appropriate. This agrees with the written
D because the canonical c(1)=1, from its two empty defining products.
All factors to which product valuations are applied are proved nonzero
using their positive indices and the checked c_ne_zero theorem.

The definition `Neighbor p h m` is exactly

    m+1=p*h or m=p*h+1.

The witnessing prime satisfies the explicit hypothesis `3<=p`; this
formal module does not claim the p=2 extension of the written support
argument. In every strict-negative theorem, `2<=h` remains present.
It makes p*h a composite neighbor and forces the top index m>2. Thus
the previously noted missing-composite-neighbor failure M=4,p=5 cannot
satisfy these hypotheses.

## The seven theorem scopes

1. **valuation_divisor_of_large_prime_neighbor_zero.** If k>=2,
   k*d=m, Neighbor p h m, and m+1<=p^2, then v_p(c(d))=0. When
   m+1=p*h=p^2, it correctly uses the checked p^2-1 divisor lemma.
   Otherwise the natural-number inequalities imply p*h+1<=p^2,
   allowing not_support_child_of_multiple. The other Neighbor branch
   already gives the stronger p*h+2<=p^2. The explicit `(h:=h)`,
   `(d:=d)`, `(q:=k)` arguments preserve these intended parameters.
   The included upper boundary is m=p^2-1, not m=p^2+1.

2. **valuation_properDivisorProduct_of_large_prime_neighbor_zero.**
   Every proper divisor has quotient m/d>=2 and reconstructs m by
   multiplication. Applying theorem 1 term by term gives v_p(D(m))=0.
   The possible divisor 1 is legitimate and contributes zero.

3. **valuation_fullDivisorProduct_of_large_prime_neighbor.** For
   m>0 the full divisor set is the proper-divisor set with m inserted.
   Thus the full product's p-valuation is exactly v_p(c(m)). The explicit
   positivity of m justifies the divisor-set identity. No negativity
   or composite-neighbor hypothesis is asserted at this stage.

4. **valuation_fullDivisorProduct_large_prime_negative.** Adding h>=2
   lets the checked large_prime_negative_of_three_le theorem make the
   retained top coordinate strictly negative. This is a genuine
   composite-neighbor conclusion, not an inference from mere p-divisibility.

5. **valuation_prime_power_product_succ.** For any prime base q,
   natural j, and valuation prime p, the identity is

       v_p(D(q^(j+1)))=v_p(c(q^j))+v_p(D(q^j)).

   The proper divisors of q^k are q^i for 0<=i<k. Their inclusion of
   q^0=1 is harmless. At j=0 both sides are zero, so no exponent
   boundary is omitted. This identity does not require the other
   support or size hypotheses.

6. **valuation_prime_power_product_large_prime_negative.** The proper
   earlier-power product vanishes in the p-coordinate by theorem 2;
   theorem 5 leaves the strictly negative top coordinate. The base q
   may equal 2. The witnessing p remains at least 3. No primitive-order
   assumption or unsupported lower bound on p relative to q^(j-1)
   has been inserted. At j=0 its Neighbor and h>=2 hypotheses are
   inconsistent, so the negative statement is correctly vacuous there.

7. **prime_power_neighbor_large_prime_obstruction.** This uses theorem
   6 to obtain a nonzero coordinate for D(q^(j+1)), then applies the
   checked canonical prime_neighbor_product_obstruction. It requires
   n>2 and a prime other neighbor, and keeps both orientations of
   q^(j+1). It does not assert that every non-twin root has such a
   witness or remove the prime-other-neighbor hypothesis.

## Dependency and verification boundary

The dependency structure is: theorem 1 uses the checked support and
prime-square boundary results; 2 uses 1; 3 uses 2; 4 uses 3 and the
checked large-prime negativity theorem. Theorem 5 is a finite divisor
identity. Theorem 6 uses 2,5 and large-prime negativity; 7 uses 6 and
the checked original-recurrence bridge.

Source inspection found no canonical main invocation, sorry, admit, new
axiom, unsafe declaration, or skipped kernel checking. The file contains
seven explicit axiom-report commands. Importing the canonical target,
which contains an unproved main, does not itself make these results
depend on that main.

At review time the coordinating agent's repaired selected-module pinned
compile was running. The earlier failed implicit-parameter elaboration
and any propagated error-recovery sorryAx reports are not a successful
verification of this source. Acceptance as a checked module still
requires a successful final compiler exit, seven standard-only axiom
reports, a matching source digest, and the intended compiled artifact.
That source review made no pending-build success claim.

### Subsequent build record from the coordinating agent

The repaired selected-module invocation then completed with exit code 0,
293.809 seconds elapsed, and a 196416-byte compiled artifact. Its seven
printed axiom sets are exactly propext, Classical.choice, and Quot.sound.
The staged and repository source digests match the reviewed digest above.
The coordinating agent separately checked all seven reports and the
nonempty artifact, and saved the full transcript as
`../divisor-closure-check.log`. See `../divisor_closure_notes.md` for the
failed first attempt and the exact reproduction command. No complete
whole-nine-module rebuild or unrestricted original theorem is claimed.
