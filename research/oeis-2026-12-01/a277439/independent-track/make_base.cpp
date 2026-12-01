#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using i32=std::int32_t;using i64=std::int64_t;
i32 check(i64 a){if(a<std::numeric_limits<i32>::min()||a>std::numeric_limits<i32>::max())throw std::overflow_error("int32 overflow");return a;}
int main(int argc,char**argv){try{
 std::uint64_t N=argc>1?std::stoull(argv[1]):10000000;
 if(N<2||N>100000000)throw std::invalid_argument("2<=N<=100000000");
 std::ofstream out("valuation_base.bin",std::ios::binary);if(!out)throw std::runtime_error("cannot open base file");
 out.write((char*)&N,8);i32 pair[2]={0,0};out.write((char*)pair,8);out.write((char*)pair,8);
 std::vector<i32>d2(N+2),d3(N+2);
 for(std::uint64_t n=2;n<=N;n++){
  auto a=n;int v2=0,v3=0;while(a%2==0){a/=2;v2++;}while(a%3==0){a/=3;v3++;}
  pair[0]=check((i64)v2-d2[n-1]-d2[n+1]);pair[1]=check((i64)v3-d3[n-1]-d3[n+1]);out.write((char*)pair,8);
  for(auto m=n+n;m<=N+1;m+=n){d2[m]=check((i64)d2[m]+pair[0]);d3[m]=check((i64)d3[m]+pair[1]);}
 }
 std::cout<<"Wrote exact c2,c3 table through "<<N<<"; binary format little-endian on this host: uint64N followedby N+1 pairsofint32.\n";
}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}}
