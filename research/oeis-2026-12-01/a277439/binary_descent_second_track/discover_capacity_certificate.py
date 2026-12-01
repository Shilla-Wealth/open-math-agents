"""Optional numerical discovery of the fixed finite capacity certificate.

SciPy proposes weights; only the subsequent integer check certifies them.
The saved capacity_certificate.json and its standard-library verifier do
not require SciPy. No original-conjecture interval is searched here.
"""

from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack
from verify_capacity_certificate import universe, block_vector, prune, check


def discover(cert):
    blocks = universe(cert)
    values = [block_vector(b) for b in blocks]
    target = block_vector(cert['seed'])
    active, traces = prune(blocks, values, target)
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
    # lambda*M <= mu*B, lambda,mu >= 0, sum(lambda)=1.
    inequalities = hstack([M.T, -B.T]).tocsc()
    objective = np.r_[[target.get(p, 0) for p in primes], np.ones(len(indices))]
    normalization = np.r_[np.ones(len(primes)), np.zeros(len(indices))].reshape(1, -1)
    answer = linprog(objective, A_ub=inequalities, b_ub=np.zeros(len(blocks)),
                     A_eq=normalization, b_eq=np.array([1.]), bounds=(0, None),
                     method='highs', options={'time_limit': 20.})
    if not answer.success or answer.fun >= 0:
        raise RuntimeError('No candidate certificate discovered; no mathematical conclusion.')
    for scale in (100, 1000, 10000, 100000, 1000000, 10000000, 1000000000):
        weights = [max(0, int(round(x * scale))) for x in answer.x[:len(primes)]]
        capacity = [max(0, int(np.ceil(x * scale))) for x in answer.x[len(primes):]]
        # Exact repair: increasing one capacity can only help all inequalities.
        for block, value in zip(blocks, values):
            lhs = sum(weights[pi[p]] * e for p, e in value.items())
            rhs = sum(capacity[ni[n]] for n in block)
            if lhs > rhs:
                capacity[ni[block[0]]] += lhs - rhs
        seed_score = sum(weights[pi[p]] * e for p, e in target.items())
        cap_score = sum(capacity)
        if seed_score + cap_score < 0:
            break
    else:
        raise RuntimeError('Rounding did not yield a strict exact certificate.')
    result = dict(cert)
    result.update(
        prime_weights={p: weights[i] for i, p in enumerate(primes) if weights[i]},
        index_capacity_weights={n: capacity[i] for i, n in enumerate(indices) if capacity[i]},
        expected_weighted_seed=seed_score,
        expected_total_capacity=cap_score,
        strict_margin=-(seed_score + cap_score),
        discovery_scale=scale,
        numerical_objective=float(answer.fun),
    )
    check(result)
    return result


if __name__ == '__main__':
    here = Path(__file__).parent
    original = json.loads((here / 'capacity_certificate.json').read_text())
    result = discover(original)
    # Keep the frozen reviewed certificate unchanged.
    (here / 'capacity_candidate.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: result[k] for k in ('expected_weighted_seed',
                     'expected_total_capacity', 'strict_margin')}, indent=2))
