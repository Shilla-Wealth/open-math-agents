# Global sparse routes: source-based applicability check

This note records why the primary results inspected in round three do not
presently close the unrestricted sparse branch. It is a report on the
specific deductions made here, not a claim that no stronger argument can
be obtained from these methods.

## Two p-adic logarithms with a variable algebraic root

Kwok Chi Chim, *Lower bounds for linear forms in two p-adic logarithms*,
Journal of Number Theory 266 (2025), 295--349, Theorem 2.1,
equations (2.4)--(2.6), pp. 298--299.

- DOI: https://doi.org/10.1016/j.jnt.2024.07.012
- Published PDF: https://tugraz.elsevierpure.com/ws/portalfiles/portal/92346766/1-s2.0-S0022314X24001793-main.pdf

The detailed successful application is in `global_sparse_degree_bound.md`.
Writing `L=at`, `j=bt` makes the relevant Hensel root a zero of
`7X^a-18X^b-25`. Its small Mahler measure gives a height that decreases with
degree. Nevertheless, the explicit theorem retains a cubic degree factor
after that height saving. This produces a useful cutoff for each fixed
reduced ratio but no uniform cutoff as `a` grows.

Approximating the exponent ratio by lower-degree polynomial data shifts
the omitted exponent sizes into coefficient heights. The direct
degree-height accounting recorded in the proof does not become
sublinear in `L`. No unproved uniform-height assertion is used.

## S-parts of a fixed linear recurrence

Yann Bugeaud and Jan-Hendrik Evertse, *S-parts of terms of integer linear
recurrence sequences*, author manuscript, Theorems 1.1, 1.2, and 1.4,
pp. 3--4.

Author PDF: https://irma.math.unistra.fr/~bugeaud/travaux/LinRecBuEv1.pdf

Theorem 1.1 gives a subpower bound in the present unit-root setting, but
its exceptions are ineffective. Theorem 1.2 gives an effective power
saving for a fixed nondegenerate recurrence with a dominant archimedean
root. Its constants depend on that recurrence. Theorem 1.4 concerns a
p-adic dominant root, meaning that one characteristic root is a unit and
the others have absolute value below one.

For fixed `a>b`, our sequence

```text
u_t=7*(10^a)^t-18*(10^b)^t-25
```

has an archimedean dominant root. However, changing the reduced ratio
changes the recurrence, so the source supplies no uniform constants
directly. All three characteristic roots are 7-adic units, so the
p-adic-dominant-root hypothesis fails. Even a fixed effective power
saving must be quantitatively strong enough to beat the required
7-part, whose size is approximately `|u_t|^(log(7)/log(10))`.
The unspecified positive saving in Theorem 1.2 does not itself make
that comparison. These are limitations of this direct application.

## Perfect powers with three digits

Michael A. Bennett and Yann Bugeaud, *Perfect powers with three digits*,
author manuscript dated April 2013, Theorem 1 and the methods described
in Sections 2--3.

Author PDF: https://irma.math.unistra.fr/~bugeaud/travaux/BenBugDEF.pdf

The paper classifies solutions of `x^a+x^b+1=y^q` under its stated
coprimality condition. It combines logarithmic estimates with p-adic
hypergeometric approximations. Our expression has different coefficients
and only a required large prime-power divisor; its complementary quotient
is unrestricted. The perfect-power equality is therefore not available.
The approximation methods may offer ideas, but no applicable uniform
estimate was derived here.

## What was actually disproved about prospective shortcuts

The elementary construction in `coprime_lifts.md` proves that valuation
cannot be bounded by a finite function of `gcd(L,j)` alone: the gcd can
stay equal to one while the valuation grows arbitrarily. It also supplies
solutions of every fixed 7-adic precision with both edge distances
unbounded. It does not contradict a uniform logarithmic valuation bound
in the actual exponent size, nor does it approach the required
`v_7(F)>=L-2` ratio. That quantitative comparison remains the missing step.
