// Exact suffix sieve for structured A398769 attacks.
// Outputs exponent triples to be checked independently using Python integers.
// Enumerates h*3^a*5^b*7^c for h=1 or a prime <=H other than 2,3,5,7.
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using u64=std::uint64_t;
using u128=__uint128_t;
constexpr u64 M=1000000000000ULL;
bool allowed(u64 n) {
  for(int i=0;i<12;i++) {
    const unsigned d=n%10;
    if(d!=3 && d!=5 && d!=7 && d!=9)return false;
    n/=10;
  }
  return true;
}
int main(int argc,char**argv) {
  if(argc!=4 && argc!=5)throw std::invalid_argument("usage: smooth_attack A C H [fixed_cofactor]");
  const u64 Ain=std::stoull(argv[1]),Cin=std::stoull(argv[2]),Hin=std::stoull(argv[3]);
  if(Ain>1000 || Cin>1000 || Hin>10000)throw std::invalid_argument("bounds exceed audited range");
  const unsigned A=Ain,C=Cin,H=Hin;
  std::vector<unsigned> hs={1};
  for(unsigned h=11;h<=H;h+=2) {
    bool prime=true;
    for(unsigned p=3;p*p<=h;p+=2)if(h%p==0){prime=false;break;}
    if(prime)hs.push_back(h);
  }
  if(argc==5) {
    const u64 hin=std::stoull(argv[4]);
    if(hin<1 || hin>1000000000)throw std::invalid_argument("fixed cofactor outside audited range");
    hs={static_cast<unsigned>(hin)};
  }
  u64 count=0,survivors=0;
  for(unsigned h:hs) {
    u64 p3=1;
    for(unsigned a=0;a<=A;a++) {
      u64 p5=1;
      for(unsigned b=0;b<=8;b++) {
        u64 residue=(u128)p3*p5%M*h%M;
        for(unsigned c=0;c<=C;c++) {
          count++;
          // a+c<26 may have fewer than12 digits. Keep them unconditionally.
          // For a+c>=26, N>=3^26>M, so a12-digit suffix is present.
          if(a+c<26 || allowed(residue)) {
            survivors++;
            std::cout<<h<<' '<<a<<' '<<b<<' '<<c<<' '<<residue<<'\n';
          }
          residue=residue*7%M;
        }
        p5=p5*5%M;
      }
      p3=p3*3%M;
    }
  }
  std::cerr<<"enumerated="<<count<<" suffix_survivors="<<survivors<<" h_count="<<hs.size()<<" a_max="<<A<<" c_max="<<C<<" h_max="<<H<<" fixed_cofactor="<<(argc==5?argv[4]:"none")<<" modulus="<<M<<'\n';
}
