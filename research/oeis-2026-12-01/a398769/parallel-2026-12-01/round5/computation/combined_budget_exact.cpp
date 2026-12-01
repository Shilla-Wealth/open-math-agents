// Exact, bounded count-profile attack on the proposed combined budget.
// Every suffix-compatible multiset permutation is visited exactly once.
// Input lines: label L a b c d R beta gamma suffix ("_" means empty).
// No numeric solver, floating arithmetic, or heuristic exclusion is used.
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

using U=unsigned __int128;
const U UMAX=~U(0);
U mul(U a,U b){assert(!b || a<=UMAX/b);return a*b;}
U power(unsigned a,unsigned e){U q=1;while(e--)q=mul(q,a);return q;}
std::string decimal(U n){std::string s;do{s.push_back(char('0'+n%10));n/=10;}while(n);return std::string(s.rbegin(),s.rend());}

struct Search{
    std::array<int,4> counts;
    const std::array<int,4> digits{3,5,7,9};
    U modulus,suffix,power10;
    uint64_t visited=0,hits=0;
    std::vector<std::string> witnesses;
    void run(int left,U prefix){
        if(!left){
            ++visited;
            U n=mul(prefix,power10)+suffix;
            if(n%modulus==0){
                ++hits;
                if(witnesses.size()<100)witnesses.push_back(decimal(n));
            }
            return;
        }
        for(int j=0;j<4;++j)if(counts[j]){
            --counts[j];run(left-1,mul(prefix,10)+digits[j]);++counts[j];
        }
    }
};

int main(){
    std::string label,suffix;
    int length,a,b,c,d,r,beta,gamma;
    while(std::cin>>label>>length>>a>>b>>c>>d>>r>>beta>>gamma>>suffix){
        auto start=std::chrono::steady_clock::now();
        assert(length>0 && length<=35 && length%2==1);
        assert(a>=0 && b>=0 && c>=0 && d>=0 && a+b+c+d==length);
        assert(r>=0 && beta>=0 && gamma>=0);
        if(suffix=="_")suffix="";
        assert(int(suffix.size())==beta && beta<=length);
        Search s;s.counts={a,b,c,d};s.suffix=0;s.power10=power(10,beta);
        for(char ch:suffix){
            int digit=ch-'0';assert(digit==3 || digit==5 || digit==7 || digit==9);
            --s.counts[(digit-3)/2];s.suffix=10*s.suffix+digit;
        }
        for(int count:s.counts)assert(count>=0);
        s.modulus=mul(mul(power(3,r),power(5,beta)),power(7,gamma));
        // This bounds every constructed integer and proves no silent overflow.
        U max_decimal=power(10,length);assert(max_decimal<=UMAX-9);
        s.run(length-beta,0);
        double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        std::cout<<"{\"label\":\""<<label<<"\",\"visited\":"<<s.visited
                 <<",\"hits\":"<<s.hits<<",\"modulus\":\""<<decimal(s.modulus)
                 <<"\",\"seconds\":"<<seconds<<",\"witnesses\":[";
        for(size_t i=0;i<s.witnesses.size();++i){if(i)std::cout<<',';std::cout<<'\"'<<s.witnesses[i]<<'\"';}
        std::cout<<"]}"<<std::endl;
    }
    assert(std::cin.eof());
}
