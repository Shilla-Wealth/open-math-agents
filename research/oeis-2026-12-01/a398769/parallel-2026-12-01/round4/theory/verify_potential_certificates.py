#!/usr/bin/env python3
"""Check all saved potential LP certificates using only standard-library arithmetic.

The model builders also use only the standard library until a solver is called.
No numerical optimizer, NumPy, SciPy, or SymPy is invoked by this verifier.
Finite sample checks audit the encoding; they are not the mathematical scope
of the rational primal/dual certificates or of the separate all-window proof.
"""
from __future__ import annotations

from collections import Counter, deque
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from synthesize_pair_potential import build as build_pair
from synthesize_context_potential import build as build_context


HERE = Path(__file__).resolve().parent
CERTIFICATES = (
    'pair_potential_coprime10.json',
    'pair_potential_negative_mod20.json',
    'context_potential_memory2_coprime10.json',
    'context_potential_memory2.json',
)


def digits(n):
    return tuple(int(d) for d in reversed(str(n)))


def potential(n, weights, memory):
    ds = digits(n)
    if memory == 1:
        result = weights.get(f'edge:-1:{ds[0]}', Fraction())
        result += sum((weights.get(f'edge:{a}:{b}', Fraction())
                       for a, b in zip(ds, ds[1:])), Fraction())
        return result + weights.get(f'terminal:{ds[-1]}', Fraction())
    ctx = ()
    result = Fraction()
    for digit in ds:
        result += weights.get(f'edge:{ctx}:{digit}', Fraction())
        ctx = (ctx + (digit,))[-memory:]
    return result + weights.get(f'terminal:{ctx}:{ds[-1]}', Fraction())


def verify_certificate(filename):
    data = json.loads((HERE / filename).read_text())
    memory = data.get('memory', 1)
    if memory == 1:
        model, di, states = build_pair(data['domain'])
    else:
        model, di, states = build_context(memory, data['domain'], data['multiplier'])
    assert len(model.names) == data['variables']
    assert len(model.rows) == data['inequalities']
    assert len(states) == data['growth_states']
    weights = {n: Fraction(v) for n, v in data['rational_solution'].items()}
    assert all(name in model.index for name in weights)
    primal = [weights.get(name, Fraction()) for name in model.names]
    for row, bound in zip(model.rows, model.bounds):
        assert sum((coefficient * primal[i] for i, coefficient in row.items()),
                   Fraction()) <= bound
    dual = [Fraction() for _ in model.rows]
    seen = set()
    for entry in data['dual_certificate']:
        i = entry['index']
        assert i not in seen and 0 <= i < len(model.rows)
        seen.add(i)
        assert entry['label'] == model.labels[i]
        dual[i] = Fraction(entry['weight'])
        assert dual[i] >= 0
    total = [Fraction() for _ in model.names]
    upper = Fraction()
    for y, row, bound in zip(dual, model.rows, model.bounds):
        upper += y * bound
        for i, coefficient in row.items():
            total[i] += y * coefficient
    assert all(value == (1 if i == di else 0) for i, value in enumerate(total))
    assert upper == primal[di] == Fraction(data['rational_delta'])
    assert upper == Fraction(data['exact_delta_upper_bound'])

    domain = ((lambda n: n % 20 in (11, 13, 17, 19))
              if data['domain'] == 'negative_mod20'
              else (lambda n: n % 10 in (1, 3, 7, 9)))
    arithmetic_checks = 0
    for n in range(1, 10000):
        if domain(n):
            assert potential(n, weights, memory) >= 1
            assert potential(3*n, weights, memory) - potential(n, weights, memory) >= upper
            arithmetic_checks += 1
    target_checks = 0
    for length in range(1, 11):
        for ds in product((1, 3), repeat=length):
            n = sum(d * 10**i for i, d in enumerate(ds))
            if domain(n):
                assert potential(n, weights, memory) <= sum(ds)
                target_checks += 1
    return {
        'file': filename,
        'sha256': sha256((HERE / filename).read_bytes()).hexdigest(),
        'variables': len(model.names),
        'inequalities': len(model.rows),
        'exact_primal_passed': True,
        'exact_dual_passed': True,
        'exact_optimum': str(upper),
        'nonzero_dual_rows': len(seen),
        'sample_integer_multiplications_checked': arithmetic_checks,
        'sample_target_words_checked': target_checks,
    }


def check_interior_graph(k):
    """Independent implementation of equations (5) and (6) in the human proof."""
    base = 10**k
    indegrees = Counter()
    input_counts, output_counts = Counter(), Counter()
    adjacency = {}
    for x in range(base):
        for carry in range(3):
            successors = []
            for digit in range(10):
                window = x + base * digit
                output = (3 * window + carry) % (10 * base)
                nxt = (x // 10 + (base // 10) * digit,
                       (3 * (x % 10) + carry) // 10)
                successors.append(nxt)
                indegrees[nxt] += 1
                input_counts[window] += 1
                output_counts[output] += 1
            adjacency[(x, carry)] = successors
    assert len(indegrees) == 3*base
    assert set(indegrees.values()) == {10}
    assert len(input_counts) == len(output_counts) == 10*base
    assert set(input_counts.values()) == set(output_counts.values()) == {3}
    todo = deque([(0, 0)]); reached = {(0, 0)}
    while todo:
        state = todo.popleft()
        for nxt in adjacency[state]:
            if nxt not in reached:
                reached.add(nxt); todo.append(nxt)
    assert len(reached) == 3*base
    # Directly verify the three constant cycles used to identify c_0,c_1,c_3,c_9.
    repunit = (base-1)//9
    for digit, carry, output in ((1, 0, 3), (3, 0, 9), (3, 1, 0)):
        x = digit * repunit
        window = x + base*digit
        nxt = (x//10 + (base//10)*digit, (3*(x%10)+carry)//10)
        assert nxt == (x, carry)
        assert (3*window+carry) % (10*base) == output*((10*base-1)//9)
    return {'memory': k, 'vertices': 3*base, 'edges': 30*base,
            'uniform_stationary_flow_checked': True,
            'uniform_input_output_windows_checked': True,
            'reachability_checked': True, 'constant_cycles_checked': True}


def check_repunit_construction():
    rows = []
    for t in range(1, 8):
        length = 3**t
        numerator = 10**length-1
        assert numerator % (3**t) == 0
        quotient = numerator//(3**t)
        assert quotient % 20 in (11, 13, 17, 19)
        assert all((quotient*3**j) % 20 in (11, 13, 17, 19) for j in range(t+1))
        actual_length = len(str(quotient))
        removed = length-actual_length
        lower = Fraction(10**(removed-1)) if removed >= 1 else Fraction(1, 10)
        upper = 10**(removed+1)
        assert lower < 3**t < upper
        rows.append({'t': t, 'padded_length': length, 'actual_length': actual_length,
                     'removed_leading_zeros': removed, 'exact_digit_length_bounds_passed': True})
    return rows


def check_explicit_pair_witness():
    correction = {i+1: value for i, value in enumerate((0, 1, 2, 2, 2, 3, 3, 3, 4))}
    # Every possible (extra length, new leading digit), derived from the
    # interval [3*a,3*(a+1)) for a leading digit a.
    transitions = {
        1: ((0, 3), (0, 4), (0, 5)),
        2: ((0, 6), (0, 7), (0, 8)),
        3: ((0, 9), (1, 1)),
        4: ((1, 1),), 5: ((1, 1),),
        6: ((1, 1), (1, 2)),
        7: ((1, 2),), 8: ((1, 2),), 9: ((1, 2),),
    }
    minimum = min(5*extra+correction[new]-correction[old]
                  for old, successors in transitions.items() for extra, new in successors)
    assert minimum == 2
    assert correction[1] == 0 and 0 <= correction[3] <= 10
    return {'leading_digit_corrections_in_fifths': [correction[d] for d in range(1, 10)],
            'exact_minimum_gain': str(Fraction(minimum, 5)),
            'all_leading_digit_transition_bounds_passed': True}


def main():
    output = {
        'status': 'all exact checks passed',
        'scope': ('LP optima are exact rational certificates. Graph and repunit samples audit '
                  'the implementation of the separate unrestricted human proof; the samples '
                  'do not themselves prove that theorem or A398769.'),
        'certificates': [verify_certificate(name) for name in CERTIFICATES],
        'carry_graph_checks': [check_interior_graph(k) for k in (1, 2, 3)],
        'repunit_checks': check_repunit_construction(),
        'explicit_pair_witness': check_explicit_pair_witness(),
    }
    path = HERE/'potential-certificate-verification.json'
    path.write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({'status': output['status'],
                      'exact_optima': [x['exact_optimum'] for x in output['certificates']],
                      'graph_memories_checked': [1, 2, 3]}, indent=2))


if __name__ == '__main__':
    main()
