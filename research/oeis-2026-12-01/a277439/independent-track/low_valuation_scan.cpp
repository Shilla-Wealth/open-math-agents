#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using i32=std::int32_t;using i64=std::int64_t;
i32 checked(i64 x){if(x<std::numeric_limits<i32>::min()||x>std::numeric_limits<i32>::max())throw std::overflow_error("signed32 valuation overflow");return (i32)x;}
int main(int argc,char**argv){
 try{
  int N=argc>1?std::stoi(argv[1]):100000000;
  if(N<3||N>500000000)throw std::invalid_argument("3<=N<=500000000 required");
  std::ofstream joint("joint_zeros.csv"),dz("d_joint_zeros.csv"),small("first_2000.csv");
  joint<<"n,s2,s3\n";dz<<"m,v2d,v3d,m_minus_2_prime,m_plus_2_prime\n";small<<"n,s2,s3,v2c,v3c\n";
  std::vector<i32>d2(N+2),d3(N+2);std::vector<bool>prime(N+4,true);prime[0]=prime[1]=false;
  for(int p=2;(i64)p*p<=N+3;p++)if(prime[p])for(int k=p*p;k<=N+3;k+=p)prime[k]=false;
  auto start=std::chrono::steady_clock::now();i64 maxabs=0;int jointcount=0,zero2=0,zero3=0,dcount=0,twins=0;
  for(int n=2;n<=N;n++){
   int a=n,v2=0,v3=0;while(a%2==0){v2++;a/=2;}while(a%3==0){v3++;a/=3;}
   i32 s2=checked((i64)d2[n-1]+d2[n+1]),s3=checked((i64)d3[n-1]+d3[n+1]);
   i32 c2=checked((i64)v2-s2),c3=checked((i64)v3-s3);
   maxabs=std::max<i64>({maxabs,std::llabs((i64)c2),std::llabs((i64)c3),std::llabs((i64)d2[n]),std::llabs((i64)d3[n])});
   bool twin=n>2&&prime[n-1]&&prime[n+1];twins+=twin;
   if(n<=2000)small<<n<<','<<s2<<','<<s3<<','<<c2<<','<<c3<<'\n';
   if(!twin&&n>2){zero2+=s2==0;zero3+=s3==0;if(!s2&&!s3){jointcount++;joint<<n<<",0,0\n";std::cout<<"JOINT_ZERO "<<n<<'\n'<<std::flush;}}
   if(!prime[n]&&!d2[n]&&!d3[n]){dcount++;dz<<n<<",0,0,"<<prime[n-2]<<','<<prime[n+2]<<'\n';}
   for(int m=n+n;m<=N+1;m+=n){d2[m]=checked((i64)d2[m]+c2);d3[m]=checked((i64)d3[m]+c3);}
  }
  std::cout<<"N="<<N<<" twin_centers="<<twins<<" zero2_non_twins="<<zero2<<" zero3_non_twins="<<zero3<<" joint_zeros_non_twins="<<jointcount<<" composite_D_joint_zeros="<<dcount<<" maxabs="<<maxabs<<" seconds="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';
 }catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}
}
