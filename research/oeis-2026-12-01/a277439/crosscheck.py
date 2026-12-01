"""Independent direct implementation of the original indexed rational recurrence."""
from fractions import Fraction
import csv,json
from pathlib import Path
base=Path(__file__).parent
rows=list(csv.DictReader((base/'valuations_first_2000.csv').open()))
N=2000
c=[Fraction(0)]*(N+1);c[1]=Fraction(1)
def valuation(q,p):
    a,b=q.numerator,q.denominator;e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e
for n in range(2,N+1):
    q=Fraction(n)
    for i in range(1,n):
        for m in(n+1,n-1):
            d=m//(i+1)
            if d<n and m%(i+1)==0:q/=c[d]
    c[n]=q
    row=rows[n-2]
    assert int(row['n'])==n
    assert valuation(q,2)==int(row['v2_c']),(n,q,row)
    assert valuation(q,3)==int(row['v3_c']),(n,q,row)
    assert valuation(Fraction(n)/q,2)==int(row['s2']),(n,q,row)
    assert valuation(Fraction(n)/q,3)==int(row['s3']),(n,q,row)
out={'N':N,'checked':'direct original two indexed rational products vs C++ integer valuation sieve','all_matched':True,'first_odd_positive_v2':next({'n':n,'c':str(c[n]),'v2':valuation(c[n],2)} for n in range(3,N+1,2) if valuation(c[n],2)>0),'first_odd_zero_v2':next({'n':n,'c':str(c[n])} for n in range(3,N+1,2) if valuation(c[n],2)==0),'c20':str(c[20]),'c85':str(c[85])}
text=json.dumps(out,indent=2)
(base/'crosscheck_results.json').write_text(text+'\n')
print(text)
