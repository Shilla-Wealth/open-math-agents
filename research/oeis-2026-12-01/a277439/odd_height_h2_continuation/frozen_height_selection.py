#!/usr/bin/env python3
"""Reuse the frozen S2-zero cases and the existing5001 support domain.

This tests the specific residual-height sign and nonvanishing proposals;
it does not extend the original A277439 interval verification.
"""
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import csv,json

HERE=Path(__file__).resolve().parent
BASE=HERE.parent
spec=spec_from_file_location('existing_scalar_height',BASE/'odd_root_pair_track/h2_square_probe.py')
h=module_from_spec(spec);spec.loader.exec_module(h)

def h2(n):
    return n>2 and n%2==1 and all(p*p<n+1 for m in(n-1,n+1) for p,e in h.factor(m))

def row(n):
    pair=(h.U(n-1),h.U(n+1))
    return {'n':n,'T_D_pair':pair,'T_S':sum(pair)}

def main():
    source=BASE/'v2_zero_non_twins.csv'
    rows=[]
    for r in csv.DictReader(source.open()):
        n=int(r['n'])
        if h2(n):
            out=row(n);out['saved_S3']=int(r['s3']);rows.append(out)
    assert len(rows)==13
    small=[row(n) for n in range(3,5002,2) if h2(n)]
    negatives=[r for r in small if r['T_S']<0]
    zeros=[r for r in small if r['T_S']==0]
    assert len(small)==256 and len(negatives)==8 and not zeros
    assert negatives[0]['n']==1405 and negatives[0]['T_S']==-10
    result={'status':'The H2-only positive-sign candidate fails; no unrestricted nonvanishing claim follows.',
            'frozen_source_file':str(source.relative_to(BASE)),
            'selected_odd_H2_S2_zero_count':len(rows),'selected_cases':rows,
            'bounded_diagnostic':{'root_upper_bound':5001,'odd_H2_count':len(small),
                                  'negative_cases':negatives,'zero_cases':zeros},
            'scope':'Thirteen already-saved hard inputs plus the existing5001-domain diagnostic. No larger prefix was searched.',
            'all_assertions_passed':True}
    (HERE/'frozen_height_selection.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'selected_count':len(rows),'negative_count_small':len(negatives),
                      'first_negative':negatives[0],'zero_count_small':len(zeros)},indent=2))

if __name__=='__main__':main()
