# Unbounded valuation gain at a single concatenation boundary

## Result and status

For every integer r>=4, there is a positive n divisible by70 such that the decimal
word

    N = 333 followed by n nines = 334*10^n-1

has all of the following properties:

    v3(N)=r+1,
    v3(S(N))=4,
    v3(333)=v3(the n-nine suffix)=2,
    N has odd length and exactly two digit runs,
    n >= 2*3^r.

The sum `S(N)=9(n+1)` is also coprime to5 and7. Since the word contains
neither digit5 nor digit7, it therefore satisfies the full5- and7-primary
divisibility conditions of `P(N)*S(N)`.

Thus the valuation gain on concatenating two blocks cannot be bounded by
a function of their two valuations alone, even with those valuations
fixed at2 and the alphabet restricted to {3,9}. Also
`v3(N)-v3(S(N))=r-3` is unbounded while the word has only three occurrences
of digit3 and exactly two runs.

This does **not** refute A398769. Indeed every constructed word is proved
to fail even `P(N) divides N`. The construction is a counterexample to
overstrong auxiliary bounds, not to the canonical statement. The proof
below is a human proof; it has not been formalized in Lean.

## 1. An elementary exponent lift

For every positive h,

    v3(10^h-1)=2+v3(h).                                  (1)

One proof writes `10^h-1=9*(1+10+...+10^(h-1))`. If h is coprime to3,
the sum is a unit modulo3. Replacing h by3h multiplies that sum by
`1+10^h+10^(2h)`, which is3 modulo9 and therefore has valuation1.
Removing all factors of3 from h proves (1).

Let `F(n)=334*10^n-1`. At r=2, the residue `n=2 (mod3)` solves
`F(n)=0 (mod3^3)`, because `F(2)=3^3*1237`.

Suppose a residue `a_r modulo3^(r-1)` satisfies

    F(a_r)=0 (mod3^(r+1)).

Put `p=3^(r-1)`. By (1),

    10^p = 1 + u*3^(r+1) (mod3^(r+2)),
    3 does not divide u.

For j=0,1,2 this gives

    F(a_r+jp) = F(a_r) + j*u*3^(r+1) (mod3^(r+2)),

because `334*10^a_r=1 modulo3^(r+1)`. Exactly one of the three residues
therefore lifts to precision r+2. Induction constructs `a_r` for every
r>=2. All these residues remain2 modulo3.

## 2. Choose an even exponent with exact valuation

Take the representative `0<=a_r<p` and set

    b = a_r + (6+(a_r mod2))*p.

Since p is odd, b is even. The three values

    b, b+2p, b+4p

are all even, all at least `6p=2*3^r`, and all solve the lower-precision
congruence. Their shifts modulo3p cover the three next-precision lifts.
Exactly one has `F(n)=0 modulo3^(r+2)`; choose either of the other two.
Then

    v3(F(n))=r+1.

We may further require n to be divisible by35. Put `h=2*3^r`.
Equation (1) gives `10^h=1 modulo3^(r+2)`, so replacing n by `n+jh`
preserves this exact valuation and evenness. Because h is invertible
modulo35, exactly one j in0,...,34 makes the resulting n a multiple of35.
Taking that j preserves the lower bound. The final n is a multiple of70,
and `n+1` is coprime to5 and7.

This constructs the claimed n for every r>=4, with no unproved
distribution or approximation assumption.

## 3. The digit sum has fixed valuation

The identity

    F(n) = (10^(n+1)-1) + 324*10^n

has a second summand of valuation4. Since `v3(F(n))=r+1>=5`, the first
summand must also have valuation4; otherwise the two summands' unequal
valuations would make their sum have the smaller valuation. By (1),

    2+v3(n+1)=4,
    v3(n+1)=2.

The original word has digit sum `S(N)=9(n+1)`, hence `v3(S(N))=4`.
Because n is2 modulo3, the all-nine suffix is `9*R_n` and has valuation2.
The fixed prefix333 also has valuation2. The complete word has valuation
r+1, as constructed.

For the normalized word `A=N/3`, the decimal digits are111 followed by n
threes. Thus

    v3(A)=r,
    s(A)=3(n+1),
    v3(s(A))=3,
    v3(A)-v3(s(A))=r-3.

In particular, no upper bound for the last deficit depending only on the
number of runs, or only on the number of digit1s, can hold. Those numbers
stay fixed at two and three, respectively.

## 4. These words are explicit non-counterexamples

The digit product of N is

    P(N)=3^3*9^n=3^(2n+3).

Our construction has `n>=2*3^r>=r`, so `2n+3>r+1=v3(N)`.
Consequently P does not divide N. The normalized proposed inequality also
holds with positive slack:

    s(A)-1-2*v3(A) = 3n+2-2r > 0.

The words are primitive: a nonconstant proper repetition would introduce
additional transitions from the final digit back to the first digit,
whereas these words have just one internal digit change. No unrestricted
counterexample is concealed in the construction.

## Verification artifacts

`concatenation_lifts.py` implements the three-choice exponent lift and
selects an exponent divisible by70 with exact valuation. For each saved r it records
both adjacent powers of3 and the nonzero residue at the higher precision.
This certifies the valuation without materializing an exponentially long
decimal integer. The finite instances illustrate and audit the formulas;
the induction above supplies the all-r conclusion.
