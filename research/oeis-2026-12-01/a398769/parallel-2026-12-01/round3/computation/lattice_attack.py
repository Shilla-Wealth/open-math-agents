"""Count-constrained modular subset-sum attack for A398769.

Positions of all 5s and 9s are fixed, including the forced 5-adic suffix.
Remaining positions contain 3 or 7. Their number of 7s is fixed, so P and S
are fixed. A centered binary Kannan embedding asks for N == 0 (mod P*S).
LLL and a small reduced-basis combination search are heuristic: failure to
return a word proves no exclusion. Every returned word is checked directly
with Python integers. The known 15-digit product-divisible word is a
calibration case, not a new result or an original counterexample.
"""

import argparse
from collections import Counter
from itertools import combinations
import json
from math import gcd, isqrt, prod
from multiprocessing import Pipe, Process
from pathlib import Path
import random
import time

SUFFIX = {0: "", 1: "5", 2: "75", 3: "375", 4: "9375", 5: "59375",
          6: "359375", 7: "3359375", 8: "93359375"}


def valuation(n, p):
    assert n > 0
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def primitive(word):
    return all(word != word[:d]*(len(word)//d)
               for d in range(1, len(word)) if len(word) % d == 0)


def audit_word(word):
    ds = list(map(int, word))
    n, p, s = int(word), prod(ds), sum(ds)
    return dict(word=word, length=len(word), counts=dict(Counter(word)),
                N=str(n), P=str(p), S=s, v3=valuation(n,3), v5=valuation(n,5),
                v7=valuation(n,7), required_v3=valuation(p*s,3),
                required_v5=valuation(p*s,5), required_v7=valuation(p*s,7),
                product_divides=n%p==0, canonical_counterexample=n%(p*s)==0,
                product_quotient=str(n//p) if n%p==0 else None,
                primitive=primitive(word))


def profile(length, fives, nines, seed, label=None, modulus_kind="PS", full_five_suffix=False):
    """Choose fixed 5/9 positions, leaving a binary 3/7 problem.

    The suffix is fixed in full, including its 3/7 digits. The count of 7s
    is chosen near 0.3 of the non-5/non-9 positions, subject to S == 0 mod 9.
    Seed and all fixed positions are included in the returned specification.
    """
    assert length % 2 == 1 and 0 <= fives <= 8
    options = []
    for sevens in range(length-fives-nines+1):
        threes = length-fives-nines-sevens
        s = 3*length+2*fives+4*sevens+6*nines
        if s%9:
            continue
        suffix_length = fives+(valuation(s,5) if full_five_suffix and modulus_kind == "PS" else 0)
        if suffix_length > 8:
            continue
        needed = Counter(SUFFIX[suffix_length])
        available = {"3":threes,"5":fives,"7":sevens,"9":nines}
        if all(available[d] >= count for d,count in needed.items()):
            options.append((abs(10*sevens-3*(length-fives-nines)),sevens,suffix_length))
    assert options
    _,sevens,suffix_length = min(options)
    fixed = {i:int(d) for i,d in enumerate(reversed(SUFFIX[suffix_length]))}
    remaining_fives = fives - list(fixed.values()).count(5)
    remaining_nines = nines - list(fixed.values()).count(9)
    assert remaining_fives >= 0 and remaining_nines >= 0
    free = [i for i in range(length) if i not in fixed]
    rng = random.Random(seed)
    rng.shuffle(free)
    assert len(free) >= remaining_fives + remaining_nines
    for i in free[:remaining_fives]:
        fixed[i] = 5
    for i in free[remaining_fives:remaining_fives+remaining_nines]:
        fixed[i] = 9
    return dict(label=label or f"L{length}-b{fives}-d{nines}-seed{seed}"+("-full5" if full_five_suffix else ""),
                length=length, fives=fives, nines=nines, sevens=sevens,
                seed=seed, fixed={str(k):v for k,v in sorted(fixed.items())},
                modulus_kind=modulus_kind, full_five_suffix=full_five_suffix,
                forced_suffix_length=suffix_length)


def calibration():
    word = "357937935933375"
    fixed = {i:int(d) for i,d in enumerate(reversed(word)) if d in "59" or i < 3}
    return dict(label="known-15-digit-P-calibration", length=15, fives=3,
                nines=3, sevens=3, seed=0,
                fixed={str(k):v for k,v in sorted(fixed.items())},
                modulus_kind="P", known_word=word)


def prepare(spec):
    length = spec["length"]
    fixed = {int(k):v for k,v in spec["fixed"].items()}
    assert all(0 <= k < length and v in (3,5,7,9) for k,v in fixed.items())
    assert list(fixed.values()).count(5) == spec["fives"]
    assert list(fixed.values()).count(9) == spec["nines"]
    positions = [i for i in range(length) if i not in fixed]
    need_sevens = spec["sevens"] - list(fixed.values()).count(7)
    assert 0 <= need_sevens <= len(positions)
    threes = length-spec["fives"]-spec["nines"]-spec["sevens"]
    p = 3**(threes+2*spec["nines"])*5**spec["fives"]*7**spec["sevens"]
    s = 3*length+2*spec["fives"]+4*spec["sevens"]+6*spec["nines"]
    modulus = p*s if spec["modulus_kind"] == "PS" else p
    base = sum(fixed.get(i,3)*10**i for i in range(length))
    weights = [4*10**i for i in positions]
    common = modulus
    for w in weights:
        common = gcd(common,w)
    if base % common:
        return dict(status="exact_gcd_obstruction", common_gcd=str(common),
                    base_mod_gcd=str(base%common), P=str(p), S=s)
    modulus //= common
    weights = [(w//common)%modulus for w in weights]
    target = (-base//common)%modulus
    return dict(status="prepared", positions=positions, need_sevens=need_sevens,
                weights=weights, target=target, modulus=modulus,
                original_modulus=p*s if spec["modulus_kind"] == "PS" else p,
                common_gcd=common, base=base, P=p, S=s)


def embedding(spec):
    data = prepare(spec)
    assert data["status"] == "prepared"
    n = len(data["positions"])
    scale = 10*(n+1)
    embed = isqrt(n)+1
    basis = []
    for i,w in enumerate(data["weights"]):
        row = [0]*(n+3)
        row[i] = 2
        row[n] = 2*scale*w
        row[n+1] = 2*scale
        basis.append(row)
    row = [0]*(n+3)
    row[n] = 2*scale*data["modulus"]
    basis.append(row)
    basis.append([1]*n + [2*scale*data["target"],
                          2*scale*data["need_sevens"], embed])
    return data,basis,scale,embed


def lattice_worker(spec, connection):
    """Isolated worker: a parent time limit can terminate slow exact LLL."""
    started = time.monotonic()
    try:
        from sympy import Matrix, QQ
        from sympy.polys.matrices import lll as sympy_lll
        # SymPy 1.14's pure-Python backend calls math.floor(PythonMPQ).
        # PythonMPQ lacks __floor__, so this can round via binary float.
        # Replace only that scalar helper in this isolated worker, using
        # exact integer floor. Keep all LLL assertions enabled. No installed
        # library files are changed. Every accepted word is independently
        # checked below, regardless of the reduction algorithm.
        def rational_floor(value):
            return int(value.numerator)//int(value.denominator)
        sympy_lll.mfloor = rational_floor
        data = prepare(spec)
        if data["status"] != "prepared":
            connection.send(data)
            return
        data,basis,scale,embed = embedding(spec)
        n = len(data["positions"])
        # Every congruence/count coordinate is a multiple of 2*scale.
        # A valid centered binary word has squared norm n+embed^2.
        reduced = Matrix(basis).lll(delta=QQ(3,4))
        vectors = [tuple(map(int, reduced.row(i))) for i in range(reduced.rows)]
        target_norm = n+embed**2
        # A candidate may be a row or a sum/difference of two short rows.
        # This is deliberately bounded heuristic extraction, not SVP proof.
        short = [v for v in vectors if sum(x*x for x in v) <= 16*target_norm]
        candidates = list(vectors)
        for u,v in combinations(short,2):
            candidates.append(tuple(a+b for a,b in zip(u,v)))
            candidates.append(tuple(a-b for a,b in zip(u,v)))
        hits = {}
        for vector in candidates:
            if vector[-1] == embed:
                vector = tuple(-x for x in vector)
            if vector[-1] != -embed or vector[n:n+2] != (0,0):
                continue
            if any(abs(x) != 1 for x in vector[:n]):
                continue
            bits = [(x+1)//2 for x in vector[:n]]
            assert sum(bits) == data["need_sevens"]
            value = data["base"] + sum(4*10**pos*bit for pos,bit in zip(data["positions"],bits))
            report = audit_word(str(value))
            assert value % data["original_modulus"] == 0
            assert int(report["P"]) == data["P"] and report["S"] == data["S"]
            hits[str(value)] = report
        connection.send(dict(status="lll_heuristic_finished", n_variables=n,
                             exact_rational_floor_adapter=True,
                             basis_rows=n+2, basis_columns=n+3,
                             modulus=str(data["modulus"]), modulus_bits=data["modulus"].bit_length(),
                             P=str(data["P"]), S=data["S"], common_gcd=str(data["common_gcd"]),
                             scale=scale, embedding_height=embed,
                             target_squared_norm=target_norm,
                             minimum_reduced_row_squared_norm=str(min(sum(x*x for x in v) for v in vectors)),
                             short_rows=len(short), extracted_vectors=len(candidates),
                             hits=list(hits.values()), seconds=time.monotonic()-started,
                             negative_result_is_exclusion=False))
    except Exception as error:
        connection.send(dict(status="worker_error", error_type=type(error).__name__,
                             error=str(error), seconds=time.monotonic()-started))
    finally:
        connection.close()


def run(spec, seconds):
    receiver,sender = Pipe(duplex=False)
    process = Process(target=lattice_worker,args=(spec,sender))
    started = time.monotonic()
    process.start()
    sender.close()
    process.join(seconds)
    if process.is_alive():
        process.terminate()
        process.join()
        result = dict(status="incomplete_wall_time_limit", limit_seconds=seconds,
                      seconds=time.monotonic()-started, negative_result_is_exclusion=False)
    elif receiver.poll():
        result = receiver.recv()
    else:
        result = dict(status="worker_exited_without_result", exitcode=process.exitcode)
    receiver.close()
    return dict(profile=spec,result=result)


def cases(full_five_suffix=False):
    result = [calibration()]
    for length in (25,27,31,41,51,75,99):
        for b,d in ((0,0),(2,0),(3,3),(4,max(1,length//10))):
            result.append(profile(length,b,d,20261201+100*length+10*b+d,full_five_suffix=full_five_suffix))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=float, default=8)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--full-five-suffix",action="store_true")
    parser.add_argument("--output", type=Path, default=Path("lattice-results.json"))
    args = parser.parse_args()
    specifications = cases(args.full_five_suffix)
    if args.limit:
        specifications = specifications[:args.limit]
    results = []
    for spec in specifications:
        row = run(spec,args.seconds)
        results.append(row)
        args.output.write_text(json.dumps(results,indent=2)+"\n")
        print(json.dumps(row),flush=True)
        if any(hit["canonical_counterexample"] for hit in row["result"].get("hits",[])):
            break


if __name__ == "__main__":
    main()
