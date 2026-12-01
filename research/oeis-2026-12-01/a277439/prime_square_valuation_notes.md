# Prime-square valuation and repeated-largest-prime obstructions

Date: 1 December 2026. **Partial canonical results; A277439 remains unsolved.**

## Exact statements

`PrimeSquareValuation.lean` imports `CofactorValuation` and `ValuationKernel`.
Every occurrence of `c` is the canonical `OMA.S_oeis_a277439.c` from
`statements/oeis-a277439.lean`. No definition of the sequence is replaced.
As in the cofactor module, `properDivisorProduct m` agrees with D(m),
because the included proper divisor 1 contributes c(1)=1.

For an odd prime p the module proves

    v_p(c(p^2)) = 2 - E((p+1)/2,1),
    1 <= v_p(c(p^2)) <= 3.

It proves the endpoint recurrence

    E(a,1) = indicator(a=1) - indicator(2 divides a) E(a/2,1)

and bounds -1<=E(a,1)<=1 for a>0. This does not claim that every
endpoint closed form from the written notes has been separately formalized.

For primes q<p it then proves

    v_p(D(p^2*q)) = 2 + v_p(c(p^2)) >= 3,

and for an odd prime p,

    v_p(D(p^3)) = 1 + v_p(c(p^2)) >= 2.

Therefore if n>2 has one neighbor equal to p^2*q, q<p prime, or to p^3,
and the other neighbor is prime, then c(n)!=n. Both orientations of the
neighboring pair are included. The prime-square formula and prime-cube
family were previously reviewed written results; this pass formalizes
them. The repeated-largest-prime formula was already reviewed in the
cofactor continuation and is now formalized too.

The repeated prime is the larger p. These theorems make no claim about
the different family p*q^2 with q<p, where previous exact cancellations
occur. Nor do they prove that the opposite neighbor is prime for infinitely
many parameters. The original unrestricted cancellation problem remains.

## Canonical proof structure

The support bounds imply that every child of D(p^2-1) has zero p-valuation.
If a child d with quotient k contributed, scaling its strict strip would
force k*a=p. Primality forces k=p, contradicting p not dividing p^2-1.

For D(p^2+1), the support-vanishing theorem from `CofactorValuation`
excludes every quotient k>=3. Its sole possible contribution is
c((p^2+1)/2), whose exact lower-strip value is E((p+1)/2,1). The canonical
valuation recurrence supplies the source 2 at p^2 and hence the displayed
prime-square identity. Strong induction on the endpoint recurrence gives
the bound needed for strict positivity.

The proper divisors of p^2*q split into all divisors of p^2 and q times
its proper divisors. Their p-coordinates are respectively
0,1,v_p(c(p^2)) and 0,1, giving 2+v_p(c(p^2)). The last 1 comes from
c(p*q) with 0<q<p. For p^3 the proper divisors are 1,p,p^2, giving the
second formula. The canonical neighboring-product bridge then excludes
an original equality when the other neighbor is prime and contributes
D=1. These steps assume no version of the unproved canonical `main`.

The independent source review is
[`global_operator_second_track/PRIMESQUARE_REVIEW.md`](global_operator_second_track/PRIMESQUARE_REVIEW.md).
It accepts the all-parameter arguments and their explicitly partial scope.

## Reproduction

Use the pinned environment from the main research README: Lean 4.33.1,
Mathlib 0df444a360eaa60ab8c11dca51a86af692955474, and Formal Conjectures
9097e2f90e66d2f6244209cb1c07f7120d17ec53. The source SHA256 is

    31938018e3c8232e66ef209efae3e92aaf3e37e33d91302449be778d9e824055

At this module's checkpoint, the default `verify_lean.sh` invocation built
the eight then-delivered modules in order; the current script also includes
the subsequently checked `DivisorClosure` module.
When the identical prerequisites have already been checked and staged,
the selected-module invocation is

```sh
bash research/oeis-2026-12-01/a277439/verify_lean.sh PREPARED_PROJECT PrimeSquareValuation --direct
```

This mode compares the canonical statement and every earlier module's
source with the checkpoint, requires their compiled artifacts to be
nonempty, and compiles the selected module with Lean's kernel checking.
The optional --direct mode builds the explicit library path from the prepared
project and its packages, then invokes the same pinned Lean compiler without
starting Lake. Omitting it retains the original lake env lean mode. Neither
selected-module mode reruns every prerequisite proof. The script now also rejects
an empty generated artifact, including for the canonical statement.

The original historical draft remains in `unverified_prime_square_draft/`.
Two initial standalone attempts in this continuation returned real proof
errors. Those attempts are not successful checks. After repairing those
errors, a third standalone invocation checked the source and printed eight
standard-only axiom reports, but a contemporaneous full disk left its
serialized artifact empty despite the reported exit code 0. Space was
recovered by making this checkout sparse over unchanged, unused proof and
reduction directories. No source or other research checkpoint was deleted.
Two script attempts that also rebuilt the unchanged canonical statement
were interrupted with observed exit 130 before any PrimeSquareValuation
axiom audit; they are recorded in `prime-square-script-interrupted.log` and
are not successful checks. The second emitted the expected warning about
the unproved canonical main. Selected-module mode was then made consistent
by retaining the identical, already compiled canonical prerequisite too.
The final selected-module script run with explicit package library paths
completed successfully: **exit code 0**, 340.715 seconds, and a nonempty
843368-byte compiled artifact. Its complete transcript is saved in
`prime-square-valuation-check.log`. All eight printed axiom dependencies
are exactly `propext`, `Classical.choice`, and `Quot.sound`; none contains
`sorryAx`. The only warning is an unused proof parameter. No complete
whole-eight-module rebuild is claimed; the unchanged prerequisites retain
their prior individual successful checks.
