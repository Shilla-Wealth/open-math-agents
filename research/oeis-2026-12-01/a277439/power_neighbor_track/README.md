# Targeted power-neighbor counterexample attempt

Date: 2026-12-01.

**No counterexample was found.** This track deliberately looked for cancellation of the available prime witnesses, rather than merely extending a general numerical range. It found three new failures of the all-own-prime shortcut, one input where the two largest candidate primes both cancel, and an exact global formula that evaluates a chosen prime coordinate without factoring large recurrence indices.

These are finite searches and mathematical kernel identities. They do not prove A277439 for all n.

## Search definition and budgets

The principal targets are m=P^k with odd prime P<=5000, k>=4, m+1<10^18, and at least one of m-2,m+2 prime. For the corresponding n=m-1 or m+1, the other neighbor is prime, so

\[
\frac{n}{c(n)}=D(m)=\prod_{j=1}^{k-1}c(P^j).
\]

The k=3 case was omitted because the previously derived square-index valuation formula already gives v_P(D(P^3))>0.

There were206 eligible power cases. The bounded run processed the first160 in increasing m, using0.3 seconds and8000 expanded nodes per coordinate. It found103 own-prime obstructions, four own-prime cancellations, and53 own-coordinate budget limits. All four cancellations were excluded by another prime. A separate escalation checked the53 budget-limited cases and found a non-own prime obstruction in each. Thus all160 processed targets were excluded, while46 eligible power cases were not processed. The time and node limits are recorded in the summary JSON; a budget limit is never treated as evidence of a counterexample.

The implementation files are `power_neighbor_probe.py` and `escalate_budget_cases.py`. The raw records and summaries preserve failed or limited attempts as well as successful witnesses.

## 1. All-own-prime cancellation is not unique to 7^4

For a prime power m=P^k there is only one own-prime coordinate, v_P(D(m)). The search found:

| m | Own-prime term valuations v_P(c(P)),...,v_P(c(P^(k-1))) | Sum | Other witness |
|---|---|---:|---|
| 7^4=2401 | 1,1,-2 | 0 | v_43(D(m))=-2 |
| 17^6=24137569 | 1,2,-1,-22,20 | 0 | v_88741(D(m))=-2 |
| 953^4=824843587681 | 1,2,-3 | 0 | v_90821(D(m))=-2 |
| 4327^4=350548070339041 | 1,2,-3 | 0 | v_18718603(D(m))=-4 |

In every row m-2 is prime, so n=m-1 is an actual original-conjecture target where every prime dividing its composite neighbor gives a zero denominator valuation. The remaining displayed witness proves D(m)!=1.

The critical prime tests, own-coordinate zeros, and non-own witnesses were independently checked by `universal_kernel_review.py`. Its primality checks use exhaustive trial division, and its coordinate calculation uses the global kernel below, not the support-pruned large-index evaluator.

## 2. Multiple largest candidates can cancel

For m=3^22=31381059609, the other neighbor31381059607 is prime. At n=31381059608:

| Candidate prime | Nonzero valuations among c(3^j), 1<=j<=21 | Sum in D(3^22) |
|---:|---|---:|
| 42521761 | j=20:-2; j=21:+2 | 0 |
| 21523361 | j=16,...,21:-1,+1,-1,+1,-1,+1 | 0 |
| 797161 | j=13,...,21:-1,+1,-1,+1,-1,+1,-1,+1,-1 | -1 |

The first two are the largest primes in the candidate set; both fail as witnesses. The third succeeds. All three calculations were independently reproduced by the global kernel, and all three primes and the prime other neighbor were checked by trial division.

This is a real cancellation mechanism, not just an unsuccessful candidate search. In particular,

\[
3^{16}=2\cdot21523361-1,
\qquad 3^{13}=2\cdot797161+1.
\]

The alternating behavior follows from the universal identity in section4 below.

## 3. Exact global alias-band formula

Define C(a,b) for a>=1 and b an integer by

\[
C(a,b)=\mathbf1_{b=0}
-\sum_{\substack{q\mid\gcd(a,b-1)\\q\ge2}}
C\!\left(a/q,(b-1)/q\right)
-\sum_{\substack{q\mid\gcd(a,b+1)\\q\ge2}}
C\!\left(a/q,(b+1)/q\right).
\]

This terminates because every recursive quotient is at least2. It is symmetric in b, and C(a,b)=0 whenever |b|>=a.

For any prime p and n>=1, the exact global formula is

\[
\boxed{
v_p(c(n))=
\sum_{\substack{r\ge1\\p^r\le n}}
\;\sum_{\substack{a\ge1\\a(p^r-1)<n<a(p^r+1)}}
C(a,n-a p^r).
}
\]

Unlike the earlier unique-band lemma, this formula allows several possible a values and sums every prime-power source. No p^2>n restriction is needed.

### Proof argument

Expand the linear valuation recurrence into finite signed divisor paths. Every edge has x=qy+epsilon, q>=2, epsilon=+/-1. A path ending at t has n=Qt+B, where Q is the product of its quotients and |B|<Q; a zero-length path has Q=1,B=0. The terminal valuation is

\[
v_p(t)=\sum_{r\ge1}\mathbf1_{p^r\mid t}.
\]

Fix r and write a=Q(t/p^r), b=B. Then n=a p^r+b, |b|<Q<=a, which gives precisely the displayed support band. Splitting a path at its first edge gives q|a and q|(b-epsilon), hence the C recurrence. The direct term b=0 represents the zero-length path ending at a p^r.

Conversely, every C-path ending at offset0 reconstructs an actual divisor path to a positive multiple of p^r. Reconstructing upwards from a terminal at least2, x=qy+epsilon is strictly larger than y, and y is a proper divisor of x-epsilon. Thus no invalid paths enter the count. Each path with its chosen prime-power indicator has exactly one (r,a,b), so there is no double counting.

Only p^r<=n can contribute. Every inner band is finite, with exact endpoints

\[
\left\lfloor\frac n{p^r+1}\right\rfloor+1
\le a\le
\left\lfloor\frac{n-1}{p^r-1}\right\rfloor.
\]

### Independent executable checks

`universal_kernel_review.py` compared this formula with the original two indexed rational products, using Python Fraction, for n<=300 and every prime p<=31:3289 coordinate comparisons, all matching. It then independently verified every critical zero and nonzero coordinate in sections1-2.

The global formula has a practical limit: a small p and huge n can require too many band terms. The independent implementation enforces a20000-term cap per coordinate. This limit is explicit; exceeding it is not a mathematical conclusion.

## 4. An exact alternating family

For every r>=0,

\[
\boxed{C(2\cdot3^r,\pm3^r)=(-1)^{r+1}.}
\]

To prove it, put

\[
U_r=C(3^r,(3^r-1)/2),\qquad
V_r=C(3^r,(3^r+1)/2).
\]

The base values are U_0=1,V_0=0. For r>=1, the gcd recurrence permits only quotient3 in the relevant branch, giving U_r=-U_(r-1) and V_r=-V_(r-1). Hence U_r=(-1)^r and V_r=0. At (2*3^r,3^r), both relevant gcds permit only quotient2, so C=-U_r-V_r. Symmetry gives the negative-offset version.

Consequently, if q is a prime with 3^s=2q+epsilon, epsilon=+/-1, then

\[
v_q(c(3^{s+r}))=(-1)^{r+1}
\quad\text{whenever }3^{r+1}<q.
\]

The uniqueness condition follows from the earlier single-band argument: a=2*3^r, |b|=3^r and a+|b|<q. All earlier powers3^j, j<s, are less than q. Therefore, in the applicable range, the q-coordinate of D(3^k) is0 when k-s is even and-1 when k-s is odd. This explains the two long alternating rows in section2. It also shows why a largest candidate prime need not remain a witness as more powers are added.

## 5. Balanced-composite filter

The focused full-vector own-prime filter through m=200000 found only m=2401 with all its own-prime denominator coordinates zero. No unit D(m) occurred among those filtered candidates.

A separate parameter grid examined641 eligible m=P^2 Q>200000, with distinct odd primes, P^2<=50000, P*Q<=50000, Q<=P^2, and at least one of m±2 prime. The existing full vectors through50000 suffice because the proper divisors are P,P^2,Q,PQ. Forty-three cases had one vanishing own-prime coordinate, but none had both vanish. The largest eligible m was9543841. This is a restricted grid, not a contiguous verification through that number.

See `own_coordinate_filter_200000.json` and `balanced_grid_filter.json` for exact scope and results.

## Reproduction

The principal scripts require Python and SymPy. The selected universal-kernel review itself uses only the standard library, after the JSON search records exist.

```bash
python power_neighbor_probe.py --total-seconds 45 --max-cases 160 --case-seconds 0.3
python escalate_budget_cases.py
python universal_kernel_review.py
python own_coordinate_filter.py 200000
```

`balanced_grid_filter.py` additionally reads the saved50000-term full-vector checkpoint from the earlier probe. Its source path is explicit in the script.

## Unresolved frontier

No record here establishes c(n)=n at a non-twin input. The own-prime shortcut and the largest-candidate shortcut both have explicit failures, but additional prime coordinates still exclude every processed original target. The alias-band formula is an exact representation and a computational improvement; a proof that its full vector cannot vanish in the smooth-neighbor regime is still missing.
