// Exact zero-dependency C++20 verifier for the Projection Hull Exclusion Theorem
// (non-2-covering subsets of Q_n for n = 2, 3, 4, 5).
//
// Proves exhaustively that for every n in {2, 3, 4, 5} and every nonempty
// subset A subseteq D_n = {x in Q_n : (x & 3) != 3} (|D_n| = 3 * 2^{n-2}),
// the separated 2-projection hull M(A) = H(A) \ N_1^{Q_n}[A] satisfies
// P(M(A)) != P(A). Hence no non-2-covering pair (A, B) in Q_n (2 <= n <= 5)
// can satisfy P(A) = P(B) and d_H(A, B) >= 2.

#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

namespace {

void require_cond(bool cond, const char* msg) {
  if (!cond) {
    std::cerr << "FAIL: " << msg << "\n";
    std::exit(1);
  }
}

struct CubeData {
  int n;
  int N;
  int num_pairs;
  std::vector<std::pair<int, int>> pairs;
  std::vector<uint32_t> ball1;
  std::vector<uint64_t> vertex_sig;
  std::vector<std::vector<uint32_t>> pair_union_mask;  // [pair][4-bit pat mask]
};

CubeData build_cube(int n) {
  CubeData d;
  d.n = n;
  d.N = 1 << n;
  for (int i = 0; i < n; ++i) {
    for (int j = i + 1; j < n; ++j) {
      d.pairs.push_back({i, j});
    }
  }
  d.num_pairs = static_cast<int>(d.pairs.size());
  d.ball1.assign(d.N, 0u);
  d.vertex_sig.assign(d.N, 0ull);
  d.pair_union_mask.assign(d.num_pairs, std::vector<uint32_t>(16, 0u));

  for (int x = 0; x < d.N; ++x) {
    uint32_t b = 1u << x;
    for (int i = 0; i < n; ++i) {
      b |= 1u << (x ^ (1 << i));
    }
    d.ball1[x] = b;

    uint64_t sig = 0ull;
    for (int p = 0; p < d.num_pairs; ++p) {
      int i = d.pairs[p].first;
      int j = d.pairs[p].second;
      int pat = ((x >> i) & 1) | (((x >> j) & 1) << 1);
      sig |= 1ull << (4 * p + pat);
      for (int m = 0; m < 16; ++m) {
        if ((m >> pat) & 1) {
          d.pair_union_mask[p][m] |= (1u << x);
        }
      }
    }
    d.vertex_sig[x] = sig;
  }
  return d;
}

uint64_t verify_dimension(int n, uint64_t expected_total) {
  CubeData d = build_cube(n);
  std::vector<int> D_verts;
  for (int x = 0; x < d.N; ++x) {
    if ((x & 3) != 3) {
      D_verts.push_back(x);
    }
  }
  const int k = static_cast<int>(D_verts.size());
  require_cond((1ull << k) - 1ull == expected_total, "D_n size mismatch");

  const int k_lo = k >> 1;
  const int k_hi = k - k_lo;
  const uint32_t lo_count = 1u << k_lo;
  const uint32_t hi_count = 1u << k_hi;

  std::vector<uint32_t> lo_n1(lo_count, 0u);
  std::vector<uint64_t> lo_sig(lo_count, 0ull);
  for (uint32_t s = 1; s < lo_count; ++s) {
    int lsb = __builtin_ctz(s);
    uint32_t prev = s & (s - 1u);
    int v = D_verts[lsb];
    lo_n1[s] = lo_n1[prev] | d.ball1[v];
    lo_sig[s] = lo_sig[prev] | d.vertex_sig[v];
  }

  std::vector<uint32_t> hi_n1(hi_count, 0u);
  std::vector<uint64_t> hi_sig(hi_count, 0ull);
  for (uint32_t s = 1; s < hi_count; ++s) {
    int lsb = __builtin_ctz(s);
    uint32_t prev = s & (s - 1u);
    int v = D_verts[k_lo + lsb];
    hi_n1[s] = hi_n1[prev] | d.ball1[v];
    hi_sig[s] = hi_sig[prev] | d.vertex_sig[v];
  }

  const int half_N = (d.N <= 16) ? d.N : 16;
  const int upper_N = d.N - half_N;
  std::vector<uint64_t> q_lo_sig(1u << half_N, 0ull);
  for (uint32_t s = 1; s < (1u << half_N); ++s) {
    int lsb = __builtin_ctz(s);
    q_lo_sig[s] = q_lo_sig[s & (s - 1u)] | d.vertex_sig[lsb];
  }
  std::vector<uint64_t> q_hi_sig(1u << upper_N, 0ull);
  for (uint32_t s = 1; s < (1u << upper_N); ++s) {
    int lsb = __builtin_ctz(s);
    q_hi_sig[s] = q_hi_sig[s & (s - 1u)] | d.vertex_sig[half_N + lsb];
  }

  const uint32_t full_mask = (d.N == 32) ? 0xFFFFFFFFu : ((1u << d.N) - 1u);
  const uint32_t low_bit_mask = (half_N == 16) ? 0xFFFFu : ((1u << half_N) - 1u);

  uint64_t checked = 0ull;
  uint64_t hits = 0ull;
  for (uint32_t hs = 0; hs < hi_count; ++hs) {
    uint32_t hn1 = hi_n1[hs];
    uint64_t hsig = hi_sig[hs];
    uint32_t start_ls = (hs == 0u) ? 1u : 0u;
    for (uint32_t ls = start_ls; ls < lo_count; ++ls) {
      ++checked;
      uint32_t n1 = hn1 | lo_n1[ls];
      uint64_t sigA = hsig | lo_sig[ls];

      uint32_t H = full_mask;
      for (int p = 0; p < d.num_pairs; ++p) {
        uint32_t pat4 = static_cast<uint32_t>((sigA >> (4 * p)) & 0xFull);
        H &= d.pair_union_mask[p][pat4];
      }

      uint32_t M = H & ~n1;
      if (M != 0u) {
        uint64_t sigM = q_lo_sig[M & low_bit_mask] | q_hi_sig[M >> half_N];
        if (sigM == sigA) {
          ++hits;
        }
      }
    }
  }

  require_cond(checked == expected_total, "checked count mismatch");
  require_cond(hits == 0ull, "unexpected non-2-covering separated twin found");
  std::cout << "PROJECTION_HULL_N" << n << "_PASS: checked=" << checked
            << " |D_" << n << "|=" << k << " hits=" << hits << "\n";
  return checked;
}

void verify_controls() {
  // Control 1: At n=5 with d_H=1 allowed, even/odd parity cubes on bits 0,1,2
  // (A={0,3,5,6}, B={1,2,4,7}, non-2-covering since bits 3,4 are 0) satisfy
  // P(H(A)\A) == P(A), whereas M(A) = H(A)\N_1[A] is empty.
  CubeData d5 = build_cube(5);
  uint32_t A = (1u << 0) | (1u << 3) | (1u << 5) | (1u << 6);
  uint32_t N1 = d5.ball1[0] | d5.ball1[3] | d5.ball1[5] | d5.ball1[6];
  uint64_t sigA = d5.vertex_sig[0] | d5.vertex_sig[3] | d5.vertex_sig[5] | d5.vertex_sig[6];
  uint32_t H = 0xFFFFFFFFu;
  for (int p = 0; p < d5.num_pairs; ++p) {
    uint32_t pat4 = static_cast<uint32_t>((sigA >> (4 * p)) & 0xFull);
    H &= d5.pair_union_mask[p][pat4];
  }
  uint32_t H_minus_A = H & ~A;
  uint32_t M = H & ~N1;
  uint64_t sig_H_minus_A = 0ull;
  for (int x = 0; x < 32; ++x) {
    if ((H_minus_A >> x) & 1u) {
      sig_H_minus_A |= d5.vertex_sig[x];
    }
  }
  require_cond(sig_H_minus_A == sigA, "d_H=1 control should match P(H(A)\\A)==P(A)");
  require_cond(M == 0u, "d_H=1 control must have empty M(A)");

  // Control 2: At n=6, twisted Gray cycle C_12 satisfies P(M(C_12)) == P(C_12)
  // because C_12 ^ 21 is contained in M(C_12).
  const int n6 = 6;
  const int N6 = 64;
  std::vector<int> C12;
  for (int a = 0; a <= n6; ++a) C12.push_back((1 << a) - 1);
  for (int a = 1; a < n6; ++a) C12.push_back((N6 - 1) ^ ((1 << a) - 1));
  uint64_t n1_6 = 0ull;
  for (int u : C12) {
    n1_6 |= (1ull << u);
    for (int i = 0; i < n6; ++i) n1_6 |= (1ull << (u ^ (1 << i)));
  }
  uint64_t M6 = ~n1_6;  // C_12 is 2-covering, so H(C_12) = Q_6.
  for (int u : C12) {
    int v = u ^ 21;
    require_cond(((M6 >> v) & 1ull) == 1ull, "C_12^21 must lie in M(C_12)");
  }
  for (int i = 0; i < n6; ++i) {
    for (int j = i + 1; j < n6; ++j) {
      int maskA = 0;
      int maskM = 0;
      for (int u : C12) {
        int pat = ((u >> i) & 1) | (((u >> j) & 1) << 1);
        maskA |= (1 << pat);
      }
      for (int x = 0; x < N6; ++x) {
        if ((M6 >> x) & 1ull) {
          int pat = ((x >> i) & 1) | (((x >> j) & 1) << 1);
          maskM |= (1 << pat);
        }
      }
      require_cond(maskA == 15 && maskM == 15, "n=6 C_12 control must satisfy P(M)=P(A)");
    }
  }
  std::cout << "CONTROLS_PASS: n=5 d_H=1 parity control & n=6 C_12 separated-hull control verified\n";
}

}  // namespace

int main() {
  verify_dimension(2, 7ull);
  verify_dimension(3, 63ull);
  verify_dimension(4, 4095ull);
  verify_dimension(5, 16777215ull);
  verify_controls();
  std::cout << "ALL_PROJECTION_HULL_CHECKS_PASSED\n";
  return 0;
}
