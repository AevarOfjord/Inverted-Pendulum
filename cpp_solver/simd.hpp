// Small portable SIMD layer built on the GCC/Clang vector extensions.
//
// `Vec` holds as many doubles as one register of the target machine: 8 with AVX-512,
// 4 with AVX, 2 otherwise (SSE2, Arm NEON).
#pragma once

#include <cstdint>
#include <cstring>

#if defined(__AVX512F__)
#define CHAIN_SIMD_WIDTH 8
#elif defined(__AVX__)
#define CHAIN_SIMD_WIDTH 4
#else
#define CHAIN_SIMD_WIDTH 2
#endif

namespace chain {

constexpr int kWidth = CHAIN_SIMD_WIDTH;
typedef double Vec __attribute__((vector_size(kWidth * sizeof(double))));
typedef std::int64_t IVec __attribute__((vector_size(kWidth * sizeof(double))));

inline Vec broadcast(double value) { return value - Vec{}; }

inline Vec load(const double* source) {
    Vec result;
    std::memcpy(&result, source, sizeof(Vec));
    return result;
}

inline void store(double* target, Vec value) { std::memcpy(target, &value, sizeof(Vec)); }

// Bitwise selection: `mask` lanes are all ones (take `yes`) or all zeros (take `no`).
inline Vec select(IVec mask, Vec yes, Vec no) { return (Vec)((mask & (IVec)yes) | (~mask & (IVec)no)); }

inline Vec square_root(Vec value) {
    for (int lane = 0; lane < kWidth; ++lane) value[lane] = __builtin_sqrt(value[lane]);
    return value;
}

// Sine and cosine of every lane, accurate to a few ulp for |angle| < 1e5.
inline void sincos(Vec angle, Vec& sine, Vec& cosine) {
    const Vec shifter = broadcast(6755399441055744.0);  // 1.5 * 2^52: adding it rounds to an integer
    const Vec shifted = angle * 0.63661977236758134308 + shifter;
    const Vec quadrant = shifted - shifter;
    const IVec bits = (IVec)shifted;
    // Subtract quadrant * pi/2 in three parts to keep the remainder exact.
    Vec r = angle - quadrant * 1.57079632673412561417e+00;
    r = r - quadrant * 6.07710050630396597660e-11;
    r = r - quadrant * 2.02226624879595063154e-21;
    const Vec z = r * r;
    const Vec s = r + r * z * (-1.66666666666666307295e-1 + z * (8.33333333332211858878e-3
        + z * (-1.98412698295895385996e-4 + z * (2.75573136213857245213e-6
        + z * (-2.50507477628578072866e-8 + z * 1.58962301576546568060e-10)))));
    const Vec c = 1.0 - 0.5 * z + z * z * (4.16666666666665929218e-2 + z * (-1.38888888888730564116e-3
        + z * (2.48015872888517045348e-5 + z * (-2.75573141792967388112e-7
        + z * (2.08757008419747316778e-9 + z * -1.13585365213876817300e-11)))));
    const IVec odd = -(bits & 1);
    const IVec sine_sign = (bits & 2) << 62;
    const IVec cosine_sign = ((bits + 1) & 2) << 62;
    sine = (Vec)((IVec)select(odd, c, s) ^ sine_sign);
    cosine = (Vec)((IVec)select(odd, s, c) ^ cosine_sign);
}

}  // namespace chain
