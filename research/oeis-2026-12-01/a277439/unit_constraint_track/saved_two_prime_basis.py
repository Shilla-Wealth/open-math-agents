#!/usr/bin/env python3
"""Exactly two previously saved simultaneous ordinary own-zero branches."""

from pathlib import Path
import json

from prime_basis_own_coordinate import coordinate


def main():
    rows = []
    for p, q in [(373649, 1933), (1622617, 6977)]:
        row = {"p": p, "q": q, "m": p * q * q, "coordinates": []}
        for r in (p, q):
            b, h = coordinate(r)
            terms = [b(d) for d in (q, p, q * q, p * q)]
            row["coordinates"].append({"target": r, "terms": terms,
                                       "sum": sum(terms),
                                       "value_states": b.cache_info().currsize,
                                       "source_states": h.cache_info().currsize})
        rows.append(row)
    first = rows[0]
    assert first["q"] ** 2 == 10 * first["p"] - 1
    lower = [1931, 387, 1868247]
    upper = [11, 3631, 34954943]
    assert lower[0] * lower[1] * lower[2] == first["m"] - 2
    assert upper[0] * upper[1] * upper[2] == first["m"] + 2
    assert min(lower + upper) > 1
    first["opposite_factor_witnesses"] = {"m_minus_2": lower, "m_plus_2": upper}
    assert [r["sum"] for r in rows[0]["coordinates"]] == [0, 0]
    assert [r["sum"] for r in rows[1]["coordinates"]] == [0, 4]
    output = {"scope": "Only two previously saved simultaneous ordinary own-prime cancellations; no new parameters.",
              "rows": rows}
    path = Path(__file__).with_name("saved_two_prime_basis_checks.json")
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
