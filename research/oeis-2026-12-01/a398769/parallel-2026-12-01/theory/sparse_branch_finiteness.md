# The two-5/all-other-7 branch: an ineffective finiteness result

## Status

This is a human proof using the classical p-adic Subspace Theorem. It proves
**finiteness**, not emptiness, of the remaining sparse-7 possibilities.
The proof is not formalized in Lean in this checkpoint. It supplies no
computable length cutoff and therefore cannot combine with the existing
search through ten million digits to prove that the branch is empty.
The source theorem is established mathematics, not an additional conjecture.
No claim is made that its application here is new.

## Proposition

There are only finitely many integer pairs `(L,j)` with `0<j<L` and `L>=3`
satisfying

    7^(L-2) divides 7*10^L - 18*10^j - 25.          (1)

In particular, there are only finitely many odd-length words using only
5 and 7 whose value is divisible by their digit product.

The second assertion uses the elementary reductions in the original
checkpoint: no more than two 5s occur; zero or one 5 is impossible outside
the single-digit cases; with exactly two 5s one obtains expression (1).
The proposition does not need the extra restrictions that `L` is odd and
`j=3 (mod 6)`, so proving it in this larger domain is sufficient.

## Source theorem and its limitation

We use the standard rational p-adic Subspace Theorem in its `r=n` form:
for finitely many places, independently chosen linearly independent linear
forms at each place, and fixed positive constants `C,epsilon`, primitive
integer vectors satisfying

    product_v product_i |L_(i,v)(x)|_v <= C*||x||^(-epsilon)

lie in finitely many proper rational linear subspaces.

A precise statement is Theorem 1.1 in Jan-Hendrik Evertse, *The p-adic
Subspace Theorem*, May 2011, attributing the theorem to Schlickewei (1977):
https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf
The remark immediately following it explicitly states that the argument
is ineffective and does not determine the exceptional subspaces.

## Step 1: place every solution in finitely many rational planes

Put

    F(X1,X2,X3) = 7X1 - 18X2 - 25X3,
    x = (10^L, 10^j, 1),
    theta = log(7)/log(10) > 0.

The vector `x` is primitive and its maximum norm is `10^L`. Use the places
`infinity,2,5,7`. At infinity, 2, and 5 choose the three coordinate forms.
At 7 choose the forms `F,X1,X2`; these are independent because the
coefficient of `X3` in `F` is nonzero.

The product of all these absolute values is exactly

    |F(x)|_7.

To check this, the contributions from infinity, 2, and 5 are

    10^(L+j) * 2^(-(L+j)) * 5^(-(L+j)) = 1,

and `10^L` and `10^j` are 7-adic units. Condition (1) therefore gives

    product_v product_i |L_(i,v)(x)|_v
      <= 7^(-(L-2))
       = 49*(10^L)^(-theta).

The Subspace Theorem places all these vectors in finitely many proper
rational subspaces of dimension at most two. Enlarge each to a rational
plane if necessary. Each has an equation

    A*10^L + B*10^j + C = 0,                       (2)

for fixed integers `A,B,C`, not all zero.

## Step 2: classify which such planes could contain infinitely many pairs

If `A` and `C` are both nonzero, then (2) implies `10^j` divides `C`.
Thus `j` is bounded. For each fixed `j`, equation (2) fixes `10^L` and
hence has at most one `L`. Such a plane contains only finitely many pairs.

If `A=0`, then either there are no solutions or `B*10^j+C=0` fixes `j`.
The only possible infinite subfamily is therefore one with a fixed `j`.

If `C=0`, a solution requires nonzero `A,B`, and (2) fixes `10^(L-j)`.
The only possible infinite subfamily is one with a fixed gap `L-j`.

These cases exhaust all possibilities. It remains to show finiteness in
each fixed-position or fixed-gap family.

## Step 3: a two-dimensional application handles the residual families

First fix `j=j0`. The expression in (1) is

    7*10^L - (18*10^j0+25).

Use the primitive vector `(10^L,1)`. At infinity, 2, and 5 take coordinate
forms, and at 7 take `7X-(18*10^j0+25)Y` and `X`. The forms are independent.
As before, their total product is the 7-adic absolute value of the displayed
expression, at most `49*(10^L)^(-theta)`. The two-dimensional Subspace
Theorem places these vectors in finitely many proper rational lines.
Each line contains at most one vector of the form `(10^L,1)`. Hence there
are only finitely many `L` in this family.

Next fix `d=L-j>=1`. Expression (1) becomes

    (7*10^d-18)*10^j - 25.

Its leading coefficient is nonzero. Repeat the same two-dimensional
argument with vector `(10^j,1)` and forms
`(7*10^d-18)X-25Y` and `X` at 7. The bound is

    7^(-(L-2)) = 7^(2-d)*(10^j)^(-theta),

where `7^(2-d)` is a fixed positive constant. Again there are only finitely
many such `j`.

There are only finitely many planes from Step 1, and every plane contributes
only finitely many pairs. This proves the proposition. QED.

## Why this does not finish even the sparse branch

The proof produces an unspecified finite set of pairs. The Subspace Theorem
used here gives no list of its exceptional planes or a computable maximum
`L`. Consequently the existing ten-million-digit computation cannot certify
that it has passed the final possible exception.

An effective estimate strong enough to bound `v_7(7*10^L-18*10^j-25)` below
`L-2` for every untested pair would finish this branch. No such estimate is
proved here. Even an effective resolution of this branch would leave the
mixed 3/9 branch of the original conjecture.
