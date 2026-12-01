# Independent review of the ternary and factorial-cumulation operators

Date: 1 December 2026. **The displayed operator identities are accepted.**
This review covers `../global_operator_second_track/OPERATORS.md` and
independently checks the two supplied cumulation failures. It does not
assert an original A277439 counterexample or a completed proof.

## Algebra and formal-series boundaries

Write T=sum D_q, A=x+x^(-1), and K=A−1. The original equation is
F=A T E−K E. This form makes both conjugations directly checkable.

For H_3=sum D_(3^a)E, one has E=(I−D_3)H_3 and
TE=sum_(3 not dividing q)D_q H_3. Substitution gives exactly
H_3+K D_3 H_3+A sum_(q>=2,3 not dividing q)D_q H_3=F.
The identity

    (x^(3/2)+x^(−3/2))/(x^(1/2)+x^(−1/2))=x+x^(-1)−1

is correct. It yields the stated R_q, including R_2=B_3. The lower degree
2q−3/2 of each residual term makes the infinite q-sum coefficientwise
finite. All half-integral series manipulations take place in the formal
Laurent/Puiseux setting; they do not require analytic convergence.

For H=sum D_(2^a3^b)E, expansion of (I−D_2)(I−D_3) gives the mixed
term with the stated **minus** coefficient K D_6 H after substitution.
No multiplier has been commuted past a dilation.

If one scalar B normalized both K-dilation coefficients to monomials,
computing B(x^6) in both orders would give exactly
K(x³)/K(x²)=x^(2a−b). The constants c_2,c_3 cancel. The rational function
has orders −1 at zero and +1 in its growth at infinity, so it cannot be
one monomial, even allowing rational powers. This proves the claimed
limitation on scalar gauges, without excluding other transformations.

The factorial-cumulation factorization is also correct:

    [I−K(M−I)]TE = (A−KM)TE = ATE−KE = F,

because MT=I and multiplication by K remains on the left. Dividing by
1−x gives the stated L_q=K(1+...+x^(q−1)). Its exponent set is exactly
{-1,1,...,q−2,q}; for q=2 the middle set is empty. These q exponents form
one complete residue system modulo q.

Coefficient extraction therefore gives
t_q(n)=floor((n−1)/q)+1_(q divides n+1), including the residues zero and
minus one modulo q. For q>n+1 the argument is zero; q=n+1 gives one,
whose j-value is also zero. The recurrence for n>=2 is finite and strictly
descending. The punctured interval {1,...,n−1,n+1} is divisor-closed for
n>=2, and its multiples of q divide down to the claimed initial interval.

The source-modulus formula needs **r>=2** so that the initial coefficient
at n=1 remains zero. This explicit boundary was added during review.
The source-modulus notation is now u_r, distinct from the actual full
prime-valuation cumulation j_p, resolving the other clarity request.

## Independent numerical checks

`review_operators.py` imports none of the originating operator or search
code. It evaluates the canonical prime-valuation recurrence from paired
trial divisors and then performs the defining weighted sum directly.

The exact results are:

- v_2(Q(22575))=−18. In the new rounded recursion, the factorial source
  is 22567 and the Möbius correction is −22585, reproducing −18.
- At 284, the source-modulus cumulations for r=3,9,27,81,243 are
  −3,9,7,1,1. Their sum is15, independently matching the full actual
  3-adic valuation. A negative source-modulus exponent is therefore not
  being mistaken for a negative ordinary prime valuation.
- The ternary degree13 example uses the canonical values e_2(2)=1,
  e_2(6)=1, and e_2(7)=−3. Its transformed coefficient is−1, while the
  two retained residual contributions are1 and1 and the source is1.

The entire rational Q(22575) was also independently reconstructed from
the canonical recurrence, without the rounded-Möbius formula. Starting
with the exponents floor(22575/d), the verifier propagates c-exponents
down the actual dependency graph in descending order. Factoring the
resulting ordinary integer sources gives every prime exponent. The only
negative exponents are−18 at2 and−2 at19. The resulting reduced fraction
matches the supplied numerator and denominator exactly: the numerator
has150966 bits and the denominator is94633984=2^18·19².

These are checks of specific supplied witnesses, not a new scan. The
negative valuation alone already suffices for nonintegrality; the full
reconstruction additionally audits the recorded rational certificate.
The complete output is `operator_review_checks.json`.

Run from the repository root:

```sh
python research/oeis-2026-12-01/a277439/paired_arithmetic_second_track/review_operators.py
```

The positive residue coefficients and the factorial source do not
overcome the Möbius cancellation in the final recursion. The rejected
global integrality invariant was a proposed intermediate route, not
the original fixed-point statement.
