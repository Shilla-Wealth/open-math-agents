# Independent review of the auxiliary-prime basis cancellation track

2 December 2026. **Accepted as a written theorem and exact fixed-case
certificate, with the original conjecture still open.** No new Lean
verification is claimed.

Reviewed source:
`README.md`.
The reviewer independently checked the mathematical deductions, inspected
the standard-library audit and Lucas verifier, and reran both programs in
a separate directory. All non-timing outputs exactly matched the saved
audit. This is a rerun and review of the independently designed audit
algorithm, not a claim to have written a third complete evaluator.

## 1. Auxiliary-prime theorem

Assume odd primes `r,p,q`, `q<p`, and `q²+1=2rp`.

### The inequality q>2r is valid

If `q<=2r`, oddness gives `q<=2r-1`. Then
`q²+1<=2rq-q+1<2rq`, whereas `2rp>2rq`, contradiction.
Thus `q>2r` and `p>2r`. In particular the primes `r,p` are distinct
and each of `2,r,2r` is below `p`.

### The lower neighboring divisor product has exactly one possible child

Put `R=2rp-2`. Since `2r<=p-1`,
`R<=p²-p-2<p²-1`. A contracted path from `d=R/k`, `k>=2`, to a source
`t` divisible by `p` has

`d=Qt+B`, `|B|<=Q-1`, and therefore `kQ<=p`, `|kB|<=p-k`.
Also `kB=-2 (mod p)`.

For `k>2`, the representative `p-2` is above the permitted upper bound,
and `-p-2` is below the lower bound. The sole possible representative is
`-2`, which cannot be divisible by `k>2`. Thus only the quotient-two
child `rp-1` can contribute. At `k=2`, the additional representative
`p-2` would be odd and hence cannot equal `2B`; this also confirms that
the exception introduces no omitted residue branch.

### The value at rp-1 is exactly minus one

Write the source as `t=jp`. The support inequality at `x=rp-1` forces
`Qj=r`: coefficients below `r` are too small and coefficients above
`r` are too large because `p>r`.

Primality of `r` leaves either `Q=1,j=r`, an impossible empty path with
nonzero offset, or `Q=r,j=1`. The latter is a one-edge path because
the product of all edge multipliers is prime. A positive factor-prime
edge has multiplier `hk` with `h,k>=2`, so cannot occur. The only
remaining path is the original edge `rp-1=r*p-1`, with coefficient
minus one and terminal source `p` of weight one.

Its starting node is even and greater than two, so a prime-index stop
cannot cut it. No positive-edge multiplicity or higher source weight
has been lost: no positive edge is possible, and the only terminal is
the prime `p`, not a composite multiple. Therefore
`b_p(rp-1)=-1` and `B_p(D(2rp-2))=-1`.

### The upper neighboring product and the final sum are exact

The proper divisors greater than one of `2rp` are exactly
`2,r,2r,p,2p,rp`. The first three have coordinate zero by triangularity.
The other three have coordinate one: the ordinary integer source has
one `p` factor, all other source-prime weights are zero, and the
neighboring divisor coordinates vanish by the already reviewed
`R<=p²-1`, `R=±1 (mod p)` closure lemma. All required size bounds hold
because `p>2r`. Hence `B_p(D(2rp))=3`.

The source at `q²` has coordinate zero since `q<p`, yielding
`b_p(q²)=0-(-1)-3=-2`. Finally `pq±1<=p²-1` because the distinct odd
primes satisfy `q<=p-2`, so the same closure lemma gives `b_p(pq)=1`.
The four proper children of `pq²` are exactly `q,p,q²,pq`, with
coordinates `0,1,-2,1`. Their sum is zero.

The general theorem is sound and is not contingent on the large numerical
certificate.

## 2. Residue restriction and H2 qualification

The claim `r=1 (mod4)` is correct: modulo `r`, the nonzero residue `q`
has square minus one, hence has multiplicative order four. The manuscript
could add this one-sentence justification, but no correction is required.

For `r=2` or `13 (mod15)`, `r` is coprime to both three and five.
Since `p,q>5`, reduction of `q²+1=2rp` modulo five excludes `q²=4`
and forces `q²=1`, `p=r^(-1)`. Modulo three it likewise forces
`q²=1`, `p=r^(-1)`. The claimed lower/upper divisibilities by three
and five follow in the stated order. The opposite numbers exceed both
the corresponding small prime and its square, so neither is prime nor
a prime square.

The final H2 inference is valid using the previously established
semiprime restriction: a distinct-prime semiprime neighbor is H1, and
the only possible H2 semiprime neighbor is a lower prime square.
Therefore a nonprime nonsquare opposite neighbor in H2 must carry
additional proper composite children. This does not exclude that larger
support.

## 3. Fixed actual H2 root and surviving witness

The exact data are

- `r=89`, `q=103651`, `p=60356909`;
- `m=p*q²=648446250537745109`;
- `n=m+1=648446250537745110`;
- upper neighbor `Q=m+2=648446250537745111`, prime.

The audit verifies `q²=178p-1`, `p>q>178`, and both `p²<Q`, `q²<Q`.
The only composite neighbor is `pq²`, so this is H2. The upper prime
contributes no proper-divisor factors. The exact own-basis columns are

| Selected child | B_p | B_q |
| ---: | ---: | ---: |
| q | 0 | 1 |
| p | 1 | 0 |
| q² | -2 | 2 |
| pq | 1 | -3 |
| Sum | 0 | 0 |

All selected children are below `Q`, so their `B_Q` coordinates are zero
by triangularity as well. The stated simultaneous own-basis detector
failure is therefore established with its prime-opposite H2 condition.

The external prime `R=446860998197` satisfies `pq=14R+1`. The first
three selected children are below `R` and have ordinary `R`-valuation
zero. The fourth has valuation minus two, agreeing with the exact
large-prime coefficient at multiplier 14. Thus `v_R(S(n))=-2`.
The identity `n=(14R+1)q+1` gives `n mod R=q+1=103652`, so
`v_R(c(n))=2` and `v_R(n)=0`. This rigorously excludes an original
counterexample. The even external coordinate by itself establishes no
squareclass result, as the manuscript correctly states.

## 4. Implementation and primality audit

The trial-division sieve extends through
`isqrt(max(selected children)+1)=2501210`. Every integer factored by the
canonical dependency evaluation is at most this original maximum plus
one; recursive child indices strictly decrease. Consequently the sieve
contains every possible trial prime required to prove the factorizations.
The asserted factor products, complete trial division, and final residual
rule are sufficient; there is no probable-prime assumption here.

The basis evaluator implements the ordinary-prime weight identity and
then subtracts the full canonical child sum. Its only cutoff is
triangularity below the selected basis prime. At a prime index the two
child sums cancel algebraically, so the defining prime-basis value is
recovered without a potentially incorrect explicit prime-node stop.
All source-prime multiplicities are retained as the exponents in the
factorization. The two own columns are evaluated separately.

The recursive Lucas verifier checks a complete factorization of each
`N-1` into already verified primes, a full modular power equal to one,
and the required gcd condition for each distinct factor. Its induction
starts at two. The 29-node certificate verifies all five requested roots,
including the large opposite prime and the external witness. The gcd
conditions imply order `N-1` modulo each prime divisor of `N`, forcing
that divisor to be `N` itself. Thus primality is unconditional.

Fresh reruns reproduced:

- 57,662 value states and 2,318 prime-weight states for the p column;
- 424,155 value states and 32,888 prime-weight states for the q column;
- 401 value states for the external ordinary coordinate;
- 616,730 exact integer factorizations shared by the audit;
- exactly the displayed columns and external valuation.

The rerun took approximately 10.9 seconds. All fields other than elapsed
time were compared with the original audit and were identical.

Original independently rerun executable SHA-256 values (see the subsequent
addition review below for the current audit script):

```text
independent_audit.py
445b0eb40fc0d48ce04529858b829cf70d84066dcc24ee4a2c164e8adecd332e

verify_prime_certificate.py
2a864d257249c5273257c8d9e9c5f16a8bc5ff30a42f9552ad7355496cc053f8

prime_certificate.json
ca53f34e8b2371b63b54f6dccea964d55f7bd33ebe2acb782019ccff2d589cdc
```

The repeated audit is retained in the reviewer's temporary
`global_basis_review_run/independent_audit.json`. It need not be duplicated
in the final research commit because the substantive outputs match the
original exactly. The manuscript's scope statements are accurate: these
are a written general theorem and an exact detector-failure certificate,
not a proof or counterexample for the original conjecture and not a new
consecutive verification interval.


## 5. Subsequent ordinary-coordinate addition rechecked

The final audit script has SHA-256
`25cf89166596579166b879504a018b49153584ddf3229138b4ffefb5fff6e381`.
An exact diff against the reviewed version above shows only six added
lines, after the basis loop, that compute, assert, and save the ordinary
own-prime columns using the already reviewed `ordinary` evaluator. No
factorization, primality, basis evaluator, existing assertion, or external
witness computation changed.

The reviewer inspected this addition and reran the complete updated audit
in the separate review directory. All non-timing outputs exactly match
the current saved audit, including the new ordinary columns:

- at p: `(0,1,-2,1)`, summing to zero;
- at q: `(1,0,2,-5)`, summing to minus two.

The updated script is accepted. These extra rows clarify that the
ordinary q-coordinate still detects this example; simultaneous vanishing
was proved for the own **prime-basis** coordinates, not for the ordinary
own-prime valuations. The earlier source hash is retained above to make
the review history explicit; the hash in this section identifies the
final reviewed audit script. The primality verifier and certificate
hashes are unchanged.
