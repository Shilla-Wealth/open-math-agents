# Independent review: local height failures and seven-band cancellation

1 December 2026. The arguments reviewed below are accepted with their
stated scopes. They are partial results and do not prove A277439.

## 1. The two local height failures and their H2 parent embeddings

Reviewed `../odd_root_pair_track/README.md`, section 4. Recomputing the
canonical rational values and reducing their complete prime-exponent
vectors in the integral basis gives

    t(9)=-2,       t(723)=24,      t(2170)=-3,
    t(165)=-23,    t(330)=10,      U(330)=-6.

Independently, T(2170)=19, U(2169)=22, and U(2171)=0. Thus the stated
identity t(2170)=19-22-0 is correct. The product c(165)c(330) has height
-13 and exact value 200301624539283456/2079233. The full c(2170) fraction
also agrees with the originating note. These are exact sign failures,
not floating-point estimates.

The even-L extension of the previously reviewed embedding is valid for
every even L>=4:

    n=L(2L-3)^2-1,
    n-1=(L-2)(2L-1)^2.

Both neighbors are composite. Every prime of the upper neighbor is at
most 2L-3, with square strictly below n+1; every prime of the lower
neighbor is at most 2L-1, with square strictly below n-1. This follows
from L>=4 and L-2>=2 and needs no primality of the displayed factors.
Every d>1 dividing L is a proper child of n+1.

At L=4340 and L=330, the roots are respectively 326760027859 and
142444169. Their requested bad children 2170 and {165,330} are indeed
selected. The factor identities and all strict square bounds were
checked independently. Neither large parent's canonical value was
computed. The consequence is a failure of childwise positivity even
inside odd H2 supports; it does not refute positivity of the full
paired H2 product.

## 2. Complete seven-band classification

Reviewed `../odd_root_pair_track/band_extension_review.md` in full. The
classification under

    n even, p>=11 prime, M=max A_n<7p, n+1<p^2

is correct: a zero p-coordinate has either empty individual coordinate
support or exactly {2p+epsilon,6p+3epsilon}, epsilon=+/-1, in the same
neighbor. This pair has individual coefficients -1,+1.

The audit checked all of the following mathematical points:

- No higher prime-power source occurs below 7p, and a>=8 cannot lie
  in an eligible strict band. The polynomial P_6 has odd coefficients
  -2 at +/-1 and +1 at +/-3. The thirteen listed positions are complete.
- Owning cofactors are odd and at least three. Their branch difference
  is exactly 0 or +/-2, and the strict root bound bounds every cofactor.
- A selected source forces p by divisor closure and cannot coexist
  with a noncentral position. The offset-three bound remains strict
  at p=11, where its numerator inequality has difference 6.
- Coefficients 2 and 4, and coefficients 4 and 6, cannot coexist.
  The relevant left coefficients are odd and nonzero. For coefficients
  2 and 6 the left coefficient is even, so the nonzero case has the
  stronger lower bound 2d. The remaining zero case forces r=3s,
  matching offsets, the same branch, and e=3d.
- Two positions in the same coefficient block cannot coexist. If
  their cofactors coincide, their offset difference is too large for
  a neighbor difference of two; otherwise the even cofactor difference
  has absolute value at least two.
- Every strict rational inequality is valid for p>=11. All six endpoint
  comparisons at p=11 were recomputed as exact Fractions.

Divisor closure then forces the lower member whenever 6p+/-3 is selected.
The remaining cases exhaust the listed positions and prove both
directions of the classification. No rational unit identity for the
two surviving terms is implied.

The uniform family n=9(2p+epsilon)+/-1 is valid for all primes p>=19.
The largest child bound M<7p and n+1<=18p+11<p^2 hold at the endpoint
19 as well as above it. Both members of the triple pair belong to the
displayed neighbor, so the other branch has no nonzero p-coordinate.
The family is not entirely asserted to lie in H2.

The automatic unit consequence for composite M>=2403 is also valid:
q<=sqrt(M) gives n+1<=M*sqrt(M)+2<M^2/49<p^2 for p>M/7. The stated
strict inequality proof has ample margin already at M=2403.

## 3. Exact independent reproduction

`review_adjacent_tracks.py` imports no originating odd-root or band
checker. It uses this track's separately written canonical rational
recurrence, complete valuation vectors, and integral basis elimination.
All selected rational values are reconstructed exactly from those vectors.
It saves `adjacent_tracks_review_checks.json` and verifies only the
declared local terms, embeddings, inequalities, and three band roots.

At (n,p)=(64,11), only child 21 has nonzero coefficient, equal to -1.
At (350,19), the nonzero children are 39 and 117 with coefficients
-1,+1. At (568,31), they are 63 and 189 with coefficients -1,+1. The
last exact full product is

    S(568)=223090659596439693513/11032761073664000000,

agreeing with the originating certificate and different from one.
This independently confirms the decisive failure of an empty-support
rule beyond five bands and the sharper seven-band statement.

No parameter range, repair pool, or original-conjecture scan was expanded.
