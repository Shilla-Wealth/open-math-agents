# Coupled residue automata and weighted valuation attacks

## Status

No counterexample to the canonical A398769 statement was found, and no
unrestricted proof of that statement was obtained. These files do not change
the canonical Lean target. The certificate arguments below are ordinary
mathematical arguments checked by exact Python programs; they are **not Lean
proofs**. In particular, an independently checked finite certificate must not
be described as formal certification by Lean.

This round asks whether simultaneous divisibility at 3 and 7 can be converted
into a useful word-cost invariant. It does not rely on independent prime tests
being sufficient. All computations use integers; no floating-point priority
or numerical tolerance affects acceptance.

## 1. A finite potential can prove a statement for all word lengths

Fix a modulus M. `residue_product.py` uses states `(r, parity, mask)`, where
`r` is the decimal remainder modulo M, `parity` is the length parity, and
`mask` records whether a 7 and whether a 3 or 9 have occurred. Appending
digit d maps the remainder to `10r+d mod M` and multiplies the path cost by
d. The path cost is exactly the digit product P.

Exact multiplicative Dijkstra finds the smallest P among accepted words.
This is a minimum over **all finite lengths**, although the modulus is fixed.
For mixed words the acceptance condition requires both a 7 and a 3 or 9.
For the alphabet {3,9}, a nonempty word is required.

The saved certificate is a potential h on the finite state set. Let C be
the proposed minimum; unlisted states have potential C. The checker verifies

    h(start)=1,
    h(accepting state)=C,
    h(next(u,d)) <= d*h(u).

Induction on the appended word gives `h(final) <= P`, hence every accepted
word has `P >= C`. A word with P=C proves attainment. For unlisted source
states the edge inequality is automatic because every potential is at most
C and every digit is at least 3. Thus only edges leaving listed states need
to appear in the check.

Two certificates have separate checkers that do not run or import Dijkstra:

| Language and divisibility | Exact minimum P | Attaining word | Checked edges |
|---|---:|---:|---:|
| Odd nonempty {3,9} word, 3^11 divides N | 3^20 = 3,486,784,401 | 9933999333399 | 30,516 |
| Odd mixed {3,7,9} word, 3^6*7 divides N | 3^10*7^3 = 20,253,807 | 733979799 | 33,495 |

The first potential lists 15,258 states; the second lists 11,165.
`verify_potential.py` checks the edge inequalities, all target potentials,
and the witness arithmetic. Results are in `potential-verification.json`.

The `residue-*.json` files contain additional fixed-modulus runs. A record
with `status: incomplete_node_limit` gives **no claimed optimum or exclusion**.
The larger coupled runs stopped after 200,001 popped states. The complete
runs are useful fixed-modulus results, but no parameterized family of
potentials establishing the desired bound for every modulus was found.

### Why minimizing a single scalar product is not enough

Writing P=3^alpha*7^gamma and M=3^r*7^s, `P <= M` does not imply
`alpha <= r` and `gamma <= s`. Surplus divisibility at one prime cannot pay
for missing divisibility at the other. Consequently a candidate produced by
the scalar-cost search is checked coordinatewise, and the next search keeps
the two costs separately.

## 2. Primewise costs and a closed invariant

`pareto_quotient.py` tracks a pair `(alpha,gamma)` at each residue/parity/
presence state. The product of a word is exactly `3^alpha*7^gamma`.
Appending 3 adds `(1,0)`, appending 9 adds `(2,0)`, and appending 7 adds
`(0,1)`. For a fixed exponent box `alpha <= A, gamma <= C`, it uses

    M = 3^max(A+1,2) * 7^C.

The auxiliary acceptance condition is

    lcm(3P,9) divides N.

Since decimal digit sum and N are congruent modulo 9, this is equivalent to
`P divides N`, `3 divides N/P`, and `9 divides S`. It is a direct challenge
to a stronger proposed obstruction, not an assumption that obstruction is
true.

At a fixed residue/parity/presence state, a coordinatewise smaller pair
dominates a larger pair. The divisibility condition is downward closed in
the pair: its denominator divides the denominator at the larger pair.
This makes dominance valid for this auxiliary search. The same argument
would **not** justify pruning a direct search for `P*S divides N`, because
S depends on the word and is not retained by this state.

The independent certificate checker verifies a closed family of labels:

- It contains the start label `(0,0)`.
- Every append staying within the exponent box reaches a state having a
  label no larger coordinatewise than the appended label.
- None of the listed labels satisfies the auxiliary acceptance condition.

An induction then excludes every auxiliary counterexample in the stated
box. The certificate for `(A,C)=(7,4)` has 8,787 states and 8,789 checked
closure edges. Other complete boxes in `pareto-results.json` are
`(12,3)`, `(2,50)`, `(3,30)` for mixed odd words, and `(20,0)` for {3,9}
words of odd or either parity. No auxiliary counterexample occurred.

These are **bounded exponent results**. Since each digit adds at least
one to the total exponent cost, each box also bounds length. The very small
amount of Pareto compression observed does not provide a finite invariant
uniform in A and C.

## 3. A tempting weighted bound is false without parity restrictions

The assertion that the {3,7}-part of every {3,7,9} word is at most its
digit product is false:

    N = 33933333,
    P = 3^9 = 19683,
    v3(N)=1,  v7(N)=5,
    [N]_{3,7} = 3*7^5 = 50421 > P.

This has even length and contains no digit 7. It refutes the unrestricted
weighted assertion, but it does not refute an odd-length version or a
version requiring both digit classes. It is not an A398769 counterexample:
P does not divide N. `verify_fixed_cost.py` checks these claims independently.

`weighted_challenge.cpp` also checked all words over {3,7,9} of odd length
at most 17; it found no weighted violation in that finite domain. The raw
records are `weighted-challenge-run.txt` (through 13) and
`weighted-challenge-focused-run.txt` (15 and 17). The latter checked
14,348,907 and 129,140,163 words respectively, with constant memory.
This is finite evidence only.

## 4. Challenging a proposed {3,9} valuation inequality

For a word with a threes and d nines, set

    W = S/3 = a+3d.

The proposed universal inequality is

    2*v3(N) <= W+1.                                      (OPEN)

If proved, it would exclude `P divides N` for every {3,9} word of length
greater than one: `v3(P)=a+2d`, and `2*v3(P)-(W+1)=a+d-1` is positive.
This is the reason for testing the inequality. It has **not** been proved.

Normalize N=3A. Then A has decimal digits 1 and 3, and the equivalent
inequality is `2*v3(A) <= digit_sum(A)-1`. The script
`additive_three_nine.py` minimizes W over all lengths at fixed required
valuation of N. Exact minima through required valuation 13 are:

| Required v3(N) | 1 | 2 | 3–4 | 5–9 | 10–13 |
|---|---:|---:|---:|---:|---:|
| Minimum W | 1 | 3 | 9 | 18 | 27 |

The run for required valuation 14 hit its 300,000-state cap and is marked
incomplete. No minimum is inferred from that run.

### A different exact enumeration by additive cost

To challenge the same inequality without storing millions of residues,
`fixed_cost_three_nine.cpp` enumerates compositions of W using parts 1 and
3. These are exactly the words of cost W. The recurrence for the number
of words is `f(W)=f(W-1)+f(W-3)`, with `f(0)=1` and negative arguments 0.
It tracks N modulo 3^30. A nonzero residue determines v3(N) exactly when
it is below 30; a zero residue would be reported separately as a lower
bound. No zero residue occurred in the saved runs.

| W | Exact words checked | Maximum v3(N) | Inequality violations |
|---:|---:|---:|---:|
| 9 | 19 | 4 | 0 |
| 18 | 595 | 9 | 0 |
| 27 | 18,560 | 13 | 0 |
| 36 | 578,949 | 15 | 0 |
| 45 | 18,059,374 | 18 | 0 |

The cost-27 maximizer is `939333333333333393333`. The cost-45 maximizer
is `999933333333333339333999339`.

The Python checker uses a different enumeration: choose positions of the
nines and construct the full arbitrary-precision integer
`3*R_L+6*sum(10^i)`. Its full histograms agree through W=36. At W=45 it
independently verifies the composition count, histogram total, and reported
maximizer; it does not claim a second full enumeration of W=45.

Costs not divisible by 9 need no enumeration for this inequality. If
`3` does not divide W, then v3(N)=1; if `3` divides W but `9` does not,
then v3(N)=2. These follow from A modulo 9. Thus the saved computations
exclude a violation for **all costs W <= 45**, not only the five rows.
This remains a finite-cost statement. No induction from these costs to
arbitrary W has been found. Division by 3 leaves the digit alphabet, and
the digit sum need not decrease (for example, `111/3=37`), so that proposed
induction route does not work as stated.

## Reproduction

Run commands from this directory. Save compiled binaries outside the
repository. Python scripts use only the standard library.

```sh
python verify_potential.py certificate-three-nine-3pow11.json certificate-mixed-3pow6-7.json
python verify_pareto.py certificate-pareto-7-4.json
python pareto_quotient.py
python additive_three_nine.py
g++ -std=c++17 -O3 -Wall -Wextra fixed_cost_three_nine.cpp -o /tmp/a398769_fixed_cost
/tmp/a398769_fixed_cost > fixed-cost-three-nine-run.jsonl
python verify_fixed_cost.py
```

Example recomputations of the two exact multiplicative minima:

```sh
python residue_product.py 177147 --three-nine --output /tmp/a398769_three_nine.json
python residue_product.py 5103 --output /tmp/a398769_mixed.json
```

`bounded_runs_review.md` records an independent review of the separate
human bounded-run finiteness argument. It is not a proof of the original
target and does not assert an effective search cutoff.
