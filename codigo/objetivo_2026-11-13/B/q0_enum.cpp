// Exact vertex-deleted induced regular maxima. Run only on erdos3.
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = uint32_t;
struct Graph { int n; std::array<Mask, 14> rows{}; };
struct Result { std::array<int, 14> best{}; std::array<Mask, 14> witness{}; };

Graph decode(const std::string& line) {
    if (line.empty()) throw std::runtime_error("empty graph6");
    int n = static_cast<unsigned char>(line[0]) - 63;
    if (n < 1 || n > 14) throw std::runtime_error("graph6 order outside 1..14");
    if (line.size() != static_cast<std::size_t>(1 + (n*(n-1)/2 + 5)/6)) throw std::runtime_error("graph6 length");
    for (unsigned char c : line) if (c < 63 || c > 126) throw std::runtime_error("graph6 character");
    Graph g{n}; int bit = 0;
    for (int j=1; j<n; ++j) for (int i=0; i<j; ++i, ++bit) {
        if (((line[1+bit/6]-63) >> (5-bit%6)) & 1) {
            g.rows[i] |= Mask(1)<<j; g.rows[j] |= Mask(1)<<i;
        }
    }
    return g;
}

bool regular(const Graph& g, Mask subset) {
    if (!subset) return true;
    int d = std::popcount(g.rows[std::countr_zero(subset)] & subset);
    Mask remaining = subset & (subset-1);
    while (remaining) {
        int v = std::countr_zero(remaining); remaining &= remaining-1;
        if (std::popcount(g.rows[v] & subset) != d) return false;
    }
    return true;
}

std::vector<std::vector<Mask>> subsets_by_size(int n) {
    std::vector<std::vector<Mask>> buckets(n+1);
    for (Mask s=1; s<(Mask(1)<<n); ++s) buckets[std::popcount(s)].push_back(s);
    return buckets;
}

Result exact(const Graph& g, const std::vector<std::vector<Mask>>& buckets) {
    Result out; Mask unresolved = (Mask(1)<<g.n)-1;
    for (int k=g.n-1; k>=1 && unresolved; --k) {
        for (Mask subset : buckets[k]) {
            Mask newly = unresolved & ~subset;
            if (!newly || !regular(g, subset)) continue;
            while (newly) {
                int v=std::countr_zero(newly); newly &= newly-1;
                out.best[v]=k; out.witness[v]=subset;
                unresolved &= ~(Mask(1)<<v);
            }
            if (!unresolved) break;
        }
    }
    return out;
}

Result oracle(const Graph& g) {
    Result out;
    for (Mask s=1; s<(Mask(1)<<g.n); ++s) {
        int degree=-1; bool ok=true;
        for (int i=0; i<g.n; ++i) if ((s>>i)&1) {
            int count=0;
            for (int j=0; j<g.n; ++j) if (((s>>j)&1) && ((g.rows[i]>>j)&1)) ++count;
            if (degree == -1) degree=count;
            else if (count != degree) { ok=false; break; }
        }
        if (ok) for (int v=0; v<g.n; ++v) if (!((s>>v)&1))
            out.best[v]=std::max(out.best[v],std::popcount(s));
    }
    return out;
}

void self_test() {
    uint64_t count=0;
    for (int n=1; n<=6; ++n) {
        auto buckets=subsets_by_size(n); int edges=n*(n-1)/2;
        for (uint64_t code=0; code<(uint64_t(1)<<edges); ++code) {
            Graph g{n}; int b=0;
            for (int j=1; j<n; ++j) for (int i=0; i<j; ++i,++b) if ((code>>b)&1) {
                g.rows[i]|=Mask(1)<<j; g.rows[j]|=Mask(1)<<i;
            }
            auto got=exact(g,buckets), want=oracle(g);
            if (got.best != want.best) throw std::runtime_error("oracle mismatch");
            Graph comp=g;
            for (int v=0; v<n; ++v) comp.rows[v]=((Mask(1)<<n)-1) ^ g.rows[v] ^ (Mask(1)<<v);
            if (exact(comp,buckets).best != got.best) throw std::runtime_error("complement mismatch");
            for (int v=0; v<n; ++v) if (got.best[v] &&
                (!regular(g,got.witness[v]) || ((got.witness[v]>>v)&1) ||
                 std::popcount(got.witness[v]) != got.best[v])) throw std::runtime_error("witness mismatch");
            ++count;
        }
    }
    Graph cycle=decode("Dhc"), edge=decode("A_");
    if (cycle.n != 5 || !regular(cycle,31) || std::popcount(cycle.rows[0]) != 2 ||
        edge.rows[0] != 2 || edge.rows[1] != 1) throw std::runtime_error("decode check");
    std::cout << "{\"test\":\"enumeration_oracle_and_complement\",\"labelled_graphs\":" << count << ",\"failures\":0}\n";
}

void census(int n, int degree) {
    if (n<1 || n>14 || degree<0 || degree>=n) throw std::runtime_error("invalid n/d");
    auto start=std::chrono::steady_clock::now(); auto buckets=subsets_by_size(n);
    std::array<uint64_t,15> histogram{}; uint64_t count=0, digest=14695981039346656037ULL;
    std::string line,worst; int minimum=n,worst_v=-1; Mask worst_subset=0;
    while (std::getline(std::cin,line)) {
        if (!line.empty() && line.back()=='\r') line.pop_back();
        Graph g=decode(line);
        if (g.n != n) throw std::runtime_error("wrong order");
        for (int v=0; v<n; ++v) if (std::popcount(g.rows[v])!=degree) throw std::runtime_error("wrong degree");
        auto result=exact(g,buckets); int value=*std::min_element(result.best.begin(),result.best.begin()+n);
        ++histogram[value]; ++count;
        for (unsigned char c : line) { digest^=c; digest*=1099511628211ULL; }
        digest^=value; digest*=1099511628211ULL;
        if (value<minimum) {
            minimum=value; worst=line;
            worst_v=int(std::min_element(result.best.begin(),result.best.begin()+n)-result.best.begin());
            worst_subset=result.witness[worst_v];
        }
    }
    if (!std::cin.eof()) throw std::runtime_error("input read error");
    double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::cout << "{\"n\":"<<n<<",\"degree\":"<<degree<<",\"count\":"<<count<<",\"seconds\":"<<seconds
              <<",\"digest_fnv64\":\""<<std::hex<<digest<<std::dec<<"\",\"histogram\":{";
    bool first=true;
    for (int k=0;k<n;++k) if (histogram[k]) { if (!first) std::cout<<","; first=false; std::cout<<"\""<<k<<"\":"<<histogram[k]; }
    std::cout<<"},\"minimum\":"<<(count?minimum:-1)<<",\"worst_graph6\":\"";
    for (char c : worst) { if(c=='\\' || c=='\"') std::cout<<'\\'; std::cout<<c; }
    std::cout<<"\",\"worst_vertex\":"<<worst_v<<",\"witness_mask\":"<<worst_subset<<"}\n";
}

int main(int argc,char** argv) {
    try {
        if (argc==2 && std::string(argv[1])=="--self-test") self_test();
        else if (argc==3) census(std::stoi(argv[1]),std::stoi(argv[2]));
        else throw std::runtime_error("usage: q0_enum --self-test | q0_enum n degree < graphs.g6");
    } catch (const std::exception& error) { std::cerr<<error.what()<<"\n"; return 1; }
    return 0;
}
