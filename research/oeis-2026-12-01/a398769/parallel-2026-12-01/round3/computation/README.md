# Count-constrained lattice certificates and decimal-carry models

## Outcome and scope

The original A398769 conjecture is still unresolved. No new product-divisible
word, original counterexample, or unrestricted solution was found in this
round. The canonical Lean statement was not changed.

The new work has three different statuses:

1. **Exact finite-family exclusions:** integer lattice certificates exclude
   all counted 3/7 placements in five explicitly specified profiles with
   fixed 5/9 positions. A separate agent independently checked them without
   importing LLL or SymPy. These are mathematical certificates checked by
   exact programs; they are **not Lean proofs**.
2. **Heuristic searches:** exact-arithmetic LLL searches and numerical MILP
   runs did not find a new candidate. Failure of either search is not
   treated as an exclusion unless an additional exact certificate is given.
3. **Unrestricted human observations:** the full 5-adic suffix consumes
   `b+v5(S)` powers of 5, and explicit homogeneous carry vectors obstruct
   a naive uniform shortest-vector separation. The proofs and their limits
   are in `unrestricted_obstructions.md`.

## 1. A fixed-count modular subset sum

Fix a length L and counts of 3,5,7,9. Then P and S, and hence `M=P*S`,
are fixed. Fix all occurrences of 5 and 9 at specified positions, along
with the required suffix. Every remaining position contains either 3 or 7.
Writing the free 7 indicators as x_i gives

    N = B + sum_i (4*10^position_i)*x_i,
    x_i in {0,1},
    sum_i x_i = c,
    N = 0 (mod M),

where B puts a 3 in each free position and c is the remaining number of 7s.

The code divides the congruence by the common gcd g of M and all its
weights, provided g divides B. If g does not divide B, it reports the
exact elementary gcd obstruction. After division, write the residue
weights as a_i, the new modulus as m, and the target as t. The equations
are `sum a_i*x_i = t (mod m)` and `sum x_i=c`.

For n free positions, scale K and embedding height H, the integer basis
has rows

    (2*e_i, 2K*a_i, 2K, 0),
    (0,...,0, 2K*m, 0, 0),
    (1,...,1, 2K*t, 2K*c, H).

Any valid word supplies a lattice vector

    (2x_1-1,...,2x_n-1,0,0,-H)

with squared norm `n+H^2`. The saved construction uses `K=10(n+1)` and
`H=floor(sqrt(n))+1`. A row or short row combination produced by LLL is
accepted only after decoding actual binary coordinates and checking the
complete decimal integer, its counts, P, S, and divisibility directly.

`lattice_attack.py` ran 28 deterministic profiles at lengths
25,27,31,41,51,75,99, plus a calibration using the known 15-digit word.
Twenty-seven target profiles reached LLL; one had an exact gcd obstruction
caused by its incompatible extra 5-adic suffix digit. All finished within
the eight-second per-case cap. The calibration
recovered `357937935933375` for modulus P; it remains a known near miss,
since P*S does not divide it. No new hit occurred. These outcomes alone
are heuristic negatives, as recorded in `lattice-results.json`.

The general lattice-search motivation is the classical subset-sum work
of J. C. Lagarias and A. M. Odlyzko, *Solving Low-Density Subset Sum
Problems*, JACM 32 (1985), 229–246,
[DOI](https://doi.org/10.1145/2455.2461),
[paper](https://web.stevens.edu/algebraic/Files/SubsetSum/p229-lagarias.pdf).
Its generic-instance guarantees do not establish a result for these
structured decimal weights. The certificates below use a direct
deterministic argument instead of such a distributional assumption.

## 2. Exact Gram–Schmidt certificates

`certify_profile.py` asks for a reduced basis R and an integer transform T
with `T*B=R`. If T is unimodular, B and R generate the same integer lattice.
Let the squared lengths of the orthogonal Gram–Schmidt vectors of R be
`g_1,...,g_m`. Every nonzero lattice vector has squared norm at least
`min g_i`: take the largest index with nonzero integer coefficient in
its basis representation, and project onto that orthogonal direction.

Therefore

    min g_i > n+H^2

excludes every valid digit word in the profile. This is a sufficient
certificate. A large shortest **displayed row** would not be sufficient,
and a failed Gram–Schmidt test makes no exclusion.

The independent checker in `../verification/audit_lattice_certificates.py`
reconstructs the original basis directly from the profile, checks every
entry of `T*B=R`, computes `det(T)=+1` or `-1` by exact Bareiss elimination,
and obtains the orthogonal squared lengths from exact principal Gram
determinants. It does not execute or import the search or LLL. It also
checks the full 5-adic suffix projection. The audit record is
`../verification/lattice-independent-audit.json`.

The preferred certificates all end in `-full5.json`:

| Length | Fixed counts (5,9,7) | Free positions | Free 7s | Counted placements excluded | Floor of min g_i | Candidate norm² |
|---:|---|---:|---:|---:|---:|---:|
| 25 | (3,3,9) | 17 | 8 | 24,310 | 167 | 42 |
| 25 | (4,2,10) | 17 | 9 | 24,310 | 202 | 42 |
| 51 | (3,17,9) | 29 | 8 | 4,292,145 | 421 | 65 |
| 75 | (3,25,15) | 45 | 14 | 166,871,334,960 | 418 | 94 |
| 99 | (3,33,21) | 61 | 20 | 6,236,646,703,759,395 | 409 | 125 |

The fixed positions, seeds, exact rational norms, basis, and transform are
in the certificate files. The table excludes these specified families,
**not all words of any listed length**. In particular, it does not extend
the original exhaustive length bound to 99.

### Correction of an initially redundant profile choice

The first generator fixed only the suffix for the number b of fives. The
original condition needs the suffix for `b+v5(S)`. Three initial
certificates were already impossible for this simpler reason: the two
25-digit profiles with S=135, and the 99-digit profile with S=585.
Their old certificates remain correct and are retained as research history,
but do not demonstrate an additional obstruction.

The preferred `-full5` profiles impose the entire required suffix before
the remaining 5/9 positions are selected. All five still have exact
Gram–Schmidt exclusions, and the independent audit verifies that their
5-adic projections do survive. The 51- and 75-digit profiles already had
S coprime to 5 and were not affected by this correction.

## 3. Why this norm method does not automatically scale to all lengths

The relation `10-11*10+10^2=0` gives an exact count-preserving homogeneous
vector on three consecutive free 3/7 positions. Its centered squared norm
is 888, independent of the modulus and total length. Once the candidate
norm reaches 888, a lower bound excluding **all** nonzero lattice vectors
cannot separate valid words from this extraneous carry vector.

A direct one-hot extension allowing 3/7/9 at every position has an even
shorter relation. Opposite copies of `(-1,3,-2)` at two positions preserve
local position counts, global digit counts, and numeric value, because
`-3+3*7-2*9=0`. The centered squared norm is 112. These vectors are not
admissible digit assignments, but they defeat a norm-only relaxation for
sufficiently many variables. The identities and full proofs are saved
in `unrestricted_obstructions.md` and `lattice_barriers.py`.

The fixed certificates therefore justify finite-family exclusions; they
do not provide a uniform family covering arbitrary digit length.

## 4. A full-count decimal-carry MILP

`carry_milp.py` allows **all digit placements** for a fixed count vector.
It uses four one-hot indicators per decimal position, integer quotient
digits q_j, and integer multiplication carries c_i. If m_j are the
decimal digits of M=P*S, its column equations are

    sum_j m_j*q_(i-j) + c_i = N_digit_i + 10*c_(i+1),
    c_0=c_L=0.

The quotient needs at most `L-digits(M)+1` digits. If r is the smaller of
the numbers of digits of M and of the quotient bound, the carry bound
`0<=c_i<=9r` is sufficient: a column has at most r products of two digits,
each at most 81, and induction gives the bound. Thus every original
solution in the fixed count profile appears in this integer model.
Conversely the equations telescope to N=M*Q, so any integral feasible
model solution gives the required divisibility. All matrix coefficients
are integers of absolute value at most 10.

The installed SciPy 1.17.0 HiGHS interface solves this model numerically.
Runs use one solver thread and a five-second limit. Any returned candidate
is rounded only for inspection, then checked against every original
integer constraint, its bounds, all digit counts, and exact `N=M*Q`.
The saved quotient digits and carries permit an independent arithmetic
audit. The separate review is `../verification/carry_model_review.md`.

With digit placements free, the model recovered the known 15-digit
product-divisible word from its counts in about 0.2–0.3 seconds. A
fixed-word calibration also passed. It found no new candidate. Three
refined full count profiles at length 25 were reported infeasible; the
refined no-5 profile ended at a solution limit without an incumbent.
The 51- and 99-digit pilot profiles reached the time limit. The 31-digit
pilot produced a HiGHS solution-limit status with no incumbent, reported
as an unrecognized status by the SciPy wrapper in the initial log.

**None of those numerical negative outcomes is a rigorous exclusion.**
The `rigorous_exclusion` field is false. The prior raw logs are retained,
including wrapper status messages and options warnings. Preferred current
pilot results are `carry-milp-full-five-results.json`; larger limited
runs are in `carry-milp-larger-results.json`.

## 5. Arithmetic implementation issue found and corrected locally

The installed SymPy 1.14 pure-Python LLL backend uses `math.floor` on
`PythonMPQ`. In this environment that conversion can round through binary
floating point for large rationals, producing a wrong integer. Three
initial pilot reductions raised their final reduction assertion; the
failures remain in `lattice-pilot-results.json`.

The isolated worker replaces that scalar floor helper with exact
`numerator // denominator`, retaining all LLL assertions. No installed
file is changed. `audit_sympy_floor.py` reproduces the issue and cross-checks
the exact floor with Python `Fraction`. More importantly, the independent
certificate checker does not trust SymPy or LLL at all.

## Reproduction

Run from this directory:

```sh
python audit_sympy_floor.py
python lattice_barriers.py
python lattice_attack.py --seconds 8 --output /tmp/a398769-lattice-rerun.json
python certify_profile.py --full-five-suffix --output /tmp/a398769-cert-small.json
python certify_profile.py --lengths 51 75 99 --fixed-nines-third --full-five-suffix --output /tmp/a398769-cert-large.json
python carry_milp.py --seconds 5 --output /tmp/a398769-carry-rerun.json
```

Run the independent lattice checker from its own directory as documented
there. It uses only exact integer/rational arithmetic and does not need
the LLL generator. Runtime and numerical solver status can vary; the
saved raw records describe the actual runs. No original-target proof,
original-target negation, additional Lean axiom, `sorry`, or
`native_decide` is supplied by this computation directory.
