#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
long long checked_add(long long a,long long b){
 __int128 v=(__int128)a+b;
 if(v<std::numeric_limits<long long>::min()||v>std::numeric_limits<long long>::max())throw std::overflow_error("valuation integer overflow");
 return (long long)v;
}
long long checked_sub(long long a,long long b){
 __int128 v=(__int128)a-b;
 if(v<=std::numeric_limits<long long>::min()||v>std::numeric_limits<long long>::max())throw std::overflow_error("valuation integer overflow");
 return (long long)v;
}
int main(int argc,char**argv){
 int nmax=argc>1?std::stoi(argv[1]):10000000;
 if(nmax<2||nmax>100000000){std::cerr<<"Require 2 <= N <= 100000000\n";return 2;}
 std::string prefix=argc>2?argv[2]:".";
 std::ofstream ex2(prefix+"/v2_zero_non_twins.csv"),ex3(prefix+"/v3_zero_non_twins.csv"),small(prefix+"/valuations_first_2000.csv");
 if(!ex2||!ex3||!small){std::cerr<<"Cannot open output files\n";return 2;}
 for(auto out:{&ex2,&ex3,&small})*out<<"n,s2,s3,v2_c,v3_c,n_minus_1_prime,n_plus_1_prime\n";
 std::vector<long long> d2(nmax+2),d3(nmax+2);
 std::vector<bool> prime(nmax+2,true);prime[0]=prime[1]=false;
 for(int p=2;(long long)p*p<=nmax+1;p++)if(prime[p])for(int j=p*p;j<=nmax+1;j+=p)prime[j]=false;
 long long maxabs=0; int zeros2=0,zeros3=0,both=0,twins=0,bad=0;
 auto start=std::chrono::steady_clock::now();
 for(int n=2;n<=nmax;n++){
  int a=n,v2=0,v3=0;while(a%2==0){v2++;a/=2;}while(a%3==0){v3++;a/=3;}
  long long s2=checked_add(d2[n-1],d2[n+1]),s3=checked_add(d3[n-1],d3[n+1]);
  long long c2=checked_sub(v2,s2),c3=checked_sub(v3,s3);
  maxabs=std::max({maxabs,std::llabs(c2),std::llabs(c3)});
  bool twin=n>2&&prime[n-1]&&prime[n+1];twins+=twin;
  auto row=[&](std::ostream&out){out<<n<<','<<s2<<','<<s3<<','<<c2<<','<<c3<<','<<prime[n-1]<<','<<prime[n+1]<<'\n';};
  if(n<=2000)row(small);
  if(!twin&&n>2){zeros2+=s2==0;zeros3+=s3==0;if(!s2)row(ex2);if(!s3)row(ex3);if(!s2&&!s3){bad++;std::cout<<"joint_zero_non_twin "<<n<<"\n";}}
  for(int m=n+n;m<=nmax+1;m+=n){d2[m]=checked_add(d2[m],c2);d3[m]=checked_add(d3[m],c3);}
 }
 std::cout<<"N="<<nmax<<" twins="<<twins<<" zeros2_non_twin="<<zeros2<<" zeros3_non_twin="<<zeros3<<" jointlyzero_non_twin="<<bad<<" max_abs_valuation="<<maxabs<<" seconds="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"\n";
}
