#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

// Exact challenge to 2*v_3(N) <= digit_sum(N)/3 + 1 for words on {3,9}.
// A 3 has cost 1; a 9 has cost 3. Enumerate every composition of a given
// total cost by these two parts, hence every word of exactly that cost.
// N is retained modulo 3^30; a zero residue is reported separately because
// its valuation is at least 30, not asserted to equal 30.
// All products 10*residue+d fit uint64_t: 10*3^30 < 2^64.

constexpr std::uint64_t MOD = 205891132094649ULL; // 3^30
struct Search {
    unsigned cost;
    std::uint64_t words = 0, zero_residues = 0, violations = 0;
    unsigned maximum_v3 = 0;
    std::array<std::uint64_t,31> histogram{};
    std::vector<std::string> maximizers, violation_words;
    std::string word;

    explicit Search(unsigned total_cost) : cost(total_cost) {}

    void visit(unsigned left, std::uint64_t residue) {
        if (!left) {
            ++words;
            unsigned v = 0;
            if (residue == 0) { v = 30; ++zero_residues; }
            else while (residue % 3 == 0) { residue /= 3; ++v; }
            ++histogram[v];
            if (v > maximum_v3) { maximum_v3 = v; maximizers.clear(); }
            if (v == maximum_v3 && maximizers.size() < 8) maximizers.push_back(word);
            if (2*v > cost+1) {
                ++violations;
                if (violation_words.size() < 16) violation_words.push_back(word);
            }
            return;
        }
        word.push_back('3');
        visit(left-1, (10*residue+3)%MOD);
        word.pop_back();
        if (left >= 3) {
            word.push_back('9');
            visit(left-3, (10*residue+9)%MOD);
            word.pop_back();
        }
    }
};

void strings(const std::vector<std::string>& a) {
    std::cout << '[';
    for (std::size_t i=0; i<a.size(); ++i) {
        if(i) std::cout << ',';
        std::cout << '"' << a[i] << '"';
    }
    std::cout << ']';
}
int main(int argc, char** argv) {
    std::vector<unsigned> costs;
    for(int i=1; i<argc; ++i) {
        auto w = std::stoul(argv[i]);
        if (!w || w > 54) throw std::invalid_argument("cost must be 1..54");
        costs.push_back(w);
    }
    if(costs.empty()) costs = {9,18,27,36,45};
    for(unsigned w : costs) {
        auto start = std::chrono::steady_clock::now();
        Search s{w}; s.visit(w,0);
        double elapsed = std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        std::cout << "{\"cost\":" << w << ",\"sum\":" << 3*w
                  << ",\"modulus\":" << MOD << ",\"modulus_exponent\":30"
                  << ",\"words\":" << s.words << ",\"maximum_v3_lower_bound\":" << s.maximum_v3
                  << ",\"maximum_is_exact\":" << (s.zero_residues ? "false" : "true")
                  << ",\"zero_residues\":" << s.zero_residues << ",\"violations\":" << s.violations
                  << ",\"maximizers\":";
        strings(s.maximizers);
        std::cout << ",\"violation_words\":"; strings(s.violation_words);
        std::cout << ",\"histogram\":{";
        bool first=true;
        for(unsigned v=0; v<=30; ++v) if(s.histogram[v]) {
            if(!first) std::cout << ',';
            first=false;
            std::cout << '"' << v << "\":" << s.histogram[v];
        }
        std::cout << "},\"seconds\":" << elapsed << "}" << std::endl;
    }
}
