#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <chrono>
using u64=std::uint64_t;
// A fixed, deterministic linear map from rational squareclasses to F2^64.
// Unsigned wraparound is part of the definition; it is not integer overflow.
u64 label(u64 p){u64 z=p+0x9e3779b97f4a7c15ULL;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
int main(int argc,char**argv){try{
 int N=argc>1?std::stoi(argv[1]):10000000;if(N<3||N>100000000)throw std::invalid_argument("3<=N<=100000000");
 std::vector<int>spf(N+2);std::vector<u64>d(N+2);
 for(int p=2;(long long)p*p<=N+1;p++)if(!spf[p])for(int m=p*p;m<=N+1;m+=p)if(!spf[m])spf[m]=p;
 std::ofstream out("squareclass_candidates.csv"),dz("d_squareclass_candidates.csv"),first("squareclass_first_2000.csv");
 out<<"n\n";dz<<"m\n";first<<"n,s_hash,c_hash,d_hash\n";
 auto begin=std::chrono::steady_clock::now();int candidates=0,dcandidates=0,twins=0;
 for(int n=2;n<=N;n++){
  int x=n;u64 h=0;
  while(x>1){int p=spf[x]?spf[x]:x;bool odd=false;while(x%p==0){x/=p;odd=!odd;}if(odd)h^=label(p);}
  u64 s=d[n-1]^d[n+1],c=h^s;
  bool twin=n>2&&!spf[n-1]&&!spf[n+1];twins+=twin;
  if(n>2&&!twin&&!s){candidates++;out<<n<<'\n';std::cout<<"SQUARECLASS_CANDIDATE "<<n<<'\n'<<std::flush;}
  if(spf[n]&&!d[n]){dcandidates++;dz<<n<<'\n';}
  if(n<=2000)first<<n<<','<<s<<','<<c<<','<<d[n]<<'\n';
  for(int m=n+n;m<=N+1;m+=n)d[m]^=c;
 }
 std::cout<<"N="<<N<<" twin_centers="<<twins<<" non_twin_squareclass_candidates="<<candidates<<" composite_D_squareclass_candidates="<<dcandidates<<" seconds="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-begin).count()<<'\n';
}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}}
