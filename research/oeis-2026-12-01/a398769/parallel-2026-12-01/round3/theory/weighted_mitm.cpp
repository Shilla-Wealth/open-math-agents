#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>

// Exact challenge to 2*v3(A) <= digit_sum(A)-1 for digits {1,3}.
// Split at the first prefix of cost >= floor(W/2).  Its cost is exactly
// floor(W/2), +1, or +2.  In the latter two cases its last digit is 3.
// These three disjoint splits cover every cost-W word exactly once.

using U128 = __uint128_t;

std::string decimal(U128 x) {
    if (!x) return "0";
    std::string s;
    while (x) { s.push_back(char('0'+x%10)); x/=10; }
    return std::string(s.rbegin(),s.rend());
}

struct Hash {
    static uint64_t mix(uint64_t x) {
        x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
        x ^= x >> 27; x *= 0x94d049bb133111ebULL;
        return x ^ (x >> 31);
    }
    size_t operator()(U128 x) const {
        return mix(uint64_t(x)) ^ mix(uint64_t(x>>64)+0x9e3779b97f4a7c15ULL);
    }
};

using Map = std::unordered_map<U128,uint64_t,Hash>;

std::string decode(uint64_t mask,int length) {
    std::string s;
    for(int i=length-1;i>=0;--i) s.push_back((mask>>i)&1 ? '3':'1');
    return s;
}

struct Split {
    int prefix_cost, suffix_cost;
    uint64_t prefixes=0, suffixes=0, stored_suffixes=0, lookups=0;
    U128 represented_words=0;
};

int total_cost, mid, suffix_cost;
U128 modulus;
std::array<U128,100> pow10;
std::array<Map,100> suffix_maps;
std::vector<int> suffix_lengths;
std::vector<std::string> witnesses;
Split current;

void suffixes(int remaining,U128 value,uint64_t mask,int length) {
    if(!remaining) {
        ++current.suffixes;
        auto [it,inserted]=suffix_maps[length].emplace(value,mask);
        if(inserted) ++current.stored_suffixes;
        return;
    }
    suffixes(remaining-1,(10*value+1)%modulus,mask<<1,length+1);
    if(remaining>=3)
        suffixes(remaining-3,(10*value+3)%modulus,(mask<<1)|1,length+1);
}

void check_prefix(U128 value,uint64_t mask,int length) {
    ++current.prefixes;
    // Suffix lengths increase by2.  Their minimum is at most15, so this
    // first product is <3^41*10^15<2^128.  Subsequent products only use100.
    // Multiplying two arbitrary residues modulo3^41 would NOT be safe.
    U128 shifted=value*pow10[suffix_lengths.front()]%modulus;
    for(int suffix_length:suffix_lengths) {
        ++current.lookups;
        U128 target=(modulus-shifted)%modulus;
        auto it=suffix_maps[suffix_length].find(target);
        if(it!=suffix_maps[suffix_length].end() && witnesses.size()<20)
            witnesses.push_back(decode(mask,length)+decode(it->second,suffix_length));
        shifted=100*shifted%modulus;
    }
}

void prefixes(int remaining,U128 value,uint64_t mask,int length,bool final_three) {
    if(!remaining) {
        if(final_three)
            check_prefix((10*value+3)%modulus,(mask<<1)|1,length+1);
        else check_prefix(value,mask,length);
        return;
    }
    prefixes(remaining-1,(10*value+1)%modulus,mask<<1,length+1,final_three);
    if(remaining>=3)
        prefixes(remaining-3,(10*value+3)%modulus,(mask<<1)|1,length+1,final_three);
}

int main(int argc,char**argv) {
    if(argc!=2 && argc!=3) return 2;
    total_cost=std::stoi(argv[1]);
    // W<=81 keeps the modulus at most3^41 and every multiplication below
    // 3^41*10^15<2^128. Stored words have at most42 digits, so their
    // bit encodings fit uint64_t.
    if(total_cost<9 || total_cost>81 || total_cost%9) return 2;
    const int required_exponent=(total_cost+1)/2;
    const int exponent=argc==3?std::stoi(argv[2]):required_exponent;
    if(exponent<1 || exponent>41) return 2;
    modulus=1; for(int i=0;i<exponent;++i) modulus*=3;
    mid=total_cost/2;
    pow10[0]=1; for(int i=1;i<100;++i) pow10[i]=10*pow10[i-1]%modulus;
    std::array<U128,100> counts{}; counts[0]=1;
    for(int i=1;i<=total_cost;++i)
        counts[i]=counts[i-1]+(i>=3?counts[i-3]:0);
    std::vector<Split> rows;
    U128 represented=0;
    auto begin=std::chrono::steady_clock::now();
    for(int delta=0;delta<=2;++delta) {
        int pc=mid+delta,sc=total_cost-pc;
        current=Split{pc,sc}; suffix_lengths.clear();
        for(int len=sc;len>0;len-=2) {
            int threes=(sc-len)/2;
            if(threes<=len) suffix_lengths.push_back(len);
        }
        std::reverse(suffix_lengths.begin(),suffix_lengths.end());
        suffixes(sc,0,0,0);
        if(delta==0) prefixes(pc,0,0,0,false);
        else prefixes(pc-3,0,0,0,true);
        current.represented_words=U128(current.prefixes)*current.suffixes;
        represented+=current.represented_words;
        if(U128(current.suffixes)!=counts[sc]) return 3;
        if(U128(current.prefixes)!=counts[delta==0?pc:pc-3]) return 3;
        rows.push_back(current);
        for(int len:suffix_lengths) { Map empty; suffix_maps[len].swap(empty); }
    }
    if(represented!=counts[total_cost]) return 4;
    double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-begin).count();
    std::cout<<"{\"cost\":"<<total_cost<<",\"required_v3_A_for_violation\":"<<required_exponent
      <<",\"tested_v3_A_threshold\":"<<exponent
      <<",\"modulus\":\""<<decimal(modulus)<<"\",\"represented_words\":\""
      <<decimal(represented)<<"\",\"status\":\""
      <<(witnesses.empty()?
          (exponent==required_exponent?"no_weighted_inequality_counterexample_at_this_cost":"no_modular_hit_at_requested_precision"):
          "modular_witnesses_found")
      <<"\",\"splits\":[";
    for(size_t i=0;i<rows.size();++i) {
        if(i) std::cout<<",";
        auto r=rows[i];
        std::cout<<"{\"prefix_cost\":"<<r.prefix_cost<<",\"suffix_cost\":"<<r.suffix_cost
          <<",\"prefixes\":"<<r.prefixes<<",\"suffixes\":"<<r.suffixes
          <<",\"unique_suffix_residues\":"<<r.stored_suffixes
          <<",\"lookups\":"<<r.lookups<<",\"represented_words\":\""
          <<decimal(r.represented_words)<<"\"}";
    }
    std::cout<<"],\"witnesses\":[";
    for(size_t i=0;i<witnesses.size();++i) {
        if(i) std::cout<<",";
        std::cout<<"\""<<witnesses[i]<<"\"";
    }
    std::cout<<"],\"seconds\":"<<seconds<<"}\n";
}
