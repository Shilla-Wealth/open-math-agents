# Round four: an unrestricted five-adic digit budget

## Result and scope

Every positive integer whose decimal digits belong to `{3,5,7,9}` satisfies

```text
5^9 does not divide N, hence v_5(N) <= 8.
```

Consequently, every hypothetical counterexample to the exact canonical
A398769 statement must satisfy the stronger necessary condition

```text
number_of_digits_equal_to_5 + v_5(digit_sum) <= 8.
```

This is an **unrestricted, kernel-checked lemma**, including its full bridge
to the canonical digit expressions. It requires no bound on the number of
digits. It strengthens the earlier restriction of at most eight occurrences
of digit 5. It does **not** prove A398769 or produce a counterexample.

All seven public declarations in [FiveAdicBudget.lean](FiveAdicBudget.lean)
compile without `sorry`, additional axioms, `native_decide`, or dependencies
on the original placeholder theorem. Their dependency reports contain only
the usual Lean axioms `propext`, `Classical.choice`, and `Quot.sound`, or a
subset of those. The canonical source is not imported and remains unchanged.

## Elementary proof

Read the digits from the units place, as `Nat.digits` and `Nat.ofDigits`
do. Suppose first that `5^9 | N`. After removing `r` forced low digits,
write the remaining tail as `T_r`. Dividing the accumulated expression by
`5^r` gives the necessary condition

```text
5^(9-r) | A_r*T_r+B_r.
```

Initially `(A_0,B_0)=(1,0)`. If the next digit is `d` and
`T_r=d+10*T_(r+1)`, reduction modulo 5 determines the next digit uniquely
when it exists. The next coefficients are

```text
A_(r+1)=2*A_r,
B_(r+1)=(A_r*d+B_r)/5.
```

The exact reductions are:

| Digits already removed `r` | `A_r` | `B_r` | Remaining divisor | Required next digit |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 1,953,125 | 5 |
| 1 | 2 | 1 | 390,625 | 7 |
| 2 | 4 | 3 | 78,125 | 3 |
| 3 | 8 | 3 | 15,625 | 9 |
| 4 | 16 | 15 | 3,125 | 5 |
| 5 | 32 | 19 | 625 | 3 |
| 6 | 64 | 23 | 125 | 3 |
| 7 | 128 | 43 | 25 | 9 |
| 8 | 256 | 239 | 5 | 1 |

Thus the first eight forced digits make the suffix `93359375`. At the
ninth position, `256*d+239=0 mod 5` requires `d=1 mod 5`. None of
`3,5,7,9` meets that condition.

Short words are covered as well. At every intermediate row `r=1,...,8`,
if the word has ended then `T_r=0`; the displayed remaining divisor does
not divide `B_r`. The empty initial word is explicitly excluded. The Lean
proof checks each such termination and does not pad the number with
purported allowed leading zeroes. Its arbitrary tail can otherwise have
any length.

The constant eight cannot be reduced for this alphabet alone:

```text
93359375 = 239 * 5^8,
```

and `239` is not divisible by 5. This word does not satisfy the original
product-times-sum condition; sharpness of this lemma is not a counterexample
to A398769.

## Deriving the strengthened budget

For a digit list `D`, let `b=D.count 5`. A simple induction gives
`5^b | D.prod`. Whenever `5^e | D.sum` and `D.prod*D.sum | N`, multiplication
and transitivity give

```text
5^(b+e) | N.
```

The proved obstruction therefore forces `b+e<=8`. Taking
`e=padicValNat 5 D.sum` yields the valuation budget. This argument only
needs divisibility; it does not need to prove an auxiliary factorization
formula for the entire digit product.

The final theorem derives the allowed alphabet from the canonical
hypotheses. Each digit divides the product and hence divides `N`. An even
digit would make the odd `N` even. Every actual decimal digit is below ten,
and the counterexample hypothesis excludes digit 1, so the remaining
digits are exactly in `{3,5,7,9}`. The oddness hypothesis also implies
`N>0`. Thus the bridge has no extra digit or length assumptions.

For example, a candidate with eight digits equal to 5 must have its digit
sum prime to 5; a candidate with seven such digits cannot have a digit
sum divisible by 25. These are consequences of the same unrestricted
theorem, not bounded computational observations.

## Public Lean declarations

All names below are in namespace `A398769.RoundFour`.

| Declaration | Precisely proved scope |
|---|---|
| `word_not_dvd_five_pow_nine` | Every nonempty list over `{3,5,7,9}`, interpreted by `Nat.ofDigits 10`, fails divisibility by `5^9` |
| `digits_not_dvd_five_pow_nine` | The same result for the actual decimal digits of every positive natural number |
| `digits_five_valuation_le_eight` | `padicValNat 5 N <= 8` under that digit hypothesis |
| `five_pow_count_dvd_prod` | `5^(D.count 5)` divides the product of any natural-number list |
| `digit_sum_five_power_budget` | `D.count 5 + e <= 8` whenever the allowed-digit condition, `P*S | N`, and `5^e | S` hold |
| `digit_sum_five_valuation_budget` | The same condition with `e=padicValNat 5 S` |
| `candidate_five_valuation_budget` | The budget from exactly the canonical hypotheses plus absence of digit 1 |

The last statement is:

```lean
theorem candidate_five_valuation_budget (k : ℕ) (hk : k % 2 = 1)
    (hdiv : (Nat.digits 10 k).prod * (Nat.digits 10 k).sum ∣ k)
    (hOne : 1 ∉ Nat.digits 10 k) :
    (Nat.digits 10 k).count 5 + padicValNat 5 (Nat.digits 10 k).sum ≤ 8
```

## Reproduction and dependency audit

Use Lean 4.33.1 and a prepared project with mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`:

```sh
python check_round4_formal.py \
  --project /path/to/prepared/formal-conjectures \
  --lean /path/to/lean-4.33.1/bin/lean
```

[check_round4_formal.py](check_round4_formal.py) builds a fresh temporary
copy, checks exactly the seven expected dependency reports, rejects any
unexpected axiom, and verifies the canonical source SHA256
`54c1921a4b2ef85893ea2779816cb83c4a0b9107ed1cb8406e1df34141be51d0`.
It does not modify the prepared project. Its outputs are
`round4-formal-audit.json` and `five-adic-compile.log`.

## Refresh of the final round-three diagnostic data

Computation's final round-three carry results added raw solver-status and
full-suffix fields after the earlier independent audit. The witness words
and carries were unchanged. To preserve the frozen earlier files,
[refresh_round3_diagnostics.py](refresh_round3_diagnostics.py) runs an
identical copy of the earlier auditor in a temporary directory and saves
the refreshed report here as `round3-diagnostics-final-audit.json`.

The refreshed audit again verifies all 38 coprime diagnostic examples and
seven recorded solver witnesses. The sole distinct word is the known
product-only calibration `357937935933375`, which fails the canonical
condition. No numerical negative solver status is promoted to a proof.

```sh
python refresh_round3_diagnostics.py
```

## Independent audit of the fixed-window potential obstruction

[fixed_window_review.md](fixed_window_review.md) independently reviews
theory's new unrestricted human theorem: a fixed-window additive potential
plus a uniformly bounded correction, with universal multiplication-by-3
gain on `D={11,13,17,19} mod 20` and the stated digit-sum ceiling, has gain
at most `log_10(3)`. The review checks arbitrary-window reachability,
stationary flow, pumping, circular carries, and a uniform boundary estimate.
This theorem rules out that specific proof method; it does not settle the
conjecture and is not claimed as Lean-formalized.

[audit_fixed_window.py](audit_fixed_window.py) independently reconstructs
and checks all four rational LP certificates without importing their model
builders or a numerical optimizer. It verifies optima `2/5`, `2/5`, `8/17`,
and `8/17`, and separately checks the graph formulas, circular carry
examples, and an explicit leading-digit witness. Its report is
`fixed-window-independent-audit.json`; the finite samples are explicitly
distinguished from the general human proof.

```sh
python audit_fixed_window.py
```
