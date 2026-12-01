# Finiteness for every fixed bound on the number of digit runs

## Status

This is an unrestricted human proof using the classical p-adic Subspace
Theorem. It is **ineffective** and **not formalized in Lean**. It does not
prove that the relevant finite sets are empty, nor produce a length cutoff.
The original A398769 conjecture remains unresolved.

The result extends the preceding two-5 sparse-family finiteness argument to
all words with a bounded number of constant-digit runs. It is an adaptation
of a standard sparse-expansion argument, with no claim of novelty relative
to the literature.

## Proposition

Fix a positive integer R. There are only finitely many positive integers N
whose decimal digits all belong to {3,5,7,9}, whose decimal expansion has
at most R maximal runs of equal digits, and whose digit product P divides N.

In particular, there are only finitely many possible A398769
counterexamples with at most R runs. No odd-length or digit-sum hypothesis
is needed for the stronger proposition.

## Source theorem

Yann Bugeaud, *On the digital representation of integers with bounded prime
factors*, Osaka Journal of Mathematics 55 (2018), 315–324:

- Author manuscript: https://irma.math.unistra.fr/~bugeaud/travaux/StroblRev1.pdf
- Published version: https://doi.org/10.18910/68354

Theorem 2.1 in the manuscript states the rational p-adic Subspace Theorem
needed below. The proof of its Theorem 1.1 groups bounded exponent gaps,
then contradicts a rational linear relation between separated powers.
We explicitly justify the signed coefficients introduced by run boundaries;
the paper's positive-digit theorem is not applied verbatim to them.

## 1. A bounded-run word has a sparse signed expansion

Write N=sum_(i=0)^(L-1) d_i 10^i, with each d_i in {3,5,7,9}.
Subtract N from 10N:

    9N = d_(L-1) 10^L
         + sum_(i=1)^(L-1) (d_(i-1)-d_i) 10^i
         - d_0.                                                   (1)

The nonzero internal coefficients occur exactly at run boundaries. Thus
(1) has at most R+1 nonzero terms, with strictly increasing exponents

    0=e_1 < e_2 < ... < e_t=L.

Every coefficient c_i is a nonzero integer with |c_i|<=9. The endpoint
coefficients are -d_0 and d_(L-1); internal coefficients are among
{-6,-4,-2,2,4,6}.

**No nonempty subsum of (1) is zero.** If E is the greatest exponent in
such a subsum, its highest term has absolute value at least 10^E, whereas
the absolute sum of all its lower terms is at most

    9*sum_(i=0)^(E-1) 10^i = 10^E-1.

This strict dominance also applies to every cluster of terms below.

## 2. Divisibility forces a large {3,7}-part

Let b be the number of occurrences of 5. The independently established
suffix argument gives b<=8 whenever P|N: no allowed nine-digit suffix is
divisible by 5^9. Since each digit is at least 3,

    P >= 3^L,
    P/5^b divides N,
    [9N]_{3,7} >= P/5^b >= 3^L/5^8,                              (2)

where [x]_{3,7}=3^v_3(x)*7^v_7(x). Positivity makes all these valuations
finite. Keeping the harmless constant 5^8 avoids any small-length caveat.

## 3. Cluster bounded gaps in a hypothetical infinite family

Suppose the proposition is false. There is an infinite sequence of distinct
such N with L tending to infinity. Pass to a subsequence with the same
number t of terms and the same coefficient tuple in (1); only finitely
many choices exist.

For each of the finitely many successive exponent gaps, pass to a further
subsequence on which the gap is either a fixed integer or tends to
infinity. This follows by choosing an infinitely recurring value if one
exists, and otherwise selecting an increasing subsequence. Doing this
finitely many times preserves the preceding selections.

Group adjacent terms separated by fixed gaps. Absorb each cluster's fixed
powers of 10 into its coefficients. We obtain

    9N = D_1 10^(n_1) + ... + D_h 10^(n_h),                      (3)
    n_1=0,
    n_(i+1)-n_i -> infinity,

with fixed nonzero integers D_i. They are nonzero by the dominance
argument in Section 1. The exponents n_i are the smallest original
exponents in their clusters. In particular n_h=L-C for a fixed C>=0.
There must be at least two clusters: otherwise L would be fixed.

## 4. Apply the Subspace Theorem simultaneously at 3 and 7

Use the primitive integer vector

    x=(10^(n_1),...,10^(n_h)),
    H=max_i|x_i|=10^(n_h),
    F(X)=sum_i D_i X_i.

At the real place and the primes 2 and 5, use all h coordinate forms.
Their contributions cancel by the product formula, because each x_i is
a power of 10. At each of the primes 3 and 7, use F in place of the
last coordinate form and retain the other h-1 coordinate forms. Each set
of forms is linearly independent because D_h is nonzero. All x_i are
3-adic and 7-adic units. Therefore the full product of absolute values is

    |F(x)|_3 |F(x)|_7 = 1/[9N]_{3,7}
                     <= 5^8*3^(-L).                            (4)

Take epsilon=log(3)/(2log(10))>0. Since n_h<=L, (4) is at most
H^(-epsilon) for all sufficiently large L. The Subspace Theorem places
all these x in finitely many proper rational linear subspaces. One such
subspace must contain infinitely many of them. It supplies a fixed
nonzero rational relation

    A_1 10^(n_1) + ... + A_h 10^(n_h) = 0.                       (5)

Let k be the largest index with A_k nonzero. If k=1, (5) is already
impossible. Otherwise divide by 10^(n_k). For every i<k, the exponent
n_i-n_k tends to minus infinity, so the resulting left side tends to
A_k, which is nonzero. This contradicts (5). The proposition follows.

## Exact limitations

This result applies even to primitive words and to simultaneous 3/7-adic
divisibility; proper repetition was not assumed. It covers an unbounded
length domain for each fixed run bound. It does **not**:

- bound the runs of an arbitrary hypothetical counterexample;
- compute the largest exceptional length for any R;
- identify or exclude the finite exceptional integers;
- turn the prior 24-digit exhaustive result into a proof.

If an infinite family of counterexamples existed, its run counts would
necessarily be unbounded. A single counterexample is not excluded.

`check_run_expansion.py` checks the signed expansion and noncancellation
implementation on finite words. Those checks are implementation evidence;
the proof above, conditional only on the cited established theorem,
establishes the quantified proposition.
