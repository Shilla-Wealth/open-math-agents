// Investigate the largest prime source in the full recurrence dependency graph.
// This does not track cancellation and is not a proof of the conjecture.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

int main(int argc, char** argv) {
  const uint32_t limit = argc > 1 ? std::strtoul(argv[1], nullptr, 10) : 10000000;
  if (limit < 3 || limit > 1000000000u) return 2;
  std::vector<uint32_t> gpf(limit + 2, 0), dmax(limit + 2, 0);
  for (uint32_t p = 2; p <= limit + 1; ++p)
    if (gpf[p] == 0)
      for (uint64_t m = p; m <= limit + 1; m += p) gpf[m] = p;
  uint64_t count = 0, over1 = 0, over2 = 0;
  uint32_t record_n = 0, record_p = 1;
  for (uint32_t n = 2; n <= limit; ++n) {
    const uint32_t p = std::max(dmax[n - 1], dmax[n + 1]);
    if (n > 2 && p != 0) {
      ++count;
      if (uint64_t(n) > uint64_t(p) * p) ++over1;
      if (uint64_t(n) > 2 * uint64_t(p) * p) ++over2;
      // uint128 avoids overflow in cross-multiplication of record ratios.
      if ((__uint128_t)n * record_p * record_p >
          (__uint128_t)record_n * p * p) {
        record_n = n; record_p = p;
        std::cout << "record," << n << ',' << p << ','
                  << double(n) / (uint64_t(p) * p) << '\n';
      }
    }
    const uint32_t source_max = std::max(gpf[n], p);
    for (uint64_t m = 2 * uint64_t(n); m <= limit + 1; m += n)
      dmax[m] = std::max(dmax[m], source_max);
  }
  std::cout << "summary," << limit << ',' << count << ',' << over1 << ','
            << over2 << ',' << record_n << ',' << record_p << '\n';
}
