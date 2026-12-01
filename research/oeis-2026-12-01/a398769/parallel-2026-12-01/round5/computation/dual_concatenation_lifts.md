# Unbounded deficit with exactly three normalized digit3s

This complements `concatenation_lifts.md`. That first construction kept
the number of normalized digit1s fixed. The following one keeps the
number of normalized digit3s fixed instead. All earlier files remain
unchanged.

## Statement

For every integer r>=6 there is a positive n divisible by70 such that

    A = decimal333 followed by n ones = (2998*10^n-1)/9,
    v3(A)=r,
    s(A)=n+9,
    v3(s(A))=5,
    n >= 6*3^r.

Thus `v3(A)-v3(s(A))=r-5` is unbounded among words over{1,3} with exactly
three digit3s and two digit runs. Together with the first family, this
rules out a bound depending only on the number of runs, only on the
number of either one of the two digit types, or only on the smaller of
the two digit counts.

This is an unrestricted human proof of an obstruction to auxiliary
lemmas. It is not a proof or counterexample to A398769.

## Exact exponent lift

Put `F(n)=2998*10^n-1`. Because2998 is1 modulo9, the residue0 modulo1
solves `F(n)=0 modulo9`. The elementary identity

    v3(10^h-1)=2+v3(h)

implies that a root a modulo `p=3^r` at precision `3^(r+2)` has exactly
one lift among `a,a+p,a+2p` at precision `3^(r+3)`: the three values of
F differ by distinct multiples of `3^(r+2)` modulo that higher power.
This is the same direct three-choice argument as in the first family.

Choose the representative `0<=a<p`, put `b=a+(6+(a mod2))*p`, and consider
`b,b+2p,b+4p`. All three exponents are even and at least6p. They exhaust
the next three lift classes; exactly one has the higher valuation.
Choose one of the other two. It then has

    v3(F(n))=r+2,
    v3(A)=r.

Adding any multiple of `2*3^(r+1)` preserves evenness and F modulo
`3^(r+3)`. That increment is invertible modulo35, so one of its first35
nonnegative multiples makes n divisible by35. The resulting n is a
multiple of70 and preserves its exact valuation and lower bound.

## Fixed valuation of the sum

The exact constant identity is

    10^9-2998 = 3^7*457246,
    3 does not divide457246.

Therefore

    F(n) = (10^(n+9)-1) + (2998-10^9)*10^n

has a second summand of valuation7. For r>=6, its sum has valuation
`r+2>=8`, so the first summand also has valuation7. Applying the exponent
identity gives

    2+v3(n+9)=7,
    v3(s(A))=v3(n+9)=5.

Likewise `2998-1=2997` has valuation4. The decomposition
`F(n)=(10^n-1)+2997*10^n` shows that `v3(n)=2`. Hence the individual
normalized blocks333 and the n-one repunit each have valuation2, despite
their concatenation having arbitrarily large valuation.

## Bridge to the original alphabet and explicit failure of divisibility

Multiplying by3 carries no digits, so

    N=3A = decimal999 followed by n threes,
    v3(N)=r+1,
    S(N)=3(n+9),
    v3(S(N))=6,
    P(N)=9^3*3^n=3^(n+6).

The word has odd length, exactly three digit9s, and two runs. Its sum is
divisible by9. Since n is a multiple of70, n+9 is coprime to5 and7;
therefore the full5- and7-primary divisibility conditions of P*S also
hold. Both original concatenated blocks have valuation3.

Nevertheless `n+6>r+1`, so P does not divide N. The proposed normalized
weighted inequality also holds with positive slack:

    s(A)-1-2*v3(A) = n+8-2*r > 0.

These are explicitly verified non-counterexamples. Their value is to
exclude another possible bounded-deficit descent argument.

## Reproduction

```sh
python dual_concatenation_lifts.py --max-r 80 > dual-concatenation-lifts-run.json
```

The saved records r6..80 contain exact adjacent-modulus certificates
for F(n), and the full chain of exponent lifts is recorded from r0.
No exponentially long decimal word is materialized. The induction above
proves the all-r statement; the finite records audit concrete instances.
