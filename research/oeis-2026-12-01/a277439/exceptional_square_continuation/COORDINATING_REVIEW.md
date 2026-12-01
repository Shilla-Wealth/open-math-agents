# Independent coordinating review of the highest-source theorem

The coordinating agent independently checked the written proof in
`README.md`, including every parameter guard and every omitted alias.
The result is a valid written consequence of the existing global source
identity and kernel support lemmas. It is not a proof of the exceptional
family's full noncancellation and is not a new Lean compilation.

For `r≡3 (mod4)`, the least parameter is r=3 and t=2^r>=8. At Q=2t,
the two strict inequalities exclude every coefficient outside A-2,...,A+2,
where A=9t/2-3. Both outer coefficients are odd and their offsets exceed
the odd support bound. The central gcd branches give exactly
`C(3w,2)=-C(w,1)=tau(w)-1` for w=3t/2-1. No primality assumption on w
or on 3t-1 is needed.

The adjacent branches reduce to gcds dividing 25,43,1,19. The residue
arguments exclude those possibilities exactly: r≡3 (mod4) excludes 5;
`2^14=1 mod43` and `20^14=36 mod43` exclude 43; and odd r with
`2^9=-1 mod19`, `11^9=1 mod19` excludes 19. There is no unchecked
assertion about a factorization of a growing parameter.

At Q=4t the possible aliases are precisely confined to two consecutive
indices. The odd one vanishes by the odd support bound. For r=3 the
other offset already exceeds its coefficient; for r>=7 that coefficient
has 2-adic order exactly one, giving the stated stronger support bound.
This explicit r=3 separation is necessary and was retained.

For 8t<=Q<=t², Q divides t² and the distance to a multiple is at least
2t+2, whereas every eligible coefficient would be below 9t/8. For
Q>t² the only remaining possible powers are 2t²,4t²,8t²; their minimum
distance is t²-6t+2>=18 and the coefficient would be below 5. These
arguments cover every higher dyadic source, not a fixed numerical prefix.

The r=1 calculation is separate. For a prime exceptional parameter
3*2^r-1>5, r≡1 (mod4) is impossible because it makes that integer a
multiple of 5. Thus the theorem's scope covers all exceptional prime
parameters together with the directly excluded r=1 case.

The coordinator also reran `verify_sources.py` successfully. Its four
complete source vectors, two rational auxiliary failures, and r=43 short
certificate check the claimed arithmetic scopes. These tests supplement
the general written argument; they do not prove the missing lower-source
bound. In particular the exact remaining requirement is

    L_r != 2-tau(3*2^(r-1)-1),

where `L_r=sum_(1<=j<=r) F_(2^j)(n)`. No sign, parity, or nonvanishing
claim for this unbounded aggregate is approved by this review.
