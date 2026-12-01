# Independent review: two actual principal-divisor obstructions

Date: 1 December 2026. **Both claimed examples are correct. Neither is a
counterexample to A277439 or to a descent whose hypotheses include an
actual unit denominator product.** This review also confirms the stronger
all-parities replacement obstruction developed during the audit.

All computations below were independently rebuilt by forward canonical
scalar and prime-vector propagation. They do not import either author's
recursive rational implementation. The full audit is
`principal_gap_audit.json`; its standard-library reproducer is
`audit_principal_gaps.py`.

The later large prime-opposite cancellation and character example is
reviewed separately in `LARGE_COUPLING_REVIEW.md` and verified by
`audit_large_coupling.py`.

## 1. A negative largest-own-prime coordinate at a squarefree H2 neighbor

Take

    m=61*67*73=298351,    n=m-1=298350.

Trial division through 546 verifies that n-1=298349 is prime. Each of
61, 67, and 73 is prime, and 73^2<298351. Thus this is an actual even
H2 root with a squarefree composite neighbor and a prime opposite
neighbor, in the research state's convention for H2.

The proper divisors of m and their independently computed 73-valuations
are:

| d | 61 | 67 | 73 | 4087 | 4453 | 4891 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| v_73(c(d)) | 0 | 0 | 1 | -4 | 1 | 1 |

Consequently

    (v_73(D(m)), v_67(D(m)), v_61(D(m))) = (-1, 1, 0).

The critical cofactor is 4087=61*67=56*73-1. Its exact strict-band
endpoints are both 56, because

    floor(4087/74)+1 = floor(4086/72) = 56,
    4087 < 73^2.

An independent whole-polynomial kernel recurrence gives C(56,-1)=-4.
Equivalently, the reviewed cofactor identity gives the largest-own-prime
coordinate as 3+(-4)=-1. All proper divisors of 61*67 are below 73, as
that identity requires.

Reconstructing D(m) from the complete independently generated prime vector
gives the same reduced **306-bit numerator and 853-bit denominator** as
the author's literal-rational calculation. The exact fraction and all
40 nonzero prime coordinates are saved in the audit JSON.

This refutes nonnegativity of the largest-own-prime coordinate even in
this actual squarefree, prime-opposite H2 setting. It also verifies the
original inequality at this particular n: S(n)=D(m) is not 1. More
specifically, v_73(c(n))=1 and v_67(c(n))=-1, so c(n) is nonintegral.
No universal conclusion follows from this individual certificate.

## 2. The retained-child replacement example at n=148

The actual even root has

    A_148={3,7,21,49},
    S(148)=120393/360448000,
    c(49)=91/307200.

Retain R={3,7,21}, require that an actual competing child multiset A_k
contain R, and require every competing child to be below 49.

For even k the owning neighbor of the child 21 is an odd multiple m of
21. Since 21 is proper, m>21. Since m/3 is also a proper divisor,
m/3<49. Thus m is 63 or 105, and the only candidates are
k=62,64,104,106. Their other neighbors satisfy the required bound.

| k | Added children beyond R | S(k)/S(148) | 7-valuation of ratio |
| ---: | --- | ---: | ---: |
| 62 | {9} | 207360/91 | -1 |
| 64 | {5,9,13} | 28800/49 | -2 |
| 104 | {5,15,35} | 400000/4641 | -1 |
| 106 | {5,15,35} | 400000/4641 | -1 |

This verifies the original even-root claim exactly, including its
exhaustive classification and the added-product 7-valuations 0,-1,0,0.

If odd k are allowed, the correct object is the actual child **multiset**:
the even neighboring numbers contribute the child 2 twice. An even
owning neighbor divisible by 21 must satisfy m/2<49, giving m=42 or84.
The four additional roots are 41,43,83,85. Their ratios are respectively

    1342177280000/273, 1522532352/91,
    147783680/117, 4508876800000/11583.

Each ratio has 13-valuation -1, so parity relaxation does not repair this
retained-child example.

## 3. Stronger verified obstruction: no retained-child hypothesis is needed

The other agent subsequently strengthened the statement, and this review
independently confirms the stronger result:

> For every k>2 whose actual denominator children are all below 49,
> S(k)/S(148) is nonintegral. Both parities are allowed, children have
> their actual multiplicities, and no particular child needs to be retained.

This is a finite structural obstruction to an unconditional replacement
rule; the root index k itself is not initially bounded.

### Why every possible repair reduces to 24 candidates

For 2<=d<=48, every denominator child of c(d) is at most 24. In that
smaller range only c(13) has a nonzero 13-coordinate. The defining
recurrence therefore gives the exact table

    v_13(c(d)) = +1 at d=13,26,39;
                 -1 at d=25,27,38,40;
                  0 otherwise.

The source multiples provide the three positive entries. A denominator
child 13 can occur only when d+/-1 is 26 or39, giving the four negative
entries. This argument is independent of a numerical solver or a kernel
formula.

Since v_13(S(148))=1, an integral ratio would require v_13(S(k))>=1.
Thus at least one of 13,26,39 must be an actual child. Divisor closure
then forces 13 itself to be a child. This remains valid for either parity
and with the actual multiplicities.

Write its owning neighbor as m=13u, u>1. The cofactor u is itself a
proper divisor of m, so u<49.

For even k, m and u are odd. If u is prime it can be any odd prime below
49. If u is composite, choose its smallest prime q. Then u/q>=q>=3,
while the proper divisor 13u/q<49 forces u/q<=3. Hence u=q^2=9.
The cofactor list is exactly

    3,5,7,9,11,13,17,19,23,29,31,37,41,43,47.

Checking the other neighbor's proper-divisor bound retains exactly the
following 18 even roots:

    38,40,64,66,90,92,116,118,142,144,168,222,
    300,378,402,480,558,612.

Their 7-valuations, in that order, are

    -1,-1,1,-1,0,1,0,1,-1,-2,-1,-1,-2,-2,0,-1,-3,-1.

For odd k, m is even. Its proper divisor m/2<49 gives u<98/13, so the
positive even cofactor u is 2,4, or6. The remaining roots and coordinates
are:

| k | 25 | 27 | 51 | 53 | 77 | 79 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| v_13(S(k)) | 1 | 1 | 1 | 1 | 2 | 2 |
| v_7(S(k)) | -1 | 1 | 0 | -2 | 1 | 0 |

Every one of the 24 candidates has v_7(S(k))<=1, whereas
v_7(S(148))=3. Thus each candidate has a negative 7-coordinate in the
ratio. All other roots already fail its necessary 13-coordinate. Empty
child multisets give S(k)=1 and also fail the 13-coordinate.

### Scope of the conclusion

The stronger result rules out every unconditional attempt to replace
this particular actual denominator product by an integer multiple using
another actual denominator product with strictly smaller children.
It even allows the entire original child set to be changed.

But S(148)=120393/360448000 is not 1. The example therefore does **not**
refute a descent stated only for an actual hypothetical equality
S(n)=1, nor one that uses additional information about such an equality.
It identifies precisely why a hypothesis-independent replacement bridge
cannot be inserted into that argument.

## 4. A simpler elementary replacement obstruction at n=28

The author's later simplification is also correct and independently
checked here. At the actual H2 root n=28,

    A_28={3,9},    S(28)=81/80,    v_3(S(28))=4.

For d=2,...,8 the exact 3-coordinates are respectively

    0,1,0,-1,1,-1,-1.

Only d=3 and d=6 contribute positively, each by one. Neither index can
occur in both neighboring proper-divisor lists: gcd(k-1,k+1) divides 2.
Within either list every divisor occurs once. Thus every actual root
whose children are all below 9 satisfies v_3(S(k))<=2. Its ratio to
S(28) has strictly negative 3-valuation, for either parity and with no
child-retention condition. No candidate classification is needed.

This is a simpler failure of the same unconditional replacement bridge.
As before S(28) is not 1, so it does not refute a descent conditional on
an actual unit denominator product.

## Reproduction

```sh
python research/oeis-2026-12-01/a277439/principal_gap_review/audit_principal_gaps.py
```

The script separately checks scalar valuations, full prime-vector
valuations, exact rational reconstructions, primality, child multiplicities,
the cofactor classifications, and all stated candidate coordinates.
The computation is targeted to these two claims; it extends no previous
consecutive A277439 verification range.
