# Independent mathematical and dependency audit of PrimeSquareValuation

Date: 1 December 2026. **The mathematical argument is accepted within its
stated partial scope.** This is a source review, not a claim that the
pending standalone Lean invocation has completed. Compiler acceptance and
the printed axiom reports must be established separately from its final
log and exit status.

The reviewed source is PrimeSquareValuation.lean in the isolated pinned
project, with SHA256

    31938018e3c8232e66ef209efae3e92aaf3e37e33d91302449be778d9e824055

No source was edited during this review.

## 1. Endpoint recurrence and prime-square value

The defining recurrence for E(a,1) leaves only quotient two in its
nonzero-offset branch. The other branch has offset zero and contributes
zero in the natural-coordinate kernel. Thus, for a>0,

    E(a,1)=1_(a=1)-1_(2 divides a)E(a/2,1).

This gives E(a,1) in {-1,0,1} by strictly decreasing induction. More
precisely it is (-1)^r for a=2^r and zero otherwise, but the reviewed
module needs only the recurrence and bounds, not that extra closed form.

Let p>=3 be prime. A hypothetical nonzero valuation at a proper divisor
d of p²-1 gives a strict support band a(p-1)<d<a(p+1). With quotient
k=(p²-1)/d>=2, scaling that band forces ka=p. Hence k divides both p
and p²-1, which is impossible. This proves

    v_p(D(p²-1))=0.

For p²+1, the previously checked support-vanishing theorem excludes every
proper child whose quotient is at least three. Since p is odd, quotient
two exists, and the sole retained child is (p²+1)/2. The exact identity

    (p²+1)/2=((p+1)/2)(p-1)+1

puts this child in the proved lower strip. The strip hypotheses hold:
the first parameter is positive, 1<p, and twice that parameter equals
p+1, which is at most p+1+1. Therefore

    v_p(D(p²+1))=E((p+1)/2,1).

The canonical valuation recurrence and v_p(p²)=2 now give exactly

    v_p(c(p²))=2-E((p+1)/2,1),
    1<=v_p(c(p²))<=3.

The explicit p>=3 hypothesis is necessary for this displayed endpoint
formula: substituting p=2 with natural division would give the wrong
endpoint expression. The module does not make that substitution.

This formalizes a previously reviewed written prime-square result. It
does not establish a new unrestricted cancellation theorem.

## 2. Which repeated-prime family is proved

For primes q<p, the proper divisors greater than one of p²q are exactly

    p, p², q, pq.

Their p-valuations are 1, v_p(c(p²)), 0, and 1, respectively. The last
value uses the already checked small-multiple theorem with multiplier
q<p. The reviewed divisor-set splitting proves the same enumeration
without losing or duplicating a divisor. Consequently

    v_p(D(p²q))=2+v_p(c(p²))>=3.

Here p is the larger prime and is the repeated factor. This is **not**
the failed mixed family pq² with q<p, in which the smaller prime is
repeated and both own coordinates can disappear. In particular it does
not conflict with the saved example 2657*163².

The divisor-product identity permits q=2; then p>=3 follows automatically.
For the original-root corollary the additional prime-other-neighbor
hypothesis has no examples at q=2, because both neighbors would be even
and greater than two. No unproved parity restriction is needed in the
formal theorem.

For an odd prime cube, the only nontrivial proper divisors are p and p²,
so the exact identity is

    v_p(D(p³))=1+v_p(c(p²))>=2.

## 3. Bridge to the original target

The generic prime-neighbor product obstruction uses the already checked
canonical identity

    v_p(c(n))=v_p(n)-v_p(D(n-1))-v_p(D(n+1)).

If one neighbor is the specified composite product and the other is
prime, the latter D-product has valuation zero. The nonzero former
coordinate therefore contradicts c(n)=n. Both orientations n-1=m and
n+1=m are retained in the formal disjunction.

The final corollaries consequently exclude only roots having either:

- a neighbor p²q with primes q<p and a prime other neighbor; or
- a neighbor p³ with prime p>=3 and a prime other neighbor.

These are valid partial original-target families. The code does not
assume that every non-twin root has one of these forms, does not remove
the prime-other-neighbor hypothesis, and does not conclude the canonical
unrestricted main theorem.

## 4. Dependency and source inspection

The file imports only the checked CofactorValuation and ValuationKernel
modules. Its uses of c are from the canonical OMA.S_oeis_a277439 namespace.
The proof uses the checked support theorem, lower-strip theorem,
proper-divisor-product bridge, positivity/nonzero lemmas, ordinary finite
divisor identities, and arithmetic tactics.

The reviewed source contains no use of canonical main, sorry, admit, new
axiom, unsafe declaration, or skipped kernel checking. Opening the
canonical namespace does not itself use its unproved main theorem.
Eight explicit axiom-report commands target the endpoint, square bounds,
and final obstruction theorems. Their actual compiler output remains a
separate required check; source inspection alone cannot replace it.

## 5. Verification-status boundary

At the time of this review, the coordinating agent was running the third
standalone pinned compilation after two failed syntax/elaboration
attempts. This review makes no successful-build claim for those attempts
or for the pending invocation. Once a compile exits zero with the
standard-only dependency reports, its exact source digest should be
matched to the digest above before counting the module as checked.

## Subsequent compiler verification recorded by the coordinator

After this independent mathematical review, the exact source digest above
passed `verify_lean.sh PREPARED_PROJECT PrimeSquareValuation --direct`
with exit code 0, eight standard-only axiom reports, and a nonempty
843368-byte artifact. See `../prime-square-valuation-check.log` and
`../prime_square_valuation_notes.md`. The selected run retains the
identical, individually checked prerequisites; it is not a fresh complete
build of all eight modules. The earlier failed and interrupted attempts
remain explicitly distinguished in those notes.
