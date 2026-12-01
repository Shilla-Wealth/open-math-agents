"""Independent second verification of the fixed binary block certificate.

Uses a smallest-prime-factor sieve and forward propagation to proper
multiples, unlike the supplied memoized trial-divisor verifier.  No search
solver or originating valuation code is imported.
"""

from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import json


def add(dst, src, multiplier=1):
    for p, e in src.items():
        value = dst.get(p, 0) + multiplier * e
        if value:
            dst[p] = value
        else:
            dst.pop(p, None)


def main():
    here = Path(__file__).parent
    certificate = here.parent / 'binary_descent_second_track/capacity_certificate.json'
    data = json.loads(certificate.read_text())
    N = data['limit']
    spf = list(range(N + 2))
    for p in range(2, N + 2):
        if spf[p] == p:
            for k in range(p * p, N + 2, p):
                if spf[k] == k:
                    spf[k] = p
    D = [{} for _ in range(N + 2)]
    values = [{} for _ in range(N + 1)]
    for n in range(2, N + 1):
        k = n
        while k > 1:
            p = spf[k]
            values[n][p] = values[n].get(p, 0) + 1
            k //= p
        add(values[n], D[n - 1], -1)
        add(values[n], D[n + 1], -1)
        for k in range(2 * n, N + 2, n):
            add(D[k], values[n])
    seed = set(data['seed'])
    blocks = [(x,) for x in data['singleton_indices']]
    blocks += [(p, n) for p in range(3, (N + 1) // 2 + 1, 2)
               if spf[p] == p
               for n in (2 * p - 1, 2 * p + 1)
               if n <= N and not seed.intersection((p, n))]
    assert len(set(blocks)) == len(blocks) == 758
    block_values = []
    for block in blocks:
        v = {}
        for n in block:
            add(v, values[n])
        block_values.append(v)
    seed_vector = {}
    for n in seed:
        add(seed_vector, values[n])
    assert seed_vector == {2: 1, 3: 12, 5: 2, 7: 1, 13: -1, 41: -2}
    active = set(range(len(blocks)))
    rounds = []
    while True:
        negative = defaultdict(set)
        positive = set()
        for i in active:
            for p, v in block_values[i].items():
                if v < 0:
                    negative[p].add(i)
                elif v > 0:
                    positive.add(p)
        removed = set().union(*(incident for p, incident in negative.items()
                                if p not in positive and seed_vector.get(p, 0) == 0))
        if not removed:
            break
        rounds.append(len(removed))
        active -= removed
    assert rounds == [15, 1] and len(active) == 742
    weights = {int(p): v for p, v in data['prime_weights'].items()}
    capacity = {int(n): v for n, v in data['index_capacity_weights'].items()}
    assert all(spf[p] == p and isinstance(v, int) and v >= 0
               for p, v in weights.items())
    assert all(isinstance(v, int) and v >= 0 and n not in seed
               for n, v in capacity.items())
    slacks = []
    for i in active:
        score = sum(weights.get(p, 0) * e for p, e in block_values[i].items())
        cap = sum(capacity.get(n, 0) for n in blocks[i])
        assert score <= cap, (blocks[i], score, cap)
        slacks.append(cap - score)
    seed_score = sum(weights.get(p, 0) * e for p, e in seed_vector.items())
    assert seed_score == -415 and sum(capacity.values()) == 343
    result = {
        'status': 'Independent forward-sieve audit accepted the exact finite block certificate.',
        'certificate_sha256': sha256(certificate.read_bytes()).hexdigest(),
        'limit': N, 'seed': sorted(seed),
        'blocks': len(blocks), 'pruning_counts': rounds,
        'remaining_block_inequalities_checked': len(active),
        'prime_weights': len(weights), 'capacity_weights': len(capacity),
        'weighted_seed': seed_score, 'total_capacity': sum(capacity.values()),
        'strict_margin': 72, 'minimum_block_slack': min(slacks),
        'failures': [],
        'scope': 'Arbitrary pairwise disjoint collections from the declared block pool only; not all binary odd sets through5001.',
    }
    (here / 'binary_capacity_independent_review.json').write_text(
        json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
