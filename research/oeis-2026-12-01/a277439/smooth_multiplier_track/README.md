# A multiplier support theorem and finite-state ray classification

2 December 2026. **The unrestricted A277439 conjecture remains open.**
This continuation proves a source-path exclusion for the centered kernel,
derives a finite system of rational generating functions for every fixed
primitive rational ray, and solves the first non-extremal dyadic ray completely.
The general formulas are written mathematical results, independently
reviewed in the companion notes. The arithmetic source-path exclusion is
also [checked in Lean](formal_core/README.md); its connection to the original
imported kernel is not yet formally certified. No consecutive verification
interval is extended.

## 1. The centered kernel and its actual paths

The existing centered kernel obeys

\[
C(A,B)=\mathbf1_{B=0}
 -\sum_{\substack{k>1\\k\mid A,\ k\mid B-1}}C(A/k,(B-1)/k)
 -\sum_{\substack{k>1\\k\mid A,\ k\mid B+1}}C(A/k,(B+1)/k),
\qquad A\ge1.
\]

It is symmetric in B and supported in `|B|<A`. The recurrence terminates
because every child has a strictly smaller positive first coordinate.
A source path is a sequence of quotients `k_1,...,k_r>=2` and signs
`epsilon_j` ending at offset zero. Put

\[
Q_0=1,\quad S_0=0,\qquad
Q_j=\prod_{i=1}^j k_i,\quad
S_j=\sum_{i=1}^j\epsilon_i Q_{i-1}.
\]

For a path from `(A,B)`, each prefix satisfies

\[
Q_j\mid A,\qquad B\equiv S_j\pmod{Q_j},\qquad |S_j|\le Q_j-1.
\tag{1}
\]

The bound follows by induction from `k_j>=2`. At the terminal source,
`B=S_r`. Each such path contributes `(-1)^r`; different paths may cancel.
Proving that no source path exists is therefore stronger than proving
that their signed sum vanishes.

## 2. A large prime in the multiplier forbids every source path

**Theorem.** Let `a,d>=1` and `b` be a nonzero integer. If a prime `q`
divides d and `q>=2a`, there is no source path from `(ad,bd)`. In
particular,

\[
\boxed{q\mid d,\ q\ge2a,\ b\ne0\quad\Longrightarrow\quad C(ad,bd)=0.}
\tag{2}
\]

### Proof

Suppose a path exists. Its terminal quotient product Q divides ad and
satisfies `|b|d<Q`, by (1). If `q` did not divide Q, then `Q|ad/q`:
indeed `q>=2a` implies `q` does not divide a, while no copy of q occurs
in Q. Hence `Q<=ad/q<=d/2`, a contradiction. Thus q enters at some first
quotient. Let j be that first step, and abbreviate

\[
P=Q_{j-1},\qquad g=\gcd(d,P).
\]

Since `P|ad`, one has `P/g|a`, so `P/g<=a`. By (1), `g|S_{j-1}`.
At step j, `gq|Q_j` and `gq|d`; hence `gq|S_j`, again by (1).
But

\[
S_j=S_{j-1}+\epsilon_jP,\qquad
0<|S_j|<2P.
\]

The strict lower bound follows from `|S_{j-1}|<P`: it cannot cancel
`epsilon_jP`. Dividing by g produces a nonzero multiple of q with

\[
0<|S_j/g|<2P/g\le2a\le q,
\]

which is impossible. This proves (2).

The theorem does not require a to be dyadic or `gcd(a,b)=1`. If the
ratio is not reduced, applying it after removing `gcd(a,b)` can improve
the bound. The strict prime threshold is meaningful: `C(28,7)=-1`,
so for `a=4` a multiplier prime `q=7=2a-1` can contribute.

### Consequences for divisor sums and first-edge branches

For fixed a and nonzero b, put `R(d)=C(ad,bd)` and
`H(u)=sum_(d|u) R(d)`. Let `u_<` contain exactly the prime-power factors
of u whose primes are below `2a`. Every other divisor has zero R, so

\[
\boxed{H(u)=H(u_<).}
\tag{3}
\]

If u itself has a prime factor at least `2a`, every individual first-edge
subtree of `(au,bu)` has no source path either. Thus each subtree's
coefficient is zero; this is stronger than a cancellation between the
two branch sums. The arbitrary-offset transfer formula in
`../dyadic_multiplier_continuation/GENERAL_DYADIC_MULTIPLIERS.md` therefore
reduces, in the dyadic setting `a=2^s`, b odd, and u odd, to
`F_t=H(u_<)` for even t and zero for odd t. This is a statement
about one coordinate under its explicit isolation hypotheses, not a
unit equality for the full denominator.

For any global source alias `C(A,n-Am)`, its common divisor is
`gcd(A,n)`. Applying (2) with that common divisor gives an additional
exact zero test: when the offset is nonzero, every prime divisor of
`gcd(A,n)` must be smaller than `2A/gcd(A,n)` for a source path to exist.
The central offset zero is an essential exception.

## 3. Every primitive rational ray has a finite rational generating system

Fix `a>=2`, `0<b<a`, and `gcd(a,b)=1`. Reflection handles negative b.
Use the finite states

\[
u\mid a,\qquad |z|<u,\qquad\gcd(z,u)=1.
\]

For u=1 the only state is `(1,0)`. Each u>1 contributes `2*phi(u)`
states, so there are exactly `1+2*sum_(u|a,u>1)phi(u)=2a-1` states.

For positive y define

\[
f_{u,z}(y)=
\begin{cases}
C((a/u)y,(by-z)/u),&\gcd(y,u)=1\text{ and }by\equiv z\pmod u,\\
0,&\text{otherwise}.
\end{cases}
\tag{4}
\]

The initial state is `f_(1,0)(y)=C(ay,by)`. Write
`X(y)=product_(q prime) x_q^v_q(y)` and let
`F_(u,z)=sum_(y>=1) f_(u,z)(y) X(y)`.
These are arithmetic formal series: a monomial identifies a unique positive
integer y, so multiplication is ordinary Dirichlet convolution.

The source in state `(u,z)` is the monomial `X(z/b)` when `z/b` is a
positive integer, and zero otherwise. It is automatically eligible in (4)
because `gcd(z,u)=1`. Its transitions are precisely

\[
(u,z)\longrightarrow
\left(uv,\frac{z+\epsilon u}{r}\right),
\qquad\text{weight }-X(r),
\tag{5}
\]

where `epsilon=+/-1`, r is a positive divisor of `|z+epsilon*u|`,
v is a positive divisor of `a/u`, `rv>=2`, and the target is retained
only if `gcd((z+epsilon*u)/r,uv)=1`. Both r=1 and v=1 are allowed.
This coprimality filter is essential outside the dyadic special case.

To verify (5), start with an eligible y and an original quotient k.
Set `r=gcd(y,k)`, `v=k/r`, and `y'=y/r`. Then `gcd(y',v)=1`;
since `k|(a/u)y`, cancellation gives `v|a/u`. The old eligibility also
gives `gcd(y',u)=1`, hence `gcd(y',uv)=1`. The shifted-offset condition
is exactly

\[
r\mid z+\epsilon u,
\qquad by'\equiv(z+\epsilon u)/r\pmod{uv}.
\]

The second condition is the target congruence in (4), and because b is
coprime to a, it also implies the required target coprimality.
Conversely, let a declared transition and an eligible target y' be given.
Put `y=r*y'` and `k=r*v`. Since `r|(z+epsilon*u)` and `gcd(z,u)=1`,
one has `gcd(r,u)=1`, so y is eligible at the old state. The two displayed
conditions recover the original divisibility by k. Finally
`gcd(r*y',r*v)=r`, because `gcd(y',v)=1`. Thus the decomposition is
unique, and no quotient or sign is omitted or counted twice.

For `v>=2`, the target offset has magnitude `<2u<=uv`. For `v=1`,
the condition `rv>=2` gives `r>=2`, again producing magnitude `<u`.
Thus every retained target belongs to the declared finite state set.

Each r in (5) is at most `2u-1<2a`, and every source integer `z/b` is
smaller than a. No prime outside the finite alphabet `q<2a` occurs.
If r=1, then v>=2, so every constant-weight transition strictly increases
u. Thus the constant part of the transition matrix is strictly upper
triangular when states are ordered by u. The matrix `I+T` has determinant
with constant coefficient one, and its inverse is well-defined as a
formal power series matrix and is rational over the variables `x_q`.

Consequently

\[
\boxed{\sum_{d\ge1} C(ad,bd)X(d)
\text{ is a rational function in the primes }q<2a.}
\tag{6}
\]

There is no convergence assertion: this is a formal identity. Uniqueness
also follows coefficient by coefficient from the original strictly
decreasing first coordinate. It does not make arbitrary original inputs
finite, since a and the small-prime exponents remain unbounded.

For `a=2^s` and b odd, the u>1 states have odd z and the eligible y are
odd. All r in (5) are odd and all v are powers of two, recovering the
dyadic construction. The initial even-multiplier coefficients are zero.

As an independent non-dyadic example, for a=3,b=1, with `x=x_2,z=x_5`,
the five-state system gives

\[
\sum_{d\ge1}C(3d,d)X(d)=\frac{x^2-1}{1+x+x^2-xz}.
\tag{6a}
\]

Prime three disappears from this particular expression; the universal
alphabet bound by itself would only limit the primes to two, three, five.

The same five-state system for a=3,b=2 has numerator x and the same
denominator in (6a); the complete independent derivation of both is in
`GENERAL_STATE_REVIEW.md`.

## 4. Complete solution of the non-extremal ray C(4d,d)

Take `a=4,b=1` and abbreviate `x=x_3`, `y=x_5`, `z=x_7`. Solving the
seven-state system yields

\[
\boxed{\sum_{d\text{ odd}}C(4d,d)X(d)
=\frac{x-1}{1+x}-\frac{z}{(1+x)(1+x+y)}.}
\tag{7}
\]

For a transparent derivation, let `A_+=F_(4,1)` and `A_-=F_(4,-1)`.
Their last-layer equations are

\[
(1+y)A_++xA_-=1,\qquad
xA_++(1+y)A_-=0.
\]

Hence `A_++A_-=1/(1+x+y)`. The remaining last-layer states satisfy
`F_(4,3)=x-zA_+` and `F_(4,-3)=-zA_-`. Summing the two u=2 equations
and then the initial state's equation gives (7). Every equation is a
specialization of (5); no coefficient sign or noncancellation assumption
is introduced.

Expanding the two rational factors gives the exact all-multiplier formula

\[
R(d):=C(4d,d)=
\begin{cases}
-1,&d=1,\\
2(-1)^{i-1},&d=3^i,\ i\ge1,\\
(-1)^{i+j+1}\binom{i+j+1}{j+1},&d=7\,3^i5^j,\ i,j\ge0,\\
0,&\text{every other positive odd }d.
\end{cases}
\tag{8}
\]

The mixed coefficient uses the hockey-stick sum
`sum_(k=0..i) binom(k+j,j)=binom(i+j+1,j+1)`. In particular a factor
five contributes only together with exactly one factor seven. Merely
being seven-smooth is not sufficient for nonzero R.

## 5. Exact zero classification of the full ray divisor sum

For any positive odd u, put

\[
\alpha=v_3(u),\qquad\beta=v_5(u),\qquad\gamma=v_7(u),
\qquad H(u)=\sum_{d\mid u}C(4d,d).
\]

All larger prime factors are irrelevant by (8). If `gamma=0`,

\[
H(u)=(-1)^{\alpha+1}.
\]

If `gamma>=1`, then

\[
H(u)=(-1)^{\alpha+1}
 +\sum_{i=0}^{\alpha}\sum_{j=0}^{\beta}
 (-1)^{i+j+1}\binom{i+j+1}{j+1}.
\tag{9}
\]

**Divisor-sum classification.**

\[
\boxed{H(u)=0\quad\Longleftrightarrow\quad
v_3(u)=v_5(u)=1\ \text{and}\ 7\mid u.}
\tag{10}
\]

To prove the only-if direction without numerical extrapolation, pair
consecutive alternating terms in (9). For `gamma>=1`, the four resulting
identities, with r,s nonnegative, are

\[
\begin{aligned}
H_{2r,2s}
 &=-2-r-\sum_{k=1}^{r}\sum_{l=1}^{s}
             \binom{2k+2l-1}{2l},\\
H_{2r,2s+1}
 &=-1+\sum_{k=1}^{r}\sum_{l=0}^{s}
             \binom{2k+2l}{2l+1},\\
H_{2r+1,2s}
 &=r+2+\sum_{k=0}^{r}\sum_{l=1}^{s}
             \binom{2k+2l}{2l},\\
H_{2r+1,2s+1}
 &=1-\sum_{k=0}^{r}\sum_{l=0}^{s}
             \binom{2k+2l+1}{2l+1}.
\end{aligned}
\tag{11}
\]

Here `H_(alpha,beta)` denotes (9), and empty sums are zero. The first is
strictly negative and the third strictly positive. In the second, r=0
gives -1; for r>=1 the term k=1,l=0 already gives 2, so the value is
at least one. In the fourth every summand is a positive integer. Its sum
equals one exactly when r=s=0; otherwise it exceeds one. This proves
(10), including its converse.

### The exact odd-multiplier cancellation list

For every odd u>1 the transfer theorem gives `F_0=H(u)-R(u)`. Its
complete zero classification is

\[
\boxed{H(u)-R(u)=0\quad\Longleftrightarrow\quad
u\in\{21,63\}\ \text{or}\
\bigl(v_3(u)=v_5(u)=1,\ 7\mid u,\ u\ne105\bigr).}
\tag{11a}
\]

The independently developed proof is in `FINITE_STATE_REVIEW.md`,
section 4. Its cases outside the mixed support follow immediately from
(8)-(10). For `u=3^alpha*5^beta*7`, the alpha=0 case has value -1 or -2;
the beta=0 case has value
`(-1)^(alpha+1)*(1-ceil(alpha/2))`, vanishing exactly at alpha=1,2.
For alpha,beta>=1 the proof shows the strict bound

\[
|H_{\alpha,\beta}|<\binom{\alpha+\beta+1}{\beta+1}=|R(u)|.
\]

It injects the positive binomial sums in (11) into lattice paths ending
at `(alpha,beta+1)`. Appending
`E N E^(alpha-i-1) N^(beta-j)` to a path ending at `(i,j)` gives the
injection for the parity-restricted endpoints in those sums. The lengths
and parities of its final north and east runs uniquely recover i,j.
Two or three explicitly omitted paths handle the additive constants in
(11). Thus (11a) is a theorem, not a finite table extrapolation.

## 6. Complete original-coordinate consequences and limits

Let u be positive and odd, `L=2^t*u>1`, signs `sigma,epsilon`, and p a
prime satisfying `p>4L`. For

\[
n=L(4p+\sigma)+\epsilon,
\]

the central-offset alias argument in the companion transfer theorem
proves that its kernel coordinate is the **complete** p-valuation;
there are no adjacent aliases or higher source powers.

For t=0, `v_p(S(n))=H(u)-R(u)`, for both signs. Consequently (11a)
classifies every zero p-coordinate in this entire odd-multiplier family.
All other such inputs satisfy `c(n)!=n`. For example, every
`n=3^r*(4p+sigma)+epsilon`, with r>=1 and `p>4*3^r`, is excluded,
with denominator p-coordinate `(-1)^r`.

If u contains a
prime at least 11, the no-source-path theorem gives

\[
v_p(S(n))=
\begin{cases}
H(u),&t\text{ even},\\
0,&t\text{ odd}.
\end{cases}
\tag{12}
\]

Thus for every even t, all four sign choices are excluded from the
original equality unless `v_3(u)=v_5(u)=1` and `7|u`. This is a uniform
family result for arbitrary such u, including repeated large primes.
For instance `u=11` gives valuation -1 for every even t and every allowed
p. The exceptional zero class `u=105*11` and the entire odd-t zero class
are actual losses of this p-coordinate, not original counterexamples.

For even t>0 or odd t when u has no prime at least 11, the exact transfer
theorem and the finite-state branch equations still give all cases; formula (8) is not
being substituted for a complete valuation without those guards.
The unrestricted H2 gap remains: an arbitrary n need not have any of
these representations, and a zero coordinate says nothing about
simultaneous cancellation of every prime coordinate.

## 7. Boundary transfer and independence from all larger prime factors

The [general boundary identity](GENERAL_BOUNDARY_TRANSFER.md) connects
the interior finite-state system to `C(ad,bd+epsilon)` for every primitive
slope and every positive multiplier d. It partitions the opposite
quotients by `gcd(d,k)=1` or 2 and retains the boundary term at d/2.

If `d=d_small*w`, where `d_small` has only primes below 2a and `w>1`
has only primes at least 2a, its exact consequence is

\[
-C(ad,bd+\epsilon)
=\sum_{j=0}^{v_2(d_{\mathrm{small}})}
 (-1)^j H(d_{\mathrm{small}}/2^j).
\]

The value is independent of epsilon and of the values, multiplicities,
and number of prime factors in w. The case w=1 is separate and retains
additional interior-state corrections. This is not a license to discard
other aliases when translating to an original prime valuation.

As a concrete non-dyadic consequence, take `d=2^t*3^alpha*w`, where
`w>1` has no prime factor below 7. For prime `p>6d` and both independent
signs, the complete denominator coordinate at

\[
n=d(3p+\sigma)+\epsilon
\]

is -1,+1,0 as t is 0,1,2 modulo 3. Hence every such root with
`t!=2 (mod3)` is excluded. The zero class concerns only this coordinate.
The proof comes from the five-state function (6a), the exact boundary
identity, and a single-source isolation bound; it covers every allowed
large-prime part w, rather than a finite set of examples.

## 8. Reproduction

The Python checks require Python 3.9 or later and SymPy. From this
directory, run:

```bash
python audit.py
python finite_state_audit.py
python verify_general_state_system.py
python boundary_transfer_audit.py
```

The scripts can also be invoked by path from another working directory.
They write their result JSON beside the script. Keep the sibling
`dyadic_multiplier_continuation` directory in its recorded position.
The saved runs used Python 3.12.14 and SymPy 1.14.0.

`audit.py` contains independent gcd and Laurent-polynomial kernel
implementations, symbolic finite-state reconstruction, and declared
exact tests of the formulas. The universal claims rest on the proofs
above. No floating-point arithmetic is used to establish them.

`finite_state_audit.py` separately checks the state construction,
rational identities, parity formulas, and lattice-path injection.
`verify_general_state_system.py` independently checks both directions
of the general quotient bijection. `boundary_transfer_audit.py` uses
the local state checker and the canonical evaluators from the sibling
`dyadic_multiplier_continuation/audit.py`; it checks the boundary
identity and original non-dyadic family, including the zero class.
