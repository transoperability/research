// Lower bound f(3,3,3,6) >= 6: no five black-peg questions resolve K3 x K3 x K3 x K6 (162 secrets).
// Normalisation. If the five questions used at most four of the six colours in the last
// coordinate, two unused colours would remain and two secrets differing only there would get
// identical answers. So the five last coordinates are distinct; relabel them 0..4 and order the
// questions by them. Relabel the colours of each of the first three coordinates so that the first
// question is 0000. The remaining four questions range over 27 choices each: 27^4 = 531,441 lists.
// The program checks every list and expects none to resolve all 162 secrets.
// Build: c++ -O2 -std=c++17 verify_3336.cpp -o verify_3336 && ./verify_3336
#include <array>
#include <cstdint>
#include <iostream>

int main() {
    // Query index j fixes its last coordinate j; first query is 0000.
    std::array<std::array<std::array<int,162>,27>,5> contribution{};
    for (int q=0;q<27;++q) {
        for (int s=0;s<162;++s) {
            int p=s/6;
            int h=(q/9==p/9)+(q/3%3==p/3%3)+(q%3==p%3);
            for (int j=0,base=1;j<5;++j,base*=5) {
                contribution[j][q][s]=(h+(j==s%6))*base;
            }
        }
    }
    std::array<int,3125> marks{};
    int total=0, resolving=0;
    for (int b=0;b<27;++b) for (int c=0;c<27;++c)
    for (int d=0;d<27;++d) for (int e=0;e<27;++e) {
        ++total;
        bool valid=true;
        for (int s=0;s<162;++s) {
            int sig=contribution[0][0][s]+contribution[1][b][s]+contribution[2][c][s]+
                    contribution[3][d][s]+contribution[4][e][s];
            if (marks[sig]==total) {valid=false;break;}
            marks[sig]=total;
        }
        resolving+=valid;
    }
    std::cout<<total<<" normalized five-question lists; resolving="<<resolving<<"\n";
    return !(total==531441 && resolving==0);
}
