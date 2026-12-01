#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>

using i32 = std::int32_t;
using i64 = std::int64_t;
using i128 = __int128_t;

i32 checked(i64 x) {
  if (x < std::numeric_limits<i32>::min() || x > std::numeric_limits<i32>::max())
    throw std::overflow_error("signed 32-bit accumulation overflow");
  return static_cast<i32>(x);
}

// Exact sieve of the full valuations and the positive odd-coefficient sector.
// The latter uses only odd quotients q>=3, independently of alias enumeration.
int main(int argc, char **argv) {
  try {
    const int N = argc > 1 ? std::stoi(argv[1]) : 10000000;
    if (N < 3 || N > 100000000)
      throw std::invalid_argument("Require 3 <= N <= 100000000");
    std::ofstream out("collinear_sectors.csv"), small("sector_first_2000.csv");
    if (!out || !small) throw std::runtime_error("Cannot open outputs");
    out << "n,s2,s3,u2,u3,v2,v3,orientation,ratio_num,ratio_den\n";
    small << "n,s2,s3,o2,o3,u2,u3,v2,v3\n";
    std::vector<i32> d2(N+2), d3(N+2), o2sum(N+2), o3sum(N+2);
    std::vector<bool> prime(N+2, true);
    prime[0] = prime[1] = false;
    for (int p=2; (i64)p*p <= N+1; ++p)
      if (prime[p]) for (int m=p*p; m <= N+1; m+=p) prime[m]=false;
    i64 collinear=0, antiparallel=0, reinforcing=0, jointzero=0;
    i64 determinant_positive=0, determinant_negative=0, determinant_zero=0;
    i64 maxabs=0, maxodd=0;
    auto start = std::chrono::steady_clock::now();
    for (int n=2; n <= N; ++n) {
      int a=n, vp2=0, vp3=0;
      while (a%2==0) { ++vp2; a/=2; }
      while (a%3==0) { ++vp3; a/=3; }
      i32 s2=checked((i64)d2[n-1]+d2[n+1]);
      i32 s3=checked((i64)d3[n-1]+d3[n+1]);
      i32 e2=checked((i64)vp2-s2), e3=checked((i64)vp3-s3);
      const bool even = n%2==0;
      i32 o2=checked((i64)even+o2sum[n-1]+o2sum[n+1]);
      i32 o3=checked((i64)(even ? 0 : vp3)+o3sum[n-1]+o3sum[n+1]);
      i64 u2=(even ? 1 : 0)-(even ? (i64)o2 : -(i64)o2);
      i64 u3=(even ? 0 : vp3)-(even ? -(i64)o3 : (i64)o3);
      i64 v2=(i64)s2-u2, v3=(i64)s3-u3;
      maxabs=std::max({maxabs,std::abs((i64)e2),std::abs((i64)e3)});
      maxodd=std::max({maxodd,(i64)o2,(i64)o3});
      if (n<=2000)
        small<<n<<','<<s2<<','<<s3<<','<<o2<<','<<o3<<','<<u2<<','<<u3<<','<<v2<<','<<v3<<'\n';
      bool twin=n>2 && prime[n-1] && prime[n+1];
      if (n>2 && !twin) {
        i128 det=(i128)u2*v3-(i128)u3*v2;
        i128 dot=(i128)u2*v2+(i128)u3*v3;
        determinant_positive+=det>0;
        determinant_negative+=det<0;
        determinant_zero+=det==0;
        if (!s2 && !s3) ++jointzero;
        if (det==0 && (u2 || u3) && (v2 || v3)) {
          ++collinear;
          bool anti=dot<0;
          antiparallel+=anti; reinforcing+=!anti;
          i64 aa=u2 ? v2 : v3, bb=u2 ? u2 : u3;
          if (bb<0) { aa=-aa; bb=-bb; }
          i64 g=std::gcd(std::abs(aa),bb);
          out<<n<<','<<s2<<','<<s3<<','<<u2<<','<<u3<<','<<v2<<','<<v3<<','
             <<(anti ? "opposite" : "same")<<','<<aa/g<<','<<bb/g<<'\n';
          if (anti && antiparallel<=20)
            std::cout<<"ANTIPARALLEL n="<<n<<" U=("<<u2<<','<<u3<<") V=("<<v2<<','<<v3
                     <<") ratio="<<aa/g<<'/'<<bb/g<<'\n'<<std::flush;
        }
      }
      for (int m=n+n; m<=N+1; m+=n) {
        d2[m]=checked((i64)d2[m]+e2);
        d3[m]=checked((i64)d3[m]+e3);
      }
      for (i64 m=(i64)3*n; m<=N+1; m+=(i64)2*n) {
        o2sum[m]=checked((i64)o2sum[m]+o2);
        o3sum[m]=checked((i64)o3sum[m]+o3);
      }
    }
    std::cout<<"N="<<N<<" collinear_nonzero="<<collinear<<" antiparallel="<<antiparallel
      <<" reinforcing="<<reinforcing<<" jointzero_non_twin="<<jointzero
      <<" det_negative="<<determinant_negative<<" det_zero="<<determinant_zero
      <<" det_positive="<<determinant_positive<<" max_abs_valuation="<<maxabs
      <<" max_odd_count="<<maxodd<<" seconds="
      <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';
  } catch (const std::exception &e) {
    std::cerr<<e.what()<<'\n'; return 2;
  }
}
