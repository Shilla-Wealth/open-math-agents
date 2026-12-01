"""Seek an exact, sufficient lattice exclusion for selected fixed profiles.

LLL failure alone is never an exclusion. A certificate is saved only if
every squared Gram--Schmidt length of a unimodularly equivalent basis
exceeds the norm of every valid centered binary candidate.
"""

from fractions import Fraction
import argparse
import json
from pathlib import Path
import time

from lattice_attack import embedding, profile


def gram_schmidt(rows):
    orthogonal = []
    norms = []
    for row in rows:
        v = list(map(Fraction,row))
        for prev,norm in zip(orthogonal,norms):
            coefficient = sum(x*y for x,y in zip(row,prev))/norm
            v = [x-coefficient*y for x,y in zip(v,prev)]
        norm = sum(x*x for x in v)
        assert norm > 0
        orthogonal.append(v)
        norms.append(norm)
    return norms


def certify(spec):
    from sympy import Matrix, QQ
    from sympy.polys.matrices import lll as sympy_lll
    sympy_lll.mfloor = lambda x: int(x.numerator)//int(x.denominator)
    started = time.monotonic()
    data,basis,scale,embed = embedding(spec)
    n = len(data["positions"])
    reduced,transform = Matrix(basis).lll_transform(delta=QQ(3,4))
    assert transform*Matrix(basis) == reduced
    rows = [list(map(int,reduced.row(i))) for i in range(reduced.rows)]
    norms = gram_schmidt(rows)
    threshold = n+embed**2
    success = min(norms) > threshold
    filename = None
    if success:
        filename = "certificate-"+spec["label"]+".json"
        certificate = dict(kind="fixed_profile_gram_schmidt_exclusion", profile=spec,
                           scale=scale, embedding_height=embed,
                           target_squared_norm=threshold, reduced_basis=rows,
                           unimodular_transform=[list(map(int,transform.row(i))) for i in range(transform.rows)])
        Path(filename).write_text(json.dumps(certificate,separators=(",",":"))+"\n")
    return dict(profile=spec,status="exact_certificate_created_pending_independent_check" if success else "lower_bound_insufficient",
                n_variables=n, target_squared_norm=threshold,
                minimum_gram_schmidt_squared_norm=str(min(norms)),
                certificate=filename, seconds=time.monotonic()-started,
                limitation="Only this fixed count and fixed-position profile; not all words of this length.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--lengths",type=int,nargs="+",default=[25])
    parser.add_argument("--fixed-nines-third",action="store_true")
    parser.add_argument("--full-five-suffix",action="store_true")
    parser.add_argument("--output",type=Path,default=Path("gram-schmidt-results.json"))
    args = parser.parse_args()
    rows = []
    for length in args.lengths:
        pairs = [(3,length//3)] if args.fixed_nines_third else [(0,0),(2,0),(3,3),(4,max(1,length//10))]
        for b,d in pairs:
            rows.append(certify(profile(length,b,d,20261201+100*length+10*b+d,full_five_suffix=args.full_five_suffix)))
            args.output.write_text(json.dumps(rows,indent=2)+"\n")
            print(json.dumps(rows[-1]),flush=True)
