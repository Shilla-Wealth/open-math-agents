#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

// Challenge the broader conjecture 2*v3(A) <= digit_sum(A)-1 when all
// decimal digits are odd. This is not the original {1,3} assertion.
// Exact residues mod 3^30 retain every valuation relevant to W<=54.
constexpr uint64_t modulus = 205891132094649ULL; // 3^30
uint64_t visited = 0;
int maxv = -1, target = 0, bad_count = 0;
std::string first_max, word;
std::vector<std::string> bad;

void visit(int remaining, uint64_t residue) {
    if (remaining == 0) {
        ++visited;
        int v=0;
        uint64_t x=residue;
        if (x==0) v=30;
        else while(x%3==0) { ++v; x/=3; }
        if (v>maxv) { maxv=v; first_max=word; }
        if (v>=target) { ++bad_count; if(bad.size()<20) bad.push_back(word); }
        return;
    }
    for(int digit: {1,3,5,7,9}) if(digit<=remaining) {
        word.push_back(char('0'+digit));
        visit(remaining-digit,(10*residue+digit)%modulus);
        word.pop_back();
    }
}

int main(int argc,char**argv) {
    if(argc!=2) return 2;
    int weight=std::stoi(argv[1]);
    if(weight<=0 || weight>54) return 2;
    target=(weight+1)/2;
    visit(weight,0);
    std::cout << "{\"weight\":"<<weight<<",\"count\":"<<visited
              <<",\"max_valuation\":"<<maxv<<",\"maximizer\":\""<<first_max
              <<"\",\"violation_threshold\":"<<target<<",\"violations\":"<<bad_count
              <<",\"first_violations\":[";
    for(size_t i=0;i<bad.size();++i) {
        if(i) std::cout<<",";
        std::cout<<"\""<<bad[i]<<"\"";
    }
    std::cout<<"]}\n";
}
