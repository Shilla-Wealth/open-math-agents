#!/usr/bin/env python3
"""Exact-certificate search for finite-context decimal potentials.

A potential sums arbitrary weights for each next digit conditional on at most
`memory` preceding digits, plus an arbitrary final-context weight.  Digits are
read from units to most significant.  This generalizes the adjacent-pair model.
Numerical optimization is only certificate discovery; every reported rational
certificate is checked exactly.
"""
from __future__ import annotations
import argparse
from collections import deque
from fractions import Fraction
import json
from pathlib import Path
from synthesize_pair_potential import Model, rational_check


def exact_dual_on_support(model, delta, support):
    """Recover a rational dual from the numerical solver's nonzero support.

    This solves integer coefficient equations over QQ.  It never treats a
    floating-point residual or a denominator heuristic as a certificate.
    """
    from sympy import QQ
    from sympy.polys.matrices import DomainMatrix
    rows = {}
    for j, row_index in enumerate(support):
        for i, coefficient in model.rows[row_index].items():
            rows.setdefault(i, {})[j] = QQ(coefficient)
    rows.setdefault(delta, {})[len(support)] = QQ(1)
    matrix = DomainMatrix(rows, (len(model.names), len(support) + 1), QQ)
    reduced, pivots = matrix.rref(method='GJ')
    if any(i == len(support) for i in pivots):
        return None
    solution = [Fraction() for _ in support]
    sparse = reduced.to_dod()
    for i, pivot in enumerate(pivots):
        value = sparse[i].get(len(support), QQ(0))
        solution[pivot] = Fraction(int(value.numerator), int(value.denominator))
    if any(value < 0 for value in solution):
        return None
    full = [Fraction() for _ in model.rows]
    for row_index, value in zip(support, solution):
        full[row_index] = value
    return full


def build(memory, domain, multiplier=3):
    model = Model(); delta = model.var('delta')
    def allowed(phase):
        if phase == 0: return (1, 3, 7, 9)
        if domain == 'negative_mod20' and phase == 1: return (1, 3, 5, 7, 9)
        return range(10)
    def advance(ctx, digit):
        return (ctx + (digit,))[-memory:] if memory else ()
    def edge(ctx, digit): return f'edge:{ctx}:{digit}'
    def terminal(ctx, last): return f'terminal:{ctx}:{last}'
    def accepting(phase, last):
        return last > 0 and phase >= (2 if domain == 'negative_mod20' else 1)
    initial = (0, 0, (), (), -1, -1)
    todo = deque([initial]); seen = {initial}; growth_states = []
    while todo:
        state = todo.popleft(); growth_states.append(state)
        phase, carry, p, q, pi, qi = state; hs=f'growth:{state}'
        for digit in allowed(phase):
            value=multiplier*digit+carry; out, nc=value%10,value//10
            ns=(min(phase+1,2), nc, advance(p,digit), advance(q,out), digit, out)
            model.row([(edge(q,out),-1),(edge(p,digit),1),
                       (f'growth:{ns}',1),(hs,-1)],0,
                      f'growth edge {state} input {digit}')
            if ns not in seen: seen.add(ns);todo.append(ns)
        if accepting(phase,pi):
            terms=[('delta',1),(hs,-1),(f'growth:{initial}',1),(terminal(p,pi),1)]
            c=carry; qc=q; last=qi
            while c:
                out=c%10;c//=10;terms.append((edge(qc,out),-1))
                qc=advance(qc,out);last=out
            terms.append((terminal(qc,last),-1))
            model.row(terms,0,f'growth terminal {state}')
    for kind in ('lower','upper'):
        first=(0,(),-1);todo=deque([first]);seen={first}
        while todo:
            state=todo.popleft();phase,p,pi=state;hs=f'{kind}:{state}'
            digits=allowed(phase) if kind=='lower' else (1,3)
            for digit in digits:
                ns=(min(phase+1,2),advance(p,digit),digit)
                terms=[(edge(p,digit),-1),(f'{kind}:{ns}',1),(hs,-1)]
                if kind=='upper':terms=[(n,-c) for n,c in terms]
                model.row(terms,0 if kind=='lower' else digit,
                          f'{kind} edge {state} input {digit}')
                if ns not in seen:seen.add(ns);todo.append(ns)
            if accepting(phase,pi):
                terms=[(terminal(p,pi),-1),(hs,-1),(f'{kind}:{first}',1)]
                if kind=='upper':terms=[(n,-c) for n,c in terms]
                model.row(terms,-1 if kind=='lower' else 0,
                          f'{kind} terminal {state}')
    return model,delta,growth_states


def solve(memory,domain,multiplier=3):
    import numpy as np
    from scipy.optimize import linprog
    model,delta,states=build(memory,domain,multiplier)
    objective=np.zeros(len(model.names));objective[delta]=-1
    result=linprog(objective,A_ub=model.sparse(),b_ub=np.array(model.bounds,dtype=float),
                   bounds=[(None,None)]*len(model.names),method='highs')
    out={'memory':memory,'domain':domain,'multiplier':multiplier,
         'variables':len(model.names),'inequalities':len(model.rows),
         'growth_states':len(states),'solver_status':result.message,
         'success':bool(result.success)}
    if result.success:
        rational,failures=rational_check(model,result.x)
        dual=[Fraction(float(-x)).limit_denominator(10**7) for x in result.ineqlin.marginals]
        def verify_dual(values):
            totals=[Fraction() for _ in model.names];bound=Fraction()
            for y,row,b in zip(values,model.rows,model.bounds):
                bound+=y*b
                for i,c in row.items():totals[i]+=y*c
            valid=all(y>=0 for y in values) and all(
                v==(1 if i==delta else 0) for i,v in enumerate(totals))
            return valid,bound
        dual_valid,bound=verify_dual(dual)
        reconstruction='bounded-denominator reconstruction, checked exactly'
        if not dual_valid:
            repaired=exact_dual_on_support(model,delta,[i for i,y in enumerate(dual) if y])
            if repaired is not None:
                dual=repaired;dual_valid,bound=verify_dual(dual)
                reconstruction='exact QQ row reduction on solver support'
        out.update({'maximum_delta_float':float(result.x[delta]),
                    'rational_delta':str(rational[delta]),'exact_primal_verified':not failures,
                    'exact_primal_failures':failures[:10],
                    'rational_solution':{n:str(v) for n,v in zip(model.names,rational) if v},
                    'exact_dual_verified':dual_valid,'exact_delta_upper_bound':str(bound),
                    'dual_reconstruction':reconstruction,
                    'dual_certificate':[{'index':i,'weight':str(y),'label':model.labels[i]}
                                        for i,y in enumerate(dual) if y]})
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--memory',type=int,default=2)
    p.add_argument('--domain',choices=('coprime10','negative_mod20'),default='negative_mod20')
    p.add_argument('--multiplier',type=int,default=3)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();out=solve(a.memory,a.domain,a.multiplier)
    a.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('rational_solution','dual_certificate')},indent=2))
if __name__=='__main__':main()
