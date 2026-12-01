# What the checked A277439 proof establishes

Date: 1 December 2026. This is a partial theorem, not a solution of the full
OEIS conjecture. The executable proof is `LargePrime.lean`.

## Statement

Let c be the canonical rational recurrence, equivalently

    c(n) = n / (D(n-1) D(n+1)),
    D(m) = product of c(d) over proper divisors 1 < d < m.

Suppose p is prime, h >= 2, n = ph-1 or n = ph+1, and n+1 <= p^2.
Then c(n) != n. Thus a composite neighbor having a prime factor at least
sqrt(n+1) cannot produce an accidental equality in the conjecture.

The general result includes p=2 and n+1=p^2. It does not assert that every
composite neighbor has such a prime factor; the remaining cases exist.

## Why the proof works

All positive-index c(n) are positive rationals, so ordinary prime valuations
are additive across every product and quotient in the defining recurrence.
Write e_p(n)=v_p(c(n)).

1. **Restrict where a prime can occur.** A nonzero e_p(d) implies the existence
   of a positive integer a with a(p-1) < d < a(p+1). The assertion follows by
   strong induction. A numerator divisible by p lies in such an interval;
   each divisor edge n=qd+/-1, q>=2, propagates that interval with coefficient
   qa. This is a support bound, not an assertion that every index in the
   intervals actually has a nonzero valuation.

2. **Align the coefficient.** If n is ph+/-1, n+1<=p^2, and a contributing
   child d occurs through n=qd+/-1, the preceding inequalities force qa=h.
   The possible endpoint qa=p is handled using primality: it forces q=p,
   a=1, d=p, and the square boundary. This arithmetic lemma is checked in
   `support_coefficient_eq`.

3. **Evaluate multiples of p.** For 0<h<p, the same alignment applied to
   n=ph rules out every contributing child: its edge equation would require
   a multiple of q>=2 to equal 1 or -1. Consequently e_p(ph)=1, supplied
   entirely by the numerator.

4. **Count contributions from the ph neighbor.** Its nonzero factors are
   exactly those indexed by divisors q>=2 of h. Each contributes 1. Write
   C(h)=tau(h)-1 for their number. In the other neighboring branch, alignment
   forces every potentially contributing divisor quotient to be q=2.
   If that factor contributes, h=2a and its child is pa+/-1 with a<h.

5. **Induct on h.** Put g=-e_p(n). The recurrence reduces to g=C(h) when the
   exceptional factor vanishes, and to g=C(h)-g_child otherwise. Induction
   gives 0<=g_child<=C(a). Since a is a proper positive divisor of h, its
   divisors form a strict subset of the divisors of h, so C(a)<C(h).
   It follows that 0<=g<=C(h), with g>0 whenever h>=2.

For odd p this proves e_p(n)<0, whereas p does not divide n and therefore
v_p(n)=0. Hence c(n) cannot equal n. For p=2 the hypotheses leave only n=3;
the canonical recurrence evaluates to c(3)=3/2.

This argument avoids formalizing a long alternating divisor-path expansion.
It proves precisely the obstruction needed to eliminate the large-prime
case. The separate note `large_prime_lemma.md` gives a sharper proposed
closed formula; that formula is not needed by the checked theorem.

## Two further checked modules

`ValuationKernel.lean` extends the support argument to a universal integer
kernel E(a,t), defined by a terminating smaller-divisor recurrence. For every
prime p and positive a,t satisfying t<p and 2a<=p+t+1, it proves

    v_p(c(a(p-1)+t)) = E(a,t).

The accompanying `kernel_obstruction` theorem proves non-equality whenever
a!=t and E(a,t)!=0. The restriction a!=t matters: at a=t the nonzero
valuation merely matches the numerator's own prime factor.

`KernelParity.lean` proves that, when a is odd, E(a,t) is nonnegative for
odd t and nonpositive for even t. All contributing child terms then have
the same sign in the recurrence, so a single nonzero child forces E(a,t)
to be nonzero. This supplies a checked noncancellation criterion within
that kernel.

These results do not guarantee a suitable prime p and parameters a,t for
every non-twin n. Even within the strip, a kernel value can be zero because
there is no contributing path. The unresolved global assertion must still
establish a prime witness for every remaining index, accounting for the
possibility of cancellation across different coefficient bands.

The kernel module was independently recompiled and mathematically reviewed;
see `independent-track/kernel_review.md`. All printed dependencies of the
three modules are the same standard axiom set reported below.

## Trust and reproduction

The source imports `OMAStatements.S_oeis_a277439` and Mathlib. It uses the
canonical c directly and does not alter its definition. The imported
statement module contains the venue's unproved main theorem, but the proof
does not use it: the axiom report for `large_prime_obstruction` is exactly

    [propext, Classical.choice, Quot.sound]

There is no `sorryAx`, extra axiom, or `native_decide` dependency. The source
was independently compiled again by the coordinating agent after the proof
agent's successful build.

Pinned environment:

- Lean 4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6.
- Formal Conjectures commit 9097e2f90e66d2f6244209cb1c07f7120d17ec53.
- Mathlib commit 0df444a360eaa60ab8c11dca51a86af692955474.
- Canonical statement from the fork base f913553d166da39d9f2aab5fe8043c759ffb6905.

After preparing the pinned project and building the canonical statement
module, run from that project:

    lake env lean /absolute/path/to/research/oeis-2026-12-01/a277439/LargePrime.lean

The checked general theorem is independent of the separate finite-range
computational searches. Those searches provide additional evidence but do
not discharge the remaining unrestricted case.

`verify_lean.sh` provides a portable staging and build sequence for all three
modules. Run it with Lean 4.33.1 on PATH after preparing the pinned project.
It copies the canonical statement and research modules into the project and
builds their `.olean` files in dependency order. An optional first argument
selects another prepared project directory. The end-to-end output is kept
in `complete-lean-audit.log`.
