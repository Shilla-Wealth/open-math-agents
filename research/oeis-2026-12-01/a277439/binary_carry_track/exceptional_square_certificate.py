"""Exact certificate for one exceptional prime-square H2 input.

No numerical primality test, general interval scan, or huge root recurrence
is used. Ordinary trial division certifies the small primes and both
13/14-digit primes. A Lucas order certificate certifies the 17-digit
valuation witness. The prime-valuation calculation uses the already
reviewed global alias formula, with its one strict band checked exactly.
"""
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
import json


@cache
def trial_prime(n):
    if n < 2:
        return {'n': n, 'prime': False, 'factor': None, 'method': 'n<2'}
    if n == 2:
        return {'n': n, 'prime': True, 'method': 'base case'}
    if n % 2 == 0:
        return {'n': n, 'prime': False, 'factor': 2, 'method': 'even divisor'}
    bound = isqrt(n)
    tested = 0
    for d in range(3, bound+1, 2):
        tested += 1
        if n % d == 0:
            return {'n': n, 'prime': False, 'factor': d,
                    'method': 'exact odd trial division', 'divisors_tested': tested}
    return {'n': n, 'prime': True, 'method': 'exhaustive odd trial division',
            'square_root_bound': bound, 'last_odd_divisor': bound if bound % 2 else bound-1,
            'divisors_tested': tested}


def verify_factorization(n, factorization):
    assert prod(p**e for p, e in factorization.items()) == n
    assert all(e >= 1 and trial_prime(p)['prime'] for p, e in factorization.items())


def centered_kernel(a, b):
    """Independent exact gcd recursion; only the needed tiny-offset tree."""
    if abs(b) >= a:
        return 0
    result = int(b == 0)
    for eps in (-1, 1):
        g = gcd(a, b-eps)
        ds = set()
        for d in range(1, isqrt(g)+1):
            if g % d == 0:
                ds.add(d)
                ds.add(g//d)
        for q in sorted(ds):
            if q >= 2:
                result -= centered_kernel(a//q, (b-eps)//q)
    return result


def main():
    # Capped parameter check ends at the first new H2 instance beyond p=5.
    # The supplied factorizations are proposals; each is certified below.
    upper_factorizations = {
        1: {3:3},
        3: {3:2, 59:1},
        7: {3:4, 1811:1},
        11: {3:2, 19:1, 220681:1},
        43: {3:5, 491:1, 883:1, 470689:1, 3691403:1, 3804067:1},
    }
    parameter_rows = []
    prime_exponents = []
    for r in range(1, 44, 2):
        p = 3*2**r - 1
        primality = trial_prime(p)
        row = {'r': r, 'p': p, 'primality': primality}
        if primality['prime']:
            prime_exponents.append(r)
            fs = upper_factorizations[r]
            verify_factorization(p*p+2, fs)
            row['upper_neighbor_factorization'] = fs
            row['H1_available'] = max(fs)**2 >= p*p+2
        parameter_rows.append(row)
    assert prime_exponents == [1,3,7,11,43]
    assert all(row['H1_available'] for row in parameter_rows
               if row['primality']['prime'] and row['r'] not in (1,43))

    r = 43
    p = 3*2**r - 1
    n = p*p + 1
    m = n+1
    fs = upper_factorizations[r]
    assert p == 26388279066623
    assert n == 696341272097973628072624130
    assert max(fs)**2 < n+1 and p*p < n+1
    assert n > 2 and n % 2 == 0
    assert 1 + (-1)**r == 0  # reviewed own-prime identity

    # A full-factorization Lucas certificate for ell.
    ell = 17197934878705583
    ell_minus_one_factors = {2:1, 229:1, 37550076154379:1}
    verify_factorization(ell-1, ell_minus_one_factors)
    base = 5
    assert pow(base, ell-1, ell) == 1
    order_rows = []
    for q in ell_minus_one_factors:
        residue = pow(base, (ell-1)//q, ell)
        divisor = gcd(residue-1, ell)
        assert divisor == 1
        order_rows.append({'q':q, 'residue':residue, 'gcd_residue_minus_one_with_ell':divisor})

    # The largest proper upper-neighbor child Q has an introduced prime ell.
    # Its factorization produces a single global alias directly at n.
    Q = m//3
    cofactor = 2*101*181*369143
    for s in (101,181,369143):
        assert trial_prime(s)['prime']
    assert Q+1 == cofactor*ell
    A = 3*cofactor
    assert A == 40489819098
    assert n == A*ell - 4
    assert ell > A+3 and A > 4 and 0 < n < ell*ell
    lower = n//(ell+1)+1
    upper = (n-1)//(ell-1)
    assert lower == upper == A
    assert n % ell != 0
    assert gcd(A,5) == 1 and gcd(A,3) == 3
    u = 101*181*369143
    assert A//3 == 2*u
    assert len({101,181,369143}) == 3
    assert centered_kernel(u,1) == -7
    assert centered_kernel(2*u,1) == -8
    coefficient = centered_kernel(A,-4)
    assert coefficient == 8
    # Global alias identity: e_ell(c(n))=8, while v_ell(n)=0.

    result = {
        'status': 'Exact exceptional-family H1-shortcut counterexample and certified non-equality at this one original input; universal A277439 remains open.',
        'parameter_scope': {'odd_r_max':43, 'parameters_checked':len(parameter_rows),
                            'prime_parameters':prime_exponents,
                            'rows':parameter_rows},
        'r':r, 'p':p, 'n':n, 'upper_neighbor':m,
        'lower_neighbor_factorization':{p:2}, 'upper_neighbor_factorization':fs,
        'H2':True, 'own_prime_denominator_coordinate':0,
        'p_primality':trial_prime(p),
        'upper_factor_primality':[trial_prime(s) for s in fs],
        'valuation_witness':{
            'ell':ell, 'Lucas_base':base, 'ell_minus_one_factorization':ell_minus_one_factors,
            'prime_factor_checks':[trial_prime(s) for s in ell_minus_one_factors],
            'base_to_ell_minus_one_mod_ell':pow(base,ell-1,ell),
            'order_checks':order_rows,
            'Q':Q, 'Q_plus_one_cofactor':cofactor,
            'cofactor_odd_prime_checks':[trial_prime(s) for s in (101,181,369143)],
            'A':A, 'b':-4, 'band_lower':lower, 'band_upper':upper,
            'kernel_u_offset_one':-7, 'kernel_2u_offset_one':-8,
            'kernel_A_offset_minus_four':coefficient,
            'e_ell_c_n':8, 'v_ell_n':0, 'S_ell_n':-8,
        },
        'limitations':[
            'The full rational c(n) was not expanded.',
            'This is not a counterexample to A277439; the exact nonzero coordinate proves c(n)!=n.',
            'No claim of a uniform complementary witness for every exceptional prime is made.',
            'These are exact integer certificates and a written application of the reviewed global identity, not a new Lean theorem.'
        ],
        'failures':[],
    }
    Path(__file__).with_name('exceptional_square_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({
        'r':r,'p':p,'n':n,'upper_neighbor_factorization':fs,
        'H2':True,'own_prime_coordinate':0,
        'ell':ell,'A':A,'unique_band':[lower,upper], 'e_ell_c_n':8,
        'prime_parameters_through_r43':prime_exponents,'failures':[],
    },indent=2))


if __name__ == '__main__':
    main()
