#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <string>
#include <stdexcept>
#include <unordered_map>
#include <vector>
using u64 = std::uint64_t;
using u128 = __uint128_t;

// Exact modular necessary condition for the branch consisting of two 5s and
// L-2 sevens: N=7(10^L-1)/9 - 2(10^j+1), j=3 (mod 6), 0<j<L.
// For L>=r+2, divisibility by its digit product forces
// 7*10^L - 18*10^j - 25 = 0 (mod 7^r).
void sparse(u64 B, unsigned r) {
  if(r<1 || r>20 || B<1 || B>100000000) throw std::invalid_argument("Supported sparse bounds: 1<=r<=20, 1<=B<=100000000");
  u64 M=1; for(unsigned k=0;k<r;k++) M*=7;
  if(B>=6*(M/7)) throw std::invalid_argument("Require B < 6*7^(r-1), the order of 10 modulo7^r");
  std::unordered_map<u64,u64> js;
  js.reserve(B/6+10);
  u64 x=1000%M, step=1000000%M;
  for(u64 j=3;j<B;j+=6) {js.emplace((18*x)%M,j);x=(u128)x*step%M;}
  u64 p10=10%M, step2=100%M, hits=0, checked=0;
  for(u64 L=1;L<=B;L+=2) {
    if(L>=r+2) {
      auto t=js.find((7*p10+M-(25%M))%M);
      ++checked;
      if(t!=js.end() && t->second<L) {
        ++hits; std::cout<<"SPARSE_HIT L="<<L<<" j="<<t->second<<" r="<<r<<"\n";
      }
    }
    p10=(u128)p10*step2%M;
  }
  std::cout<<"SPARSE_DONE max_length="<<B<<" modulus="<<M<<" odd_lengths_checked="<<checked<<" candidate_pairs="<<hits<<" stored_j="<<js.size()<<"\n";
}

u64 nodes=0, leaves=0, sum9=0, productpass=0, witnesses=0;
std::vector<u64> pow10(20,1);
// Construct the prefix after imposing the unique suffix required by 5^t.
// Exactly need5 further digits 5; other digits are 3,7,9.
void dfs(unsigned left,unsigned need5,u64 prefix,u64 product,unsigned sum,u64 suffix,unsigned sk,bool mixed) {
  if(need5>left)return;
  if(!left) {
    ++leaves;
    // Words consisting solely of 5,7 are included too; modulo9 is necessary
    // only if a digit3 or9 occurs.
    if(mixed && sum%9)return;
    ++sum9;
    u64 N=prefix*pow10[sk]+suffix;
    if(N%product)return;
    ++productpass;
    if(N>=10)std::cout<<"PRODUCT_PASS N="<<N<<" product="<<product<<" sum="<<sum<<" quotient="<<N/product<<" quotient_mod_sum="<<(N/product)%sum<<"\n";
    if((N/product)%sum)return;
    ++witnesses;std::cout<<"COUNTEREXAMPLE N="<<N<<" product="<<product<<" sum="<<sum<<"\n";
  } else {
    if(need5)dfs(left-1,need5-1,prefix*10+5,product*5,sum+5,suffix,sk,mixed);
    if(need5<left)for(unsigned d:{3,7,9})dfs(left-1,need5,prefix*10+d,product*d,sum+d,suffix,sk,mixed||d!=7);
  }
}
void exhaustive(unsigned first,unsigned last) {
  if(first<1 || first%2==0 || last>19 || last<first) throw std::invalid_argument("Supported exhaustive bounds: odd first>=1, first<=last<=19");
  for(unsigned i=1;i<pow10.size();i++)pow10[i]=pow10[i-1]*10;
  const std::vector<std::string> tails={"","5","75","375","9375","59375","359375","3359375","93359375"};
  for(unsigned L=first;L<=last;L+=2) {
    leaves=sum9=productpass=witnesses=0;
    auto t0=std::chrono::steady_clock::now();
    for(unsigned t=0;t<tails.size() && t<=L;t++) {
      std::string s=tails[t];unsigned s5=0,ssum=0;u64 sp=1,sv=0;bool mixed=false;
      for(char ch:s) {unsigned d=ch-'0';s5+=d==5;ssum+=d;sp*=d;sv=sv*10+d;mixed|=d==3||d==9;}
      if(s5<=t && t-s5<=L-s.size())dfs(L-s.size(),t-s5,0,sp,ssum,sv,s.size(),mixed);
    }
    auto dt=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
    std::cout<<"EXHAUSTIVE_DONE length="<<L<<" tail_compatible_words="<<leaves<<" sum9_or_unmixed="<<sum9<<" digit_product_divides="<<productpass<<" witnesses="<<witnesses<<" seconds="<<dt<<"\n"<<std::flush;
  }
}
int main(int argc,char**argv) {
  try {
    if(argc>=2 && std::string(argv[1])=="sparse")sparse(argc>=3?std::stoull(argv[2]):10000000,argc>=4?std::stoul(argv[3]):16);
    else exhaustive(argc>=2?std::stoul(argv[1]):1,argc>=3?std::stoul(argv[2]):17);
  } catch(const std::exception& e) {std::cerr<<e.what()<<"\n";return 2;}
}
