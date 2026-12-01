# A277439: exact large-prime valuation lemma

Date: 2026-12-01. The obstruction asserted here is now checked in
`LargePrime.lean`, including the equality boundary, using a shorter
divisor-count induction. The exact closed-form formula and path expansion
in this note have not themselves been formalized in Lean.

Write

\[
c(n)=\frac{n}{D(n-1)D(n+1)},\qquad
D(m)=\prod_{\substack{d\mid m\\1<d<m}}c(d),\qquad c(1)=1.
\]

All c(n) are positive rationals, by strong induction. For a prime p write e_p(n)=v_p(c(n)).

## The lemma

Let p be an odd prime, 2 <= k <= p-1, and epsilon in {-1,+1}. Write k=2^a u with u odd, and let tau(u) count positive divisors of u. Then

\[
e_p(kp+\varepsilon)
=-\left((\lfloor a/2\rfloor+1)\tau(u)-\mathbf 1_{2\mid a}\right)<0.
\]

Consequently, if n>2 and a composite neighbor n-1 or n+1 has a prime divisor p satisfying p^2>n+1, then c(n) != n. Indeed that neighbor is kp with 2<=k<p, the displayed valuation is negative, whereas p does not divide n.

## Proof by expanding the linear recurrence

The rational recurrence gives

\[
e_p(t)=v_p(t)-\sum_{\substack{d\mid t-1\\1<d<t-1}}e_p(d)-\sum_{\substack{d\mid t+1\\1<d<t+1}}e_p(d).
\]

Each edge from t to d is uniquely labelled by t=q d+delta, with integer q>=2 and delta in {-1,+1}. The two signs must be retained as distinct edges if the same child occurs in both products. Every edge strictly decreases the index. Fully expanding the recurrence therefore gives a finite sum over paths, with each length-r path contributing (-1)^r v_p(terminal index).

For a path from n to t, with quotients q_1,...,q_r and signs delta_1,...,delta_r,

\[
n=Qt+B,\quad Q=q_1\cdots q_r,\quad
B=\delta_1+q_1\delta_2+\cdots+(q_1\cdots q_{r-1})\delta_r.
\]

The radix bound gives 0<|B|<=Q-1: the largest summand dominates all preceding summands in absolute value. Thus n>=Q(p-1)+1 if p divides t.

Now take n=kp+epsilon with 2<=k<=p-1. Every p-divisible terminal index is below p^2 and has valuation 1. When epsilon=-1, the preceding bound implies Q<=k. When epsilon=+1 and k<=p-2, it again implies Q<=k. In the remaining case epsilon=+1,k=p-1 it gives Q<=p. But Q=p is impossible: since p is prime and each quotient is >=2, Q=p forces a one-edge path, B=+/-1, and t>=p, inconsistent with n=p^2-p+1. Hence Q<=k<p in every case.

Since B is congruent to epsilon modulo p and |B|<=Q-1<=p-2, it follows that B=epsilon. Therefore Q(t/p)=k.

The condition |B|=1 forces q_1=...=q_{r-1}=2, delta_1=...=delta_{r-1}=-epsilon, and delta_r=epsilon. This follows by repeatedly writing B=delta_1+q_1 B_tail, where B_tail is a nonzero integer: |B|=1 forces q_1=2, B_tail=B and delta_1=-B.

For length r=s+1, the remaining quotient q_r is any divisor >=2 of k/2^s. Conversely every such quotient gives a valid decreasing recurrence path, with terminal index p*k/(2^s*q_r)>=p. Hence the number of length-(s+1) paths ending at a p-divisible index is

\[
\tau(k/2^s)-1
\]

when 2^s divides k, and is zero otherwise. Since p does not divide the root n, the zero-length contribution is zero. Consequently

\[
e_p(kp+\varepsilon)=-\sum_{s=0}^{a}(-1)^s(\tau(k/2^s)-1).
\]

As tau(k/2^s)=(a-s+1)tau(u), evaluating the finite alternating arithmetic sum gives the stated formula. Positivity of the bracket is immediate: if a is odd it is >=1; if a>=2 is even it is >=1; and if a=0 then u=k>=3 so tau(u)>=2.

## Scope and obstruction

This proves a substantial special case, not the full conjecture. It leaves n for which every prime divisor of each composite neighbor is at most sqrt(n+1). Such neighboring smooth numbers genuinely occur. For example n=26 has composite neighbor25; its prime5 fails p^2>27, and v_5(D(25)D(27))=0. A proof using only the largest prime factor of the composite neighbors also fails in other examples.

## Independent exact computation

The formula was compared with full prime-exponent recurrence vectors for all 63,091 applicable triples (p,k,epsilon) with kp+epsilon<=50,000. Every case matched. This is supplementary evidence; the argument above is intended as the proof.

The broader scalar-valuation scan through n=10,000,000 found 455 non-twin inputs with v_2(n/c(n))=0, and 1,915 with v_3(n/c(n))=0, with no common inputs. Thus it verifies the original equivalence on that finite range using the sufficient condition that at least one of these two valuations is nonzero. The universal two-valuation implication remains an unproved conjecture.

An independent direct Fraction implementation of the original two indexed rational products agrees with every computed v_2(c(n)),v_3(c(n)),v_2(n/c(n)),v_3(n/c(n)) for 2<=n<=2,000. See crosscheck.py and crosscheck_results.json.

## Failed simple invariants

- c(n)<=n is false: c(20)=320/7.
- Odd n always have v_2(c(n))<=0 is false; first counterexample35, c(35)=70/1377 and v_2=1.
- Odd n always have nonzero v_2(c(n)) is false; first counterexample29, c(29)=29/1575.
- Prime factors of n always have positive valuation in c(n) is false: v_5(c(85))=-1.
- A single fixed valuation detects every non-twin input is false for both p=2 and p=3; CSV files record the exceptions through10,000,000.
