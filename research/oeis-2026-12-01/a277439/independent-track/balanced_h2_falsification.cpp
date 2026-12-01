#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using i64 = std::int64_t;
using i128 = __int128_t;

i64 checked(i128 value) {
  if (value < std::numeric_limits<i64>::min() ||
      value > std::numeric_limits<i64>::max())
    throw std::overflow_error("int64 accumulation overflow");
  return static_cast<i64>(value);
}

std::string decimal(i128 value) {
  if (!value) return "0";
  const bool negative = value < 0;
  if (negative) value = -value;
  std::string out;
  while (value) { out += static_cast<char>('0' + value % 10); value /= 10; }
  if (negative) out += '-';
  std::reverse(out.begin(), out.end());
  return out;
}

// Deliberately scoped: this tests only the conjectured determinant sign for
// non-twin H2 indices divisible by six.  It stops at the first violation.
int main(int argc, char **argv) {
  try {
    const int N = argc > 1 ? std::stoi(argv[1]) : 1000000;
    if (N < 6 || N > 1000000)
      throw std::invalid_argument("Require 6 <= bound <= 1000000");
    const auto start = std::chrono::steady_clock::now();
    std::vector<int> gpf(N + 2);
    for (int p = 2; p <= N + 1; ++p)
      if (gpf[p] == 0)
        for (int m = p; m <= N + 1; m += p) gpf[m] = p;
    std::vector<i64> d2(N + 2), d3(N + 2), os2(N + 2), os3(N + 2);
    i64 candidates = 0, both_composite_candidates = 0, zero_u_excluded = 0;
    i64 max_abs_valuation = 0, max_odd_sector = 0;
    bool failed = false;
    int last_n = 1;
    std::cout << "{\n  \"requested_bound\": " << N;
    for (int n = 2; n <= N; ++n) {
      last_n = n;
      int v2 = 0, v3 = 0, a = n;
      while (a % 2 == 0) { ++v2; a /= 2; }
      a = n;
      while (a % 3 == 0) { ++v3; a /= 3; }
      const i64 s2 = checked((i128)d2[n - 1] + d2[n + 1]);
      const i64 s3 = checked((i128)d3[n - 1] + d3[n + 1]);
      const i64 e2 = checked((i128)v2 - s2);
      const i64 e3 = checked((i128)v3 - s3);
      const bool even = n % 2 == 0;
      const i64 o2 = checked((i128)even + os2[n - 1] + os2[n + 1]);
      const i64 o3 = checked((i128)(even ? 0 : v3) + os3[n - 1] + os3[n + 1]);
      max_abs_valuation = std::max({max_abs_valuation, std::abs(e2), std::abs(e3)});
      max_odd_sector = std::max({max_odd_sector, o2, o3});
      if (n % 6 == 0) {
        const bool left_prime = gpf[n - 1] == n - 1;
        const bool right_prime = gpf[n + 1] == n + 1;
        const bool non_twin = !left_prime || !right_prime;
        const bool h2 =
          (left_prime || (i64)gpf[n - 1] * gpf[n - 1] < n + 1) &&
          (right_prime || (i64)gpf[n + 1] * gpf[n + 1] < n + 1);
        if (h2 && non_twin) {
          const i64 u2 = checked((i128)1 - o2), u3 = o3;
          const i64 w2 = checked((i128)s2 - u2), w3 = checked((i128)s3 - u3);
          if (!u2 && !u3) { ++zero_u_excluded; }
          else {
            ++candidates;
            both_composite_candidates += !left_prime && !right_prime;
            const i128 det = (i128)u2 * w3 - (i128)u3 * w2;
            if (det <= 0) {
              failed = true;
              std::cout << ",\n  \"first_nonpositive\": {\n"
                << "    \"n\": " << n << ",\n"
                << "    \"gpf_neighbors\": [" << gpf[n - 1] << ',' << gpf[n + 1] << "],\n"
                << "    \"prime_neighbors\": [" << (left_prime ? "true" : "false")
                << ',' << (right_prime ? "true" : "false") << "],\n"
                << "    \"e\": [" << e2 << ',' << e3 << "],\n"
                << "    \"O\": [" << o2 << ',' << o3 << "],\n"
                << "    \"S\": [" << s2 << ',' << s3 << "],\n"
                << "    \"U\": [" << u2 << ',' << u3 << "],\n"
                << "    \"V\": [" << w2 << ',' << w3 << "],\n"
                << "    \"determinant\": " << decimal(det) << "\n  }";
              break;
            }
          }
        }
      }
      for (int m = 2 * n; m <= N + 1; m += n) {
        d2[m] = checked((i128)d2[m] + e2);
        d3[m] = checked((i128)d3[m] + e3);
      }
      for (int m = 3 * n; m <= N + 1; m += 2 * n) {
        os2[m] = checked((i128)os2[m] + o2);
        os3[m] = checked((i128)os3[m] + o3);
      }
    }
    if (!failed) std::cout << ",\n  \"first_nonpositive\": null";
    std::cout << ",\n  \"last_index_evaluated\": " << last_n
      << ",\n  \"scoped_candidates\": " << candidates
      << ",\n  \"both_composite_candidates\": " << both_composite_candidates
      << ",\n  \"zero_U_excluded\": " << zero_u_excluded
      << ",\n  \"max_abs_valuation\": " << max_abs_valuation
      << ",\n  \"max_odd_sector\": " << max_odd_sector
      << ",\n  \"seconds\": "
      << std::chrono::duration<double>(std::chrono::steady_clock::now() - start).count()
      << "\n}\n";
  } catch (const std::exception &error) {
    std::cerr << error.what() << '\n';
    return 2;
  }
}
