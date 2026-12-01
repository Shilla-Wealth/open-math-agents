#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <unordered_map>
#include <vector>
using u64=std::uint64_t;using i64=std::int64_t;using i32=std::int32_t;
struct V{i64 a=0,b=0;};
i64 check(__int128 x){if(x<std::numeric_limits<i64>::min()||x>std::numeric_limits<i64>::max())throw std::overflow_error("int64 overflow");return x;}
V add(V x,V y){return {check((__int128)x.a+y.a),check((__int128)x.b+y.b)};}
u64 SMALL,MAXROOT;std::vector<i32>base;std::vector<int>primes;
std::unordered_map<u64,V>dm,cm;
auto run_start=std::chrono::steady_clock::now();
std::vector<std::pair<u64,int>> factor(u64 n){
 if(n>MAXROOT+1)throw std::runtime_error("factor bound violated");
 std::vector<std::pair<u64,int>>fs;u64 x=n;
 for(u64 p:primes){if(p*p>x)break;if(x%p==0){int e=0;do{x/=p;e++;}while(x%p==0);fs.push_back({p,e});}}
 if(x>1)fs.push_back({x,1});return fs;
}
V C(u64 n);
V D(u64 n){
 if(n<4)return{};
 auto it=dm.find(n);if(it!=dm.end())return it->second;
 if(dm.size()>=5000000)throw std::runtime_error("unresolved: 5-million-node verification budget");
 if((dm.size()&8191)==0 && std::chrono::duration<double>(std::chrono::steady_clock::now()-run_start).count()>30)throw std::runtime_error("unresolved: 30-second verification budget");
 auto fs=factor(n);if(fs.size()==1&&fs[0].second==1){dm[n]={};return{};}
 std::vector<u64>ds{1};
 for(auto [p,e]:fs){auto old=ds.size();u64 power=1;for(int i=0;i<e;i++){power*=p;for(std::size_t k=0;k<old;k++)ds.push_back(ds[k]*power);}}
 V val;for(auto d:ds)if(d>1&&d<n)val=add(val,C(d));dm[n]=val;return val;
}
V C(u64 n){
 if(n<=SMALL)return{base[2*n],base[2*n+1]};
 auto it=cm.find(n);if(it!=cm.end())return it->second;
 u64 a=n;i64 v2=0,v3=0;while(a%2==0){a/=2;v2++;}while(a%3==0){a/=3;v3++;}
 V den=add(D(n-1),D(n+1));V val{check((__int128)v2-den.a),check((__int128)v3-den.b)};cm[n]=val;return val;
}
void print_factors(u64 n){auto fs=factor(n);std::cout<<'[';for(std::size_t i=0;i<fs.size();i++){if(i)std::cout<<',';std::cout<<'['<<fs[i].first<<','<<fs[i].second<<']';}std::cout<<']';}
int main(int argc,char**argv){try{
 std::vector<u64>targets;
 for(int k=1;k<argc;k++)targets.push_back(std::stoull(argv[k]));
 if(targets.empty())targets={100962049,3222617399,2218993446251,5168247530883};
 MAXROOT=*std::max_element(targets.begin(),targets.end());if(MAXROOT>2000000000000000ULL)throw std::invalid_argument("trial-division verifier limit is 2e15");
 std::ifstream in("valuation_base.bin",std::ios::binary);in.read((char*)&SMALL,8);if(!in||SMALL>100000000)throw std::runtime_error("invalid base");
 base.resize(2*(SMALL+1));in.read((char*)base.data(),base.size()*sizeof(i32));if(!in)throw std::runtime_error("short base");
 if(base[4]!=1||base[5]!=0||base[6]!=-1||base[7]!=1)throw std::runtime_error("incorrect base encoding");
 u64 lim=std::sqrt((long double)(MAXROOT+1));while((__uint128_t)(lim+1)*(lim+1)<=MAXROOT+1)lim++;while((__uint128_t)lim*lim>MAXROOT+1)lim--;
 std::vector<bool>isp(lim+1,true);if(lim>0)isp[0]=isp[1]=false;
 for(u64 p=2;p<=lim;p++)if(isp[p]){primes.push_back(p);if(p*p<=lim)for(u64 j=p*p;j<=lim;j+=p)isp[j]=false;}
 for(auto n:targets){auto start=std::chrono::steady_clock::now();V l=D(n-1),r=D(n+1),s=add(l,r);
  std::cout<<"{\"n\":"<<n<<",\"left\":["<<l.a<<','<<l.b<<"],\"right\":["<<r.a<<','<<r.b<<"],\"s2\":"<<s.a<<",\"s3\":"<<s.b<<",\"left_factors\":";print_factors(n-1);std::cout<<",\"right_factors\":";print_factors(n+1);std::cout<<",\"D_nodes\":"<<dm.size()<<",\"C_nodes\":"<<cm.size()<<",\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"}\n"<<std::flush;
 }
}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}}
