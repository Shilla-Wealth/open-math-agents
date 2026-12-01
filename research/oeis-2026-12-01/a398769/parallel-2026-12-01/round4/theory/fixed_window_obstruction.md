# A barrier to every fixed-window monotone potential

## Status and purpose

This is an unrestricted elementary theorem about a proposed **proof method**.
It does not prove or refute OEIS A398769, and it does not prove or refute the
auxiliary inequality

\[
2v_3(A)\le s_{10}(A)-1
\qquad(A\text{ has only decimal digits }1,3).
\]

It rules out a natural attempted induction for that inequality: find a local
digit potential bounded by the digit sum on the target language, and make the
potential increase by at least 2 every time a number is multiplied by 3.
Increasing the width of the digit window cannot rescue this particular method.

The proof below uses only finite directed graphs, ordinary multiplication with
carry, and elementary estimates for the number of decimal digits. It does not
use an external analytic result, a numerical optimization hypothesis, or an
unproved claim about decimal digits of powers.

## Precise theorem

Fix an integer \(k\ge1\) and an arbitrary real weight \(w\) on words of
\(k+1\) decimal digits. Digits are read from the units digit toward the most
significant digit. For a positive integer \(n\), let

\[
F(n)=\sum_{i=0}^{m-k-1}w(d_i,d_{i+1},\ldots,d_{i+k})+E(n),
\tag{1}
\]

where \(n=\sum_{i=0}^{m-1}d_i10^i\) is its canonical decimal expansion and
\(E\) is any uniformly bounded real function. The sum is empty when \(m\le k\).
In particular, (1) allows arbitrary initial and terminal digit corrections,
and allows a bounded correction depending on the entire number.

Set

\[
D=\{n\ge1:n\equiv11,13,17,19\pmod {20}\}.
\]

Assume that, for a real constant \(\delta\),

\[
F(3n)-F(n)\ge\delta\quad(n\in D),
\tag{2}
\]

and that

\[
F(A)\le s_{10}(A)
\quad\text{for every multi-digit decimal word }A\text{ over }\{1,3\}.
\tag{3}
\]

**Then**

\[
\boxed{\delta\le\log_{10}3<1.}
\tag{4}
\]

In fact, the proof uses (3) only for arbitrarily long strings of 1s. It is
enough to impose that ceiling on odd-length strings of 1s, as appropriate
when keeping the original odd-length reduction. Consequently even a desired
uniform gain of 1 is impossible under the same normalization.

No lower bound on \(F\) is needed for this obstruction. For comparison, the
attempted valuation proof would also ask for \(F(n)\ge1\) on \(D\): applying
(2) to the successive 3-quotients of a target word would then give
\(F(A)\ge1+\delta v_3(A)\). The needed gain \(\delta=2\) contradicts (4).

The theorem applies to fixed-window additive potentials, not to all possible
finite-state or nonlocal arguments. It also does not rule out an inequality
whose multiplication hypothesis is restricted to a smaller, carefully
characterized set of actual 3-quotients of target words.

The constant in (4) is sharp for the stated class with arbitrary bounded
corrections. Take every window weight equal to 1 and choose the bounded
correction so that \(F(n)=\log_{10}n\). Then
\(F(3n)-F(n)=\log_{10}3\), and \(F(A)<\operatorname{length}(A)\le s_{10}(A)\).
Also \(F(n)>1\) on \(D\), whose least element is 11. Thus the obstruction is
not a failure to choose clever coefficients in the optimization.

## 1. The interior carry graph

Put \(B=10^k\). The graph has \(3B\) vertices \((x,c)\), where
\(0\le x<B\) is a block of \(k\) input digits and \(c\in\{0,1,2\}\) is the
carry entering its least significant end. Appending an input digit
\(d\in\{0,\ldots,9\}\) at the most significant end makes the input window

\[
X=x+Bd.
\]

Its output window is

\[
Y=(3X+c)\bmod(10B).
\]

After dropping the least significant input digit, the next vertex is

\[
x'=\lfloor x/10\rfloor+(B/10)d,
\qquad
c'=\left\lfloor\frac{3(x\bmod10)+c}{10}\right\rfloor.
\tag{5}
\]

Give the edge the real cost

\[
a(X,c)=w(\operatorname{digits}_{k+1}(Y))
       -w(\operatorname{digits}_{k+1}(X)),
\tag{6}
\]

where both digit blocks have the indicated fixed width, including zeros.
These are exactly the contributions of the interior digit windows to
\(F(3n)-F(n)\).

The graph is strongly connected. From any vertex, appending \(k+1\) zeros
reaches \((0,0)\). Starting there, append one digit chosen from \(0,4,7\) to
produce respectively the carry \(0,1,2\), then append the desired \(k\)-digit
block \(x\). This reaches any specified vertex \((x,c)\).

Every vertex is also reachable within an ordinary multiplication of a number
in \(D\): start with units and tens digits both 1, append enough zeros, and
use the preceding construction. Any finite path can be completed by appending
a leading digit 1. The input is then in \(D\), and its product by 3 has a
nonzero leading output digit. These fixed prefix and suffix choices handle
the canonical-expansion boundaries.

## 2. Every cycle has zero cost

First, every directed cycle has nonnegative cost. If a cycle had cost
\(a<0\), insert \(r\) repetitions of it between fixed reachable and terminating
paths from the preceding paragraph. The result is an integer \(n_r\in D\)
such that

\[
F(3n_r)-F(n_r)=ra+O(1).
\]

The error is bounded independently of \(r\), because only a fixed number of
boundary windows change and \(E\) is uniformly bounded. This contradicts (2)
as \(r\to\infty\).

Next, assign the same positive flow to every edge. Each vertex has ten
outgoing and ten incoming edges. For the incoming count, the removed digit
\(a\) and old carry \(c\) range over thirty possibilities, and
\(3a+c\) runs once through \(0,1,\ldots,29\); each new carry occurs ten times.
Thus this edge flow is stationary.

Its total cost is zero. Indeed, as \(X\) and \(c\) range over
\(0\le X<10B\), \(0\le c\le2\), the integer \(3X+c\) ranges once through
\(0,\ldots,30B-1\). Hence every output window \(Y\) occurs three times,
exactly as every input window \(X\) occurs three times. The two sums in (6)
cancel.

A finite stationary flow decomposes into directed cycles. All those cycles
have nonnegative cost, and the total is zero. Moreover, any specified simple
cycle can first be subtracted once from the positive integral edge flow;
the remaining flow is still nonnegative and stationary. Consequently that
specified cycle also has cost zero. Decomposing a general closed walk into
simple cycles proves

\[
\boxed{\text{Every closed walk in the interior carry graph has cost }0.}
\tag{7}
\]

## 3. Constant digit weights agree

Write \(c_d=w(d,d,\ldots,d)\). The following are constant carry cycles:

| Input digit | Carry in and out | Output digit |
|---|---:|---:|
| 1 | 0 | 3 |
| 3 | 0 | 9 |
| 3 | 1 | 0 |

Equation (7) gives

\[
c_0=c_1=c_3=c_9=:c.
\tag{8}
\]

Apply (3) to arbitrarily long strings of 1s. Equation (1) gives
\(F(11\cdots1)=(m-k)c+O(1)\), while their digit sum is \(m\). Therefore

\[
c\le1.
\tag{9}
\]

## 4. Circular digit sums and division of a repunit

For a length-\(L\) word \(u\), let \(\Psi_L(u)\) be the sum of \(w\) over
all \(L\) cyclic windows of width \(k+1\). For sufficiently large \(L\),
this differs from the ordinary interior-window sum only at the ends.

Whenever ordinary multiplication by 3 transforms two padded length-\(L\)
words with no carry leaving the most significant end, the input and output
carry sequence wraps with initial and terminal carry zero. It is a closed
walk in the graph. Equation (7) therefore shows that their cyclic sums
\(\Psi_L\) are equal.

For each integer \(t\ge1\), choose

\[
L=3^t,
\qquad
q_t=\frac{10^L-1}{3^t}.
\tag{10}
\]

This is an integer: the elementary lifting identity gives
\(v_3(10^{3^t}-1)=t+2\). Even divisibility alone suffices here; it follows
inductively by cubing \(10^{3^t}\equiv1\pmod {3^{t+2}}\).

Since \(10^L-1\equiv-1\pmod {20}\),
\(q_t\equiv-3^{-t}\pmod {20}\). The four residues \(-3^{-t}\) are exactly
\(11,13,17,19\). Thus \(q_t\) and every integer
\(3q_t,\ldots,3^tq_t\) lie in \(D\).

Pad each of these numbers to \(L\) digits. Every multiplication fits into
\(L\) digits, and the last word is the string of \(L\) nines. Repeated
application of (7) yields

\[
\Psi_L(q_t\text{ padded with leading zeros})=Lc.
\tag{11}
\]

Let \(m_t\) be the actual number of digits of \(q_t\), and let
\(h_t=L-m_t\) be the number of padded leading zeros. Both \(m_t\) and
\(h_t\) tend to infinity. Removing a run of \(h_t\) leading zeros removes
\(h_tc\) from the cyclic sum, with only a bounded number of windows at its
two ends affected. By (1), (8), and the boundedness of \(E\),

\[
F(q_t)=(L-h_t)c+O(1),
\qquad
F(10^L-1)=Lc+O(1).
\tag{12}
\]

The constants in these two errors depend on \(k,w,E\), but not on \(t\).

The digit-length inequalities applied to (10) give

\[
h_t=t\log_{10}3+O(1).
\tag{13}
\]

For example, \(|h_t-t\log_{10}3|\le1\) follows directly from
\(10^{m_t-1}\le q_t<10^{m_t}\) and
\(10^{L-1}\le10^L-1<10^L\).

## 5. The growth bound

Telescope (2) along the \(t\) multiplication steps in (10):

\[
t\delta\le F(10^L-1)-F(q_t)=h_tc+O(1).
\]

Divide by \(t\), let \(t\to\infty\), and use (9) and (13). This gives

\[
\delta\le c\log_{10}3\le\log_{10}3,
\]

which proves (4).

## Consequence for the open research question

A successful proof of the pure \(\{3,9\}\) branch cannot have all three of
these features simultaneously:

1. a sum of fixed-width local decimal weights, up to bounded corrections;
2. a digit-sum upper bound on the normalized \(\{1,3\}\) words;
3. a uniform gain of 2 under every multiplication by 3 in the specific closed
   domain \(D=\{11,13,17,19\}\pmod {20}\), which contains their successive
   3-quotients.

The theorem is a rigorous reason to stop increasing the window size in this
universal-potential approach. It leaves open nonlocal potentials, a sharper
description of the quotient domain, direct valuation arguments, and the
original conjecture itself.
