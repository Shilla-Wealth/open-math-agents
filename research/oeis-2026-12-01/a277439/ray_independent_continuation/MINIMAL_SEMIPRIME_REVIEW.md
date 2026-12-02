# H2 semiprime exclusion for the remaining two-child configurations

**Accepted, with a stronger arithmetic proof in the remaining cases.**
The statement concerns hypothetical **even, non-twin unit roots** after the
previous prime-basis cube and repeated-largest-prime exclusions. It does not
assert that every H2 root with two composite children has a prime opposite
neighbor.

Here a child is a proper divisor greater than one of either neighbor, with
the two neighbor branches retained. H2 means that every prime divisor of
each composite neighbor has square strictly below `n+1`; a prime neighbor
is exempt. For the even roots considered here both neighbors are odd.

## 1. A semiprime neighbor in H2 must be the lower prime square

Suppose a neighbor `m` is semiprime. If `m=r*s` for distinct odd primes
`r<s`, then

\[
s^2-m=s(s-r)\ge 10.
\]

Since `m` is either `n-1` or `n+1`, this contradicts `s^2<n+1`.
Thus `m=r^2`. It cannot be the upper neighbor because H2 is strict:
`r^2=n+1` would be forbidden. Hence

\[
m=n-1=r^2.
\]

The upper neighbor is therefore the composite-bearing branch in the
remaining two-child configurations.

## 2. The fourth-power configuration is impossible

If that upper branch is `p^4`, then

\[
p^4=r^2+2.
\]

Both `p^4` and `r^2` are odd squares and hence are one modulo eight.
They cannot differ by two. No basis calculation is needed.

## 3. The `p*q^2` configuration with `q<p` is impossible

Suppose instead

\[
pq^2=r^2+2,\qquad q<p
\]

for distinct odd primes `q,p` and an odd prime `r`.

If `r=3`, the equality becomes `pq^2=11`, which is impossible. If also
`q` were different from three, both squares would be one modulo three;
then `p=3`, contradicting `q<p`. Consequently `q=3`.

Now the upper branch is `9p`. H2 at the prime `p` gives

\[
p^2<9p,\qquad 3<p<9,
\]

so `p` is five or seven. But reducing `9p=r^2+2` modulo eight gives
`p=3 (mod 8)`, ruling out both values. Thus this configuration is
arithmetically impossible under H2.

This proves the proposed exclusion more strongly than the suggested
coordinate computation. That alternative computation is also correct:
`B_p(D(9p))=2+B_p(c(9))`, with `B_5(c(9))=-1` and all other `p>3`
coordinates of `c(9)` zero. The arithmetic proof makes it unnecessary.

## 4. Exact consequence and boundary of the statement

The previous support classification shows that a hypothetical even non-twin
unit with exactly two composite children must have one neighbor of the form
`p^4` or `p*q^2` with `q<p`, and an opposite neighbor that is prime or
semiprime. The preceding argument eliminates the semiprime option **under
H2**. Consequently any such hypothetical H2 unit must have a **prime
opposite neighbor**.

This does not eliminate the remaining prime-opposite configurations, nor
does it prove the unrestricted A277439 conjecture.

The order restriction `q<p` and the already-established basis exclusions
must not be omitted. For example, `n=362` has H2 neighbors

\[
361=19^2,\qquad 363=3\cdot11^2.
\]

Its two composite children are `33` and `121`; the opposite branch really
is semiprime. This is the repeated-**largest**-prime configuration, already
excluded as a unit by the earlier basis theorem. It is not one of the
remaining `p*q^2` cases with `q<p`. Thus the new conclusion is about the
remaining hypothetical unit supports, not the existence of actual H2
semiprime configurations.
