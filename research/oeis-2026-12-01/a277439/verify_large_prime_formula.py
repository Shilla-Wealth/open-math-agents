"""Check the proposed proven formula against full prime-exponent vectors.

Run probe.py 50000 first to create the temporary state file.
"""
import pickle,json
from pathlib import Path
base=Path(__file__).parent
N,spf,divs,c,D,logs=pickle.load((base/'state.pickle').open('rb'))
def tau(k):
    ans=1
    while k>1:
        p=spf[k];a=0
        while k%p==0:k//=p;a+=1
        ans*=a+1
    return ans
cases=0;bad=[]
for p in range(3,N+1):
    if spf[p]!=p:continue
    for k in range(2,min(p-1,(N+1)//p)+1):
        a=0;u=k
        while u%2==0:u//=2;a+=1
        magnitude=(a//2+1)*tau(u)-(a%2==0)
        assert magnitude>0
        for sign in (-1,1):
            n=k*p+sign
            if n>N:continue
            cases+=1
            if c[n].get(p,0)!=-magnitude:bad.append([p,k,sign,n,c[n].get(p,0),-magnitude])
out={'N':N,'applicable_triples':cases,'mismatches':bad,'formula':'v_p(c(kp+epsilon)) = -((floor(v2(k)/2)+1)*tau(odd_part(k)) - indicator(v2(k) even))','scope':'p odd prime; 2 <= k <= p-1; epsilon in {-1,+1}'}
text=json.dumps(out,indent=2)
(base/'large_prime_formula_check.json').write_text(text+'\n')
print(text)
assert not bad
