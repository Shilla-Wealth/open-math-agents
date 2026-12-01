"""Independent review using a small universal signed-path kernel.

This does not import sparse_prime_witness.py or reproduce its support-pruned
integer recursion. Prime witnesses are certified by exhaustive trial division.
"""
from functools import lru_cache
from math import gcd,isqrt,prod
from pathlib import Path
import json,time

BASE=Path(__file__).resolve().parent.parent

def trial_prime(n):
    if n<2:return False,0
    if n in (2,3):return True,0
    if n%2==0 or n%3==0:return False,2
    bound=isqrt(n);d=5;tested=2
    while d<=bound:
        tested+=1
        if n%d==0:return False,tested
        if d+2<=bound:
            tested+=1
            if n%(d+2)==0:return False,tested
        d+=6
    return True,tested

def divisors_trial(n):
    """Complete positive divisor list; used only on small coefficient a."""
    ds=[]
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            ds.append(d)
            if d*d!=n:ds.append(n//d)
    return sorted(ds)

def factor_small(n):
    out={};d=2
    while d*d<=n:
        while n%d==0:out[d]=out.get(d,0)+1;n//=d
        d+=1
    if n>1:out[n]=out.get(n,0)+1
    return out

NEIGHBORS={
5964153172084899:{-1:{2:1,7:4,239:2,4663:2},1:{2:2,5:2,13:4,45697:2}},
34761632124320657:{-1:{2:4,23:2,353:2,5741:2},1:{2:1,3:2,43:2,89:2,11483:2}},
202605639573839043:{-1:{2:1,47:2,6771937:2},1:{2:2,229:2,982789:2}},
}

def review(row):
    start=time.monotonic();n,p=row['n'],row['p']
    prime,tests=trial_prime(p)
    assert prime,(p,'prime witness failed exhaustive trial division')
    a=(n+p//2)//p;b=n-a*p
    assert a>=1 and abs(b)<a and a+abs(b)<p
    assert a*p+b==n and n<p*p and n%p!=0
    nodes={}
    @lru_cache(None)
    def coefficient(a,b):
        edges=[];value=int(b==0)
        for epsilon in(-1,1):
            g=gcd(a,b-epsilon)
            for q in divisors_trial(g):
                if q<2:continue
                child=(a//q,(b-epsilon)//q)
                child_value=coefficient(*child)
                value-=child_value
                edges.append({'q':q,'epsilon':epsilon,'child_a':child[0],'child_b':child[1],'child_value':child_value})
        nodes[f'{a},{b}']={'a':a,'b':b,'value':value,'direct_term':int(b==0),'edges':edges}
        return value
    e=coefficient(a,b)
    assert e==row['e'] and -e==row['denominator_valuation'] and e!=0
    factorizations=[]
    for sign,fs in NEIGHBORS[n].items():
        assert prod(q**r for q,r in fs.items())==n+sign
        assert all(trial_prime(q)[0] for q in fs)
        forms=[]
        for scale in(1,2):
            if (n+sign)%scale==0:
                z=isqrt((n+sign)//scale)
                if scale*z*z==n+sign:forms.append({'scale':scale,'square_root':z})
        assert forms
        factorizations.append({'n_plus':sign,'value':n+sign,'prime_factors':fs,'square_forms':forms})
    return {'n':n,'p':p,'a':a,'b':b,'a_factorization':factor_small(a),
            'range':{'abs_b_lt_a':True,'a_plus_abs_b_lt_p':True,'a_plus_abs_b':a+abs(b),'n_lt_p_squared':True},
            'primality':{'method':'exhaustive trial division:2,3,and every6k±1 up to floor(sqrt(p))','sqrt_bound':isqrt(p),'divisors_tested':tests,'is_prime':True},
            'e_p_c_n':e,'v_p_n_over_c_n':-e,'matches_original_row':True,
            'small_kernel_node_count':len(nodes),'small_kernel_nodes':list(nodes.values()),
            'neighbor_factorizations':factorizations,'seconds':time.monotonic()-start}

rows=[json.loads(line) for line in(BASE/'sparse_pell_witnesses.jsonl').read_text().splitlines() if line.strip()]
results=[review(row) for row in rows]
out={'status':'all_three_witnesses_independently_confirmed','method':'universal small-cofactor path recurrence; no support-pruned recursion on n','scope':'Three finite Pell inputs only; not a proof of the full OEIS conjecture; not Lean kernel certification','results':results}
(BASE/'sparse_witness_review.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'results':[{k:r[k] for k in('n','p','a','b','e_p_c_n','v_p_n_over_c_n','small_kernel_node_count','seconds')} for r in results]}))
