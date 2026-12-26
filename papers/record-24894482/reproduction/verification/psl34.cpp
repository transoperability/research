#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>

using Matrix = std::array<int, 9>;
constexpr int field[4][4] = {{0,0,0,0},{0,1,2,3},{0,2,3,1},{0,3,1,2}};
constexpr int space = 1 << 18;

Matrix unpack(int code) {
    Matrix a{};
    for (int &entry : a) {
        entry = code & 3;
        code >>= 2;
    }
    return a;
}

int pack(const Matrix &a) {
    int code = 0;
    for (int i = 8; i >= 0; --i) code = 4 * code + a[i];
    return code;
}

int projective_code(Matrix a) {
    for (int entry : a) {
        if (entry == 0) continue;
        for (int &x : a) x = field[field[entry][entry]][x];
        return pack(a);
    }
    throw std::logic_error("zero matrix");
}

Matrix cofactor(const Matrix &a) {
    Matrix c{};
    for (int i = 0; i < 3; ++i)
        for (int j = 0; j < 3; ++j) {
            int r = (i+1)%3, s = (i+2)%3, k = (j+1)%3, l = (j+2)%3;
            c[3*i+j] = field[a[3*r+k]][a[3*s+l]] ^ field[a[3*r+l]][a[3*s+k]];
        }
    return c;
}

int determinant(const Matrix &a) {
    return field[a[0]][field[a[4]][a[8]] ^ field[a[5]][a[7]]] ^
        field[a[1]][field[a[3]][a[8]] ^ field[a[5]][a[6]]] ^
        field[a[2]][field[a[3]][a[7]] ^ field[a[4]][a[6]]];
}

Matrix multiply(const Matrix &a, const Matrix &b) {
    Matrix product{};
    for (int i = 0; i < 3; ++i)
        for (int j = 0; j < 3; ++j)
            for (int k = 0; k < 3; ++k)
                product[3*i+j] ^= field[a[3*i+k]][b[3*k+j]];
    return product;
}

const Matrix identity{1,0,0,0,1,0,0,0,1};

int order(const Matrix &a) {
    Matrix power = identity;
    for (int n = 1; n <= 20160; ++n) {
        power = multiply(power, a);
        if (projective_code(power) == pack(identity)) return n;
    }
    throw std::logic_error("wrong group order");
}

int conjugate(Matrix a, int i, int j, int t) {
    for (int k = 0; k < 3; ++k) a[3*i+k] ^= field[t][a[3*j+k]];
    for (int k = 0; k < 3; ++k) a[3*k+j] ^= field[t][a[3*k+i]];
    return projective_code(a);
}

Matrix diagonal(Matrix a) {
    for (int i = 1; i < 3; ++i) {
        a[i] = field[2][a[i]];
        a[3*i] = field[3][a[3*i]];
    }
    return a;
}

Matrix frobenius(Matrix a) {
    for (int &x : a) x = field[x][x];
    return a;
}

int main() {
    std::vector<int> class_of(space, -2);
    int cardinality = 0;
    for (int code = 0; code < space; ++code) {
        Matrix a = unpack(code);
        if (determinant(a) == 1 && projective_code(a) == code) {
            class_of[code] = -1;
            ++cardinality;
        }
    }
    if (cardinality != 20160) throw std::logic_error("matrix count");
    std::vector<int> reps{pack(identity)}, sizes{1};
    class_of[reps.front()] = 0;
    for (int code = 0; code < space; ++code) {
        if (class_of[code] != -1) continue;
        int label = static_cast<int>(reps.size());
        reps.push_back(code);
        std::vector<int> queue{code};
        class_of[code] = label;
        for (size_t h = 0; h < queue.size(); ++h)
            for (int i = 0; i < 3; ++i)
                for (int j = 0; j < 3; ++j) {
                    if (i == j) continue;
                    for (int t : {1, 2}) {
                        int u = conjugate(unpack(queue[h]), i, j, t);
                        if (class_of[u] == -1) {
                            class_of[u] = label;
                            queue.push_back(u);
                        }
                        if (class_of[u] != label) throw std::logic_error("class conflict");
                    }
                }
        sizes.push_back(static_cast<int>(queue.size()));
    }
    std::cout << "{\n  \"group\": \"PSL(3,4)\", \"expected_order\": 12,"
                 "\n  \"provenance\": \"actual matrix automorphisms\",\n  \"classes\": [\n";
    for (size_t k = 1; k < reps.size(); ++k) {
        auto a = unpack(reps[k]);
        std::cout << "    {\"label\": \"C" << k << "\", \"rep\": " << reps[k]
                  << ", \"size\": " << sizes[k] << ", \"order\": " << order(a) << "}";
        std::cout << (k+1 == reps.size() ? "\n" : ",\n");
    }
    std::cout << "  ],\n  \"generators\": {";
    std::array<const char *, 3> names{"diagonal", "field", "graph"};
    std::array<Matrix (*)(Matrix), 2> elementary{diagonal, frobenius};
    for (size_t t = 0; t < names.size(); ++t) {
        std::cout << (t ? ",\n    \"" : "\n    \"") << names[t] << "\": [";
        for (size_t k = 1; k < reps.size(); ++k) {
            auto a = unpack(reps[k]);
            auto b = t == 2 ? cofactor(a) : elementary[t](a);
            int target = class_of[projective_code(b)];
            if (target <= 0) throw std::logic_error("invalid automorphism image");
            if (k > 1) std::cout << ", ";
            std::cout << target-1;
        }
        std::cout << "]";
    }
    std::cout << "\n  }\n}\n";
}
