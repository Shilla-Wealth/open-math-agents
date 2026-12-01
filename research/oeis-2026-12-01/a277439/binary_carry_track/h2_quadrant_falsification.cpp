// Single capped test of the actual H2 two-neighbor quadrant conjecture.
// This does not extend the saved original-conjecture interval verification.
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using I = std::int64_t;
using II = __int128_t;
I checked(II x) {
  if (x<std::numeric_limits<I>::min() || x>std::numeric_limits<I>::max())
    throw std::overflow_error("signed integer overflow");
  return static_cast<I>(x);
}
int valuation(int n,int p) { int r=0; while(n%p==0){++r;n/=p;}return r; }
int main() {
  constexpr int limit=1000000;
  std::vector<int> lpf(limit+2,0);
  for(int p=2;p<=limit+1;++p)if(lpf[p]==0)
    for(int m=p;m<=limit+1;m+=p)lpf[m]=p;
  std::vector<std::array<I,2>> sums(limit+2), values(limit+1);
  I candidates=0,max_abs=0;
  int found=0;std::array<I,2> witness{};
  for(int n=2;n<=limit;++n) {
    std::array<I,2> s{};
    for(int i=0;i<2;++i){
      s[i]=checked(static_cast<II>(sums[n-1][i])+sums[n+1][i]);
      values[n][i]=checked(static_cast<II>(valuation(n,i?3:2))-s[i]);
      I a=values[n][i]<0?-values[n][i]:values[n][i];if(a>max_abs)max_abs=a;
    }
    if(n>2 && n%2==0) {
      bool both_prime=true,h2=true;
      for(int m:{n-1,n+1})if(lpf[m]!=m) {
        both_prime=false;
        if(static_cast<I>(lpf[m])*lpf[m]>=n+1)h2=false;
      }
      if(h2&&!both_prime){
        ++candidates;
        if(s[0]>=0 && s[1]>=0){found=n;witness=s;break;}
      }
    }
    for(int m=2*n;m<=limit+1;m+=n)
      for(int i=0;i<2;++i)sums[m][i]=checked(static_cast<II>(sums[m][i])+values[n][i]);
  }
  std::cout << "{\n  \"requested_ceiling\": "<<limit<<",\n"
            << "  \"actual_last_index\": "<<(found?found:limit)<<",\n"
            << "  \"H2_even_non_twin_candidates_tested\": "<<candidates<<",\n"
            << "  \"max_abs_coordinate_seen\": "<<max_abs<<",\n"
            << "  \"counterexample_to_quadrant_lemma\": "<<(found?"true":"false")<<",\n"
            << "  \"n\": "<<found<<",\n"
            << "  \"S2\": "<<witness[0]<<",\n"
            << "  \"S3\": "<<witness[1]<<",\n"
            << "  \"largest_neighbor_primes\": ["<<(found?lpf[found-1]:0)<<","<<(found?lpf[found+1]:0)<<"],\n"
            << "  \"claim\": \"Finite falsification test only. No original-conjecture counterexample or global proof.\"\n}\n";
}
