"""Reproduce the two explicitly inconclusive numerical repair observations.

A proposed witness is always checked with exact integer valuations. A
timeout or solver infeasibility status is not an exact proof. The separate
capacity certificate provides the certified restricted binary result.
"""

from argparse import ArgumentParser
from collections import defaultdict
from pathlib import Path
from time import perf_counter
import json
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, vstack
from verify_capacity_certificate import universe, block_vector, prune


def run(mode, bound, seconds):
    here = Path(__file__).parent
    cert = json.loads((here / 'capacity_certificate.json').read_text())
    seed = tuple(cert['seed'])
    target = block_vector(seed)
    if mode == 'raw':
        blocks = [(n,) for n in range(3, cert['limit'] + 1, 2) if n not in seed]
        values = [block_vector(b) for b in blocks]
    else:
        blocks = universe(cert)
        values = [block_vector(b) for b in blocks]
        active, _ = prune(blocks, values, target)
        blocks = [blocks[j] for j in active]
        values = [values[j] for j in active]
    primes = sorted(set(target) | {p for value in values for p in value})
    indices = sorted({n for block in blocks for n in block})
    pi = {p: i for i, p in enumerate(primes)}
    ni = {n: i for i, n in enumerate(indices)}
    rr, cc, vv = [], [], []
    for j, value in enumerate(values):
        for p, e in value.items():
            rr.append(pi[p]); cc.append(j); vv.append(e)
    M = coo_matrix((vv, (rr, cc)), shape=(len(primes), len(blocks))).tocsr()
    rr, cc, vv = [], [], []
    for j, block in enumerate(blocks):
        for n in block:
            rr.append(ni[n]); cc.append(j); vv.append(1)
    B = coo_matrix((vv, (rr, cc)), shape=(len(indices), len(blocks))).tocsr()
    matrix = vstack([M, B]).tocsc()
    lower = np.r_[[-target.get(p, 0) for p in primes], np.zeros(len(indices))]
    upper = np.r_[np.full(len(primes), np.inf), np.full(len(indices), bound)]
    started = perf_counter()
    result = milp(np.zeros(len(blocks)), integrality=np.ones(len(blocks)),
                  bounds=Bounds(np.zeros(len(blocks)), np.full(len(blocks), bound)),
                  constraints=LinearConstraint(matrix, lower, upper),
                  options={'time_limit': seconds, 'mip_rel_gap': 0.})
    answer = {
        'limit': cert['limit'], 'seed': seed, 'mode': mode, 'coefficient_bound': bound,
        'columns': len(blocks), 'prime_rows': len(primes),
        'status': int(result.status), 'message': result.message,
        'time_limit_seconds': seconds, 'elapsed_seconds': perf_counter() - started,
        'warning': 'Numerical solver status only; no infeasibility proof or prefix extension.',
    }
    if result.x is not None:
        counts = defaultdict(int, {n: 1 for n in seed})
        for j, x in enumerate(result.x):
            multiplicity = int(round(x))
            if multiplicity:
                for n in blocks[j]:
                    counts[n] += multiplicity
        total = defaultdict(int)
        for n, multiplicity in counts.items():
            for p, e in block_vector((n,)).items():
                total[p] += multiplicity * e
        assert all(0 <= k <= bound for k in counts.values())
        assert all(e >= 0 for e in total.values())
        answer['candidate_multiplicities'] = dict(sorted(counts.items()))
        answer['candidate_valuations'] = {p: e for p, e in total.items() if e}
        answer['candidate_exactly_verified'] = True
    return answer


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=('raw', 'restricted'), default='raw')
    parser.add_argument('--bound', type=int, choices=(1, 2), default=1)
    parser.add_argument('--seconds', type=float, default=45.)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = run(args.mode, args.bound, args.seconds)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
