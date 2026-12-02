#!/usr/bin/env python3
"""Reproduce the fixed-cap sufficient-lemma falsification, stopping at first zero.

The frozen evaluator is used for discovery only. audit_minimal_support.py
independently checks the discovered zero by two exact methods.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
CAP = 500
SKIP = {
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
    53, 59, 61, 67, 71, 73, 127, 163, 257, 433, 487, 953,
    1093, 1459, 4327,
}


def main():
    path = HERE.parent/'prime_fourth_basis_track'/'targeted_probe.py'
    spec = spec_from_file_location('frozen_fourth_scalar', path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    eligible = [p for p in range(3, CAP+1, 2)
                if p not in SKIP and module.factor(p) == ((p, 1),)]
    rows = []
    for p in eligible:
        value, _ = module.coordinate(p)
        terms = [value(p**j) for j in (1, 2, 3)]
        rows.append({'p': p, 'terms': terms, 'F': sum(terms),
                     'states': value.cache_info().currsize})
        if not sum(terms):
            break
    saved = json.loads((HERE/'fourth_scalar_falsification.json').read_text())
    assert saved['predeclared_prime_cap'] == CAP
    assert saved['skip_previously_saved_parameters'] == sorted(SKIP)
    assert saved['eligible_parameter_count'] == len(eligible)
    assert saved['evaluated_rows'] == rows
    assert saved['stopped_at_first_zero'] == bool(rows and rows[-1]['F'] == 0)
    print(json.dumps({
        'cap': CAP, 'eligible_parameters': len(eligible),
        'evaluated_parameters': len(rows),
        'first_zero': rows[-1] if rows and rows[-1]['F'] == 0 else None,
        'saved_discovery_reproduced': True,
        'scope': 'A sufficient scalar lemma is false; no original interval scan.',
    }, indent=2))


if __name__ == '__main__':
    main()
