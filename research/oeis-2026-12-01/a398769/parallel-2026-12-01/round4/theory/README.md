# Round four: a rigorous limit on local carry potentials

## Result and scope

The original A398769 conjecture and the unrestricted pure-\(\{3,9\}\)
branch remain unresolved. No counterexample was found in this work.

The main new result is an elementary, arbitrary-window theorem about a
proposed proof method:

> If a decimal potential is a sum of fixed-width local digit weights plus a
> uniformly bounded correction, increases by at least \(\delta\) under every
> multiplication by 3 in the closed residue domain
> \(D=\{11,13,17,19\}\pmod {20}\), and is at most the digit sum on normalized
> \(\{1,3\}\) words, then \(\delta\le\log_{10}3<1\).

The attempted proof of \(2v_3(A)\le s_{10}(A)-1\) needs gain 2. The theorem
rules out this universal fixed-window induction for **every window width**,
not just a finite collection of coefficient choices. It does not rule out
the valuation inequality itself, nonlocal methods, arbitrary finite-state
methods, or a method using a more selective domain of actual 3-quotients.

The constant is sharp in the broader class with arbitrary bounded
corrections: \(F(n)=\log_{10}n\) attains gain \(\log_{10}3\). The proof needs
the upper bound only on arbitrarily long repunits, so restricting the target
language to odd lengths does not evade the obstruction.

Full proof: [fixed_window_obstruction.md](fixed_window_obstruction.md).
This is a human mathematical proof; no Lean formalization of this theorem
is claimed. It uses no numerical optimizer or external analytic theorem.

## Why the proof works

The multiplication-by-3 carry graph has a positive uniform stationary edge
flow. A negative-cost cycle would violate the desired growth after pumping
that cycle inside a decimal word in the domain. Uniform input windows and
uniform incoming carry give uniform output windows, so the stationary
flow has total cost zero. Hence every interior cycle has cost exactly zero.

Constant cycles identify the local bulk weights of runs of 0s, 1s, 3s, and
9s. Circular multiplication then preserves the local sum for the padded
digits of \((10^{3^t}-1)/3^t\). Removing its leading zeros changes the
potential by only the number of removed zeros times this common weight,
up to a bounded error. That number is \(t\log_{10}3+O(1)\), which supplies
the growth ceiling.

## Exact optimization experiments that led to the theorem

Before proving the arbitrary-window obstruction, we searched for unrestricted
real local coefficients and boundary corrections. The exact optima are:

| Local weights | Domain of multiplication | Exact maximum gain \(\delta\) |
|---|---|---:|
| Adjacent pairs | \(\gcd(n,10)=1\) | \(2/5\) |
| Adjacent pairs | \(D\) | \(2/5\) |
| Overlapping triples | \(\gcd(n,10)=1\) | \(8/17\) |
| Overlapping triples | \(D\) | \(8/17\) |

These are exact rational certificates, not conclusions from solver tolerances.
Each saved result contains a primal vector satisfying every inequality and
nonnegative dual multipliers with

\[
y^{\mathsf T}A=e_\delta,\qquad y^{\mathsf T}b=\delta_{\max}.
\]

The numerical solver only found candidate supports and coefficients.
The triple-model dual denominators were too large for the initial bounded-
denominator reconstruction. Exact row reduction over \(\mathbb Q\) recovered
the dual, and all coefficients and identities were then checked with exact
fractions. This repair is implemented in the reproducer.

No local-window search beyond triples is needed after the arbitrary-window
theorem.

The pair optimum has a particularly simple feasible witness. If \(m\) is
the number of digits and \(a\) the leading digit, take

\[
F(n)=m+\frac{b(a)}5,
\qquad
(b(1),\ldots,b(9))=(0,1,2,2,2,3,3,3,4).
\]

Checking the possible leading-digit changes under multiplication by 3 gives
\(F(3n)-F(n)\ge2/5\). Also \(F(n)\ge1\), and \(F(A)\le s_{10}(A)\) on
the target words. This witness illustrates the logarithmic size information
that such a local potential can capture; its uniform gain is far below 2.

### Model and completeness

For pairs, the potential has arbitrary start weights, arbitrary ordered-pair
weights, and arbitrary terminal weights. For triples, it has arbitrary
weights for each digit given its preceding zero, one, or two digits, and
arbitrary terminal-context weights. Digits are read from units toward the
most significant end.

The linear programs ask simultaneously for:

1. \(F(3n)-F(n)\ge\delta\) on the selected domain;
2. \(F(n)\ge1\) on that domain;
3. \(F(A)\le s_{10}(A)\) on its \(\{1,3\}\) sublanguage.

Each condition is represented by a finite weighted automaton. Auxiliary
vertex potentials give Bellman edge inequalities, and terminal inequalities
give the desired bound after telescoping. Conversely, all vertices in these
graphs are reachable and have an accepting continuation. A negative cycle
would violate a universal lower path bound after repetition. In its absence,
shortest-path distances provide the Bellman potentials. For upper path
bounds, apply the same argument after reversing cost signs. Thus the
automaton constraints capture the stated universal path conditions; they do
not impose a merely convenient extra sufficient restriction.

The four dual certificates use the growth inequalities and one upper-bound
self-loop for strings of 1s; their upper bounds do not rely on the additional
lower-bound constraints.

## Reproduction

Run these commands from this directory. Discovery uses Python, SciPy, NumPy,
and SymPy. The separate verifier uses only the Python standard library and
does not invoke an optimizer or symbolic algebra package.

```sh
python synthesize_pair_potential.py --domain coprime10 --output pair_potential_coprime10.json
python synthesize_pair_potential.py --domain negative_mod20 --output pair_potential_negative_mod20.json
python synthesize_context_potential.py --memory 2 --domain coprime10 --output context_potential_memory2_coprime10.json
python synthesize_context_potential.py --memory 2 --domain negative_mod20 --output context_potential_memory2.json
python verify_potential_certificates.py
```

Saved audit: [potential-certificate-verification.json](potential-certificate-verification.json).

The verifier checks every rational primal inequality and dual identity. It
also tests direct integer evaluations of the potentials against the encoded
multiplication model, independently checks the carry graph formulas for
window memories 1, 2, and 3, and checks representative repunit constructions.
Those finite graph samples audit the implementation of the separate
arbitrary-window proof; they are not its mathematical justification.

## What remains missing

For the normalized \(\{1,3\}\) word \(A\), with length \(m\) and \(d\)
occurrences of 3, the original pure-\(\{3,9\}\) condition is

\[
3^{m+d}(m+2d)\mid A.
\]

The proposed sufficient inequality \(2v_3(A)\le m+2d-1\) is still unproved
for unbounded length. This round provides a precise reason that a particular
natural induction cannot prove it. A successful next approach must use
additional nonlocal information, exploit a genuinely smaller quotient
domain, or bypass that induction.
