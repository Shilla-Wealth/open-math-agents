#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <set>
#include <string>
#include <vector>

using u64 = std::uint64_t;
using u128 = __uint128_t;

static std::vector<bool> prime;
static u64 digit_sum(u64 n, u64 b) {
  if (b == 2) return __builtin_popcountll(n);
  u64 s = 0;
  while (n) { s += n % b; n /= b; }
  return s;
}
static bool isprime(u64 n) {
  if (n < prime.size()) return prime[n];
  if (n < 2 || n % 2 == 0) return n == 2;
  for (u64 d = 3; d <= n / d; d += 2) if (n % d == 0) return false;
  return true;
}
static u64 witness(u64 n, u64 *sum = nullptr) {
  for (u64 b=2; b <= n / b; ++b) {
    u64 s = digit_sum(n,b);
    if (isprime(s)) { if(sum) *sum = s; return b; }
  }
  return 0;
}
static void init() {
  prime.assign(1000001,true); prime[0]=prime[1]=false;
  for (u64 d=2; d<=1000; ++d) if(prime[d])
    for(u64 j=d*d; j<prime.size(); j+=d) prime[j]=false;
}
int main(int argc, char** argv) {
  init();
  if (argc < 3) { std::cerr << "Usage: search scan MAX | list PATH\n"; return 1; }
  auto start=std::chrono::steady_clock::now();
  std::string mode=argv[1];
  u64 count=0,maxbase=0,record_n=0,record_sum=0;
  std::map<u64,u64> hist;
  std::vector<u64> exceptions;
  auto check=[&](u64 n) {
    u64 s=0,b=witness(n,&s);
    ++count; ++hist[b];
    if (!b) { exceptions.push_back(n); std::cout << "EXCEPTION " << n << '\n' << std::flush; }
    if(b>maxbase) { maxbase=b; record_n=n; record_sum=s;
      std::cout << "RECORD " << n << " base " << b << " sum " << s << '\n' << std::flush; }
  };
  if(mode=="scan") {
    u64 end=std::stoull(argv[2]);
    for(u64 n=1;n<=end;++n) check(n);
  } else if(mode=="list") {
    std::ifstream in(argv[2]); u64 n;
    while(in>>n) if(n) check(n);
  } else return 2;
  double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
  std::cout << "SUMMARY count " << count << " seconds " << seconds
            << " maxbase " << maxbase << " record_n " << record_n << " record_sum " << record_sum << '\n';
  std::cout << "EXCEPTIONS"; for(auto n:exceptions)std::cout << ' ' << n; std::cout << '\n';
  std::cout << "HIST"; for(auto [b,c]:hist)std::cout << ' ' << b << ':' << c; std::cout << '\n';
}
