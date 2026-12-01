#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using u64=std::uint64_t;using u128=__uint128_t;
struct Rec {u64 n=0,p=1,smooth=0;unsigned v3=0,v7=0,a=0,c=0;};
Rec bestAll,bestMixed;u64 leaves=0,violations=0,mixedViolations=0;
void dfs(unsigned left,u64 n,u64 p,unsigned a,unsigned c) {
 if(left) {for(unsigned d:{3,7,9}) dfs(left-1,10*n+d,p*d,a+(d==3?1:d==9?2:0),c+(d==7));return;}
 leaves++;u64 q=n,sm=1;unsigned r=0,s=0;
 while(q%3==0){q/=3;sm*=3;r++;}
 while(q%7==0){q/=7;sm*=7;s++;}
 Rec x{n,p,sm,r,s,a,c};
 if((u128)sm*bestAll.p>(u128)bestAll.smooth*p)bestAll=x;
 if(a && c && (u128)sm*bestMixed.p>(u128)bestMixed.smooth*p)bestMixed=x;
 violations+=sm>p;if(a && c)mixedViolations+=sm>p;
}
void out(const char*kind,const Rec&x) {std::cout<<" "<<kind<<"="<<x.n<<","<<x.p<<","<<x.smooth<<","<<x.v3<<","<<x.v7<<","<<x.a<<","<<x.c;}
int main(int argc,char**argv){
 unsigned minimum=argc>1?std::stoul(argv[1]):1;
 unsigned maximum=argc>2?std::stoul(argv[2]):13;
 if(!minimum || minimum%2==0 || maximum%2==0 || maximum>19 || minimum>maximum)
  throw std::invalid_argument("odd minimum and maximum required, 1<=minimum<=maximum<=19");
 for(unsigned L=minimum;L<=maximum;L+=2){bestAll={};bestMixed={};leaves=violations=mixedViolations=0;dfs(L,0,1,0,0);std::cout<<"L="<<L<<" words="<<leaves<<" weighted_violations="<<violations<<" mixed_weighted_violations="<<mixedViolations;out("best_all",bestAll);out("best_mixed",bestMixed);std::cout<<"\n";}
}
