"""Exact identities underlying unrestricted limits of norm certificates.

This checks representative integer identities; their arbitrary-position
and arbitrary-modulus extension is the algebraic proof in
unrestricted_obstructions.md. It is not an A398769 proof.
"""
import json
from pathlib import Path

binary_coefficients = [10,-11,1]
assert sum(binary_coefficients) == 0
assert sum(c*10**i for i,c in enumerate(binary_coefficients)) == 0
binary_centered = [2*c for c in binary_coefficients]
assert sum(x*x for x in binary_centered) == 888

one_hot = [-1,3,-2]
assert sum(one_hot) == 0
assert sum(c*d for c,d in zip(one_hot,[3,7,9])) == 0
opposite_pair = [2*c for c in one_hot]+[-2*c for c in one_hot]
assert sum(x*x for x in opposite_pair) == 112
assert all(opposite_pair[i]+opposite_pair[3+i] == 0 for i in range(3))

suffixes = {}
current = 0
for r in range(1,10):
    extensions = [d*10**(r-1)+current for d in [3,5,7,9]
                  if (d*10**(r-1)+current)%5**r == 0]
    if r <= 8:
        assert len(extensions) == 1
        current = extensions[0]
        suffixes[r] = str(current)
    else:
        assert extensions == []
assert int(suffixes[7]) == 43*5**7
assert int(suffixes[8]) == 239*5**8
assert 10**6 < 5**9 < 10**7

result = dict(binary_carry_coefficients=binary_coefficients,
              binary_centered_squared_norm=888,
              one_hot_digit_coefficients=one_hot,
              opposite_pair_centered_squared_norm=112,
              unique_five_adic_suffixes=suffixes,
              ninth_extension_exists=False,
              original_target_proved=False)
Path("lattice-barriers-and-suffixes.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
