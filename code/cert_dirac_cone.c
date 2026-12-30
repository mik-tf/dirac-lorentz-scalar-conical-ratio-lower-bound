/* cert_dirac_cone.c
 *
 * Zero-libm, zero-FMA, zero-hwsqrt, zero-x87 C99 directed-rounding interval
 * certifier for:
 *   "Sharp Conical Lower Bound for the Fundamental Eigenvalue Ratio of
 *    One-Dimensional Lorentz-Scalar Confining Dirac Operators"
 *
 * Method:
 *   Uses MXCSR outward-rounded IEEE-754 binary64 interval arithmetic with
 *   exact Taylor-18 Picard-Lindelof ODE propagation for the first-order
 *   1D Lorentz-scalar Dirac system on [0, R_max]:
 *     f'(x) = S(x) f(x) - E g(x),    g'(x) = E f(x) - S(x) g(x),
 *   from exact parity initial data (f(0), g(0)) = (1, +1) for E_1 and
 *   (1, -1) for E_2.
 *
 *   Rigorous Sturm-Prufer Barrier certificates (by monotonicity of the
 *   Prufer angle theta(x; E) in E, non-crossing of -pi/2 and 0 downward,
 *   and tail dominance g_k(R) > f_k(R) > 0 whenever S(R) > E_k):
 *   - Lower bound (E < E_k): verify f(x) > 0 on all of [0, R_max] (and g(x) > 0
 *     for E_1), S(R_max) > E, and f(R_max) > g(R_max).
 *   - Upper bound (E > E_k): verify f(x) < 0 at some finite x <= R_max.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

/* ==================== MXCSR Directed Rounding (Zero-libm) ==================== */

static unsigned int get_mxcsr(void) {
    unsigned int m = 0;
    __asm__ volatile ("stmxcsr %0" : "=m"(m));
    return m;
}

static void set_mxcsr(unsigned int m) {
    __asm__ volatile ("ldmxcsr %0" : : "m"(m));
}

static int g_bad = 0;

static int verify_mxcsr_round_up(void) {
    unsigned int m = get_mxcsr();
    return ((m & 0x6000u) == 0x4000u) && ((m & 0x8040u) == 0u);
}

static int verify_mxcsr_round_near(void) {
    unsigned int m = get_mxcsr();
    return ((m & 0x6000u) == 0x0000u) && ((m & 0x8040u) == 0u);
}

static __attribute__((noinline)) void set_round_up(void) {
    unsigned int m = get_mxcsr();
    m = (m & ~0x6000u) | 0x4000u; /* RC = +inf */
    set_mxcsr(m);
    if (!verify_mxcsr_round_up()) g_bad = 1;
}

static __attribute__((noinline)) void set_round_near(void) {
    unsigned int m = get_mxcsr();
    m = (m & ~0x6000u); /* RC = nearest-even */
    set_mxcsr(m);
    if (!verify_mxcsr_round_near()) g_bad = 1;
}

/* ==================== Directed-Rounding Interval Arithmetic ==================== */

typedef struct { double n, h; } I; /* represents [-n, h] under RC = +inf */

static double dmax(double a, double b) { return a > b ? a : b; }
static double dabs(double a) { return a < 0.0 ? -a : a; }

static I ipt(double x) {
    I r; r.n = -x; r.h = x;
    if (!(x <= 1e300 && x >= -1e300)) g_bad = 1;
    return r;
}

static I iiv(double a, double b) {
    I r; r.n = -a; r.h = b;
    if (!(a <= b && a >= -1e300 && b <= 1e300)) g_bad = 1;
    return r;
}

static double ilo(I a) { return -a.n; }
static double ihi(I a) { return a.h; }
static double imag(I a) { return dmax(dabs(a.n), dabs(a.h)); }

static __attribute__((noinline)) double imid(I a) {
    double m;
    set_round_near();
    m = 0.5 * (a.h - a.n);
    set_round_up();
    return m;
}

static I iadd(I a, I b) {
    I r; r.n = a.n + b.n; r.h = a.h + b.h;
    if (!(r.n <= 1e300 && r.h <= 1e300)) g_bad = 1;
    return r;
}

static I ineg(I a) { I r; r.n = a.h; r.h = a.n; return r; }
static I isub(I a, I b) { return iadd(a, ineg(b)); }

static I imul(I a, I b) {
    I r;
    double an = a.n, ah = a.h, bn = b.n, bh = b.h;
    r.h = dmax(dmax(an * bn, ah * bh), dmax((-an) * bh, ah * (-bn)));
    r.n = dmax(dmax(an * (-bn), (-ah) * bh), dmax(an * bh, ah * bn));
    if (!(r.n <= 1e300 && r.h <= 1e300)) g_bad = 1;
    return r;
}

static I iinv(I a) {
    I r;
    if (!(-a.n > 0.0 || a.h < 0.0)) {
        g_bad = 1; r.n = r.h = 1e300; return r;
    }
    r.h = 1.0 / (-a.n);
    r.n = (-1.0) / a.h;
    if (!(r.n <= 1e300 && r.h <= 1e300)) g_bad = 1;
    return r;
}

static I idiv(I a, I b) { return imul(a, iinv(b)); }
static I isym(double r) { return iiv(-r, r); }

static double pow2_double(int exp2) {
    uint64_t bits;
    double out = 0.0;
    if (exp2 < -1000 || exp2 > 1000) { g_bad = 1; return 1.0; }
    bits = ((uint64_t)(1023 + exp2)) << 52;
    memcpy(&out, &bits, sizeof(out));
    return out;
}

static I iscale_pow2(I a, int exp2) {
    double s = pow2_double(exp2);
    I r;
    r.n = a.n * s;
    r.h = a.h * s;
    if (!(r.n <= 1e300 && r.h <= 1e300)) g_bad = 1;
    return r;
}

/* ==================== Scalar Potential Specification ==================== */

typedef struct {
    int parity;          /* +1 for E_1 (g(0)=+f(0)), -1 for E_2 (g(0)=-f(0)) */
    int is_flat;         /* 1 for S(x) = max(0, x - 1), 0 for polynomial */
    double s1, s2, s4;   /* S(x) = s1*x + s2*x^2 + s4*x^4 when is_flat == 0 */
    double R_max;        /* integration ceiling */
} DiracSpec;

/* ==================== Taylor-18 Picard-Lindelof Propagator ==================== */

#define ORD_P 18

static void print_outward_13(double lo, double hi) {
    const uint64_t S13 = 10000000000000ULL;
    double scale = 10000000000000.0; /* exact in binary64 (< 2^53) */
    set_round_up();
    I p_lo = imul(ipt(lo), ipt(scale));
    I p_hi = imul(ipt(hi), ipt(scale));
    set_round_near();
    double vlo = ilo(p_lo);
    double vhi = ihi(p_hi);
    if (g_bad || vlo < 0.0 || vhi < 0.0 || vlo > 1e18 || vhi > 1e18) {
        fprintf(stderr, "print_outward_13 overflow/error (g_bad=%d)\n", g_bad);
        exit(10);
    }
    uint64_t nlo = (uint64_t)vlo;
    uint64_t nhi = (uint64_t)vhi;
    if ((double)nhi < vhi) nhi++;
    printf("[%llu.%013llu, %llu.%013llu]",
           (unsigned long long)(nlo / S13), (unsigned long long)(nlo % S13),
           (unsigned long long)(nhi / S13), (unsigned long long)(nhi % S13));
}

static uint64_t floor_scaled_12(double x) {
    const double scale = 1000000000000.0;
    set_round_up();
    I p = imul(ipt(x), ipt(scale));
    set_round_near();
    double v = ilo(p);
    if (g_bad || v < 0.0 || v > 1e18) {
        fprintf(stderr, "floor_scaled_12 overflow/error (g_bad=%d)\n", g_bad);
        exit(10);
    }
    return (uint64_t)v;
}

typedef struct {
    int ok_lower;   /* 1 => proved E < E_k */
    int ok_upper;   /* 1 => proved E > E_k */
    int tail_s_ok;
    int f_pos_ok;
    int g_pos_ok;
    int f_gt_g_ok;
} CertResult;

static void eval_S_taylor(const DiracSpec *spec, double x0, double h,
                          I *s, double *smax_out) {
    int j;
    for (j = 0; j <= 4; j++) s[j] = ipt(0.0);

    if (spec->is_flat) {
        if (x0 + h <= 1.0) {
            *smax_out = 0.0;
        } else {
            /* Grid aligns cleanly at x = 1.0 */
            s[0] = isub(ipt(x0), ipt(1.0));
            s[1] = ipt(1.0);
            *smax_out = ihi(isub(ipt(x0 + h), ipt(1.0)));
        }
    } else {
        I x = ipt(x0);
        I x2 = imul(x, x);
        I x3 = imul(x2, x);
        I x4 = imul(x2, x2);
        s[0] = iadd(imul(ipt(spec->s1), x),
               iadd(imul(ipt(spec->s2), x2), imul(ipt(spec->s4), x4)));
        s[1] = iadd(ipt(spec->s1),
               iadd(imul(ipt(2.0 * spec->s2), x), imul(ipt(4.0 * spec->s4), x3)));
        s[2] = iadd(ipt(spec->s2), imul(ipt(6.0 * spec->s4), x2));
        s[3] = imul(ipt(4.0 * spec->s4), x);
        s[4] = ipt(spec->s4);

        I xh = ipt(x0 + h);
        I xh2 = imul(xh, xh);
        I xh4 = imul(xh2, xh2);
        *smax_out = ihi(iadd(imul(ipt(dabs(spec->s1)), xh),
                        iadd(imul(ipt(dabs(spec->s2)), xh2),
                             imul(ipt(dabs(spec->s4)), xh4))));
    }
}

/* Propagate first-order Dirac system on [0, h] for point basis vector (f0_pt, g0_pt):
 *   f'(t) =  S(t) f(t) - E g(t)
 *   g'(t) =  E f(t) - S(t) g(t)
 */
static void step_dirac_basis(const I *s, double E, double smax, double h,
                             double f0_pt, double g0_pt,
                             I *f_h, I *g_h, I *f_box_out, I *g_box_out, int *bad) {
    I fc[ORD_P + 1], gc[ORD_P + 1];
    I Ei = ipt(E);
    int k, j;

    fc[0] = ipt(f0_pt);
    gc[0] = ipt(g0_pt);
    for (k = 0; k < ORD_P; k++) {
        I sf = ipt(0.0);
        I sg = ipt(0.0);
        int jmax = k < 4 ? k : 4;
        for (j = 0; j <= jmax; j++) {
            sf = iadd(sf, imul(s[j], fc[k - j]));
            sg = iadd(sg, imul(s[j], gc[k - j]));
        }
        I rhs_f = isub(sf, imul(Ei, gc[k]));
        I rhs_g = isub(imul(Ei, fc[k]), sg);
        I inv_kp1 = iinv(ipt((double)(k + 1)));
        fc[k + 1] = imul(rhs_f, inv_kp1);
        gc[k + 1] = imul(rhs_g, inv_kp1);
    }

    I h_i = ipt(h);
    I h_pows[ORD_P + 6];
    h_pows[0] = ipt(1.0);
    for (k = 1; k <= ORD_P + 5; k++) h_pows[k] = imul(h_pows[k - 1], h_i);

    /* Rigorous polynomial defects R_f(t) = S(t) f_T(t) - E g_T(t) - f_T'(t)
     * and R_g(t) = E f_T(t) - S(t) g_T(t) - g_T'(t) across degrees 0..ORD_P+4 */
    double Df = 0.0, Dg = 0.0;
    for (k = 0; k <= ORD_P + 4; k++) {
        I rf = ipt(0.0);
        I rg = ipt(0.0);
        int jmax = k < 4 ? k : 4;
        for (j = 0; j <= jmax; j++) {
            if (k - j <= ORD_P) {
                rf = iadd(rf, imul(s[j], fc[k - j]));
                rg = iadd(rg, imul(s[j], gc[k - j]));
            }
        }
        if (k <= ORD_P) {
            rf = isub(rf, imul(Ei, gc[k]));
            rg = isub(imul(Ei, fc[k]), rg);
        }
        if (k <= ORD_P - 1) {
            rf = isub(rf, imul(ipt((double)(k + 1)), fc[k + 1]));
            rg = isub(rg, imul(ipt((double)(k + 1)), gc[k + 1]));
        }
        Df += ihi(imul(ipt(imag(rf)), h_pows[k]));
        Dg += ihi(imul(ipt(imag(rg)), h_pows[k]));
    }
    double D_max = dmax(Df, Dg);
    I Mop = iadd(ipt(smax), ipt(dabs(E)));
    I hM = imul(h_i, Mop);
    I den = isub(ipt(1.0), hM);
    if (ilo(den) <= 0.0) { *bad = 1; return; }
    I eps_i = idiv(imul(h_i, ipt(D_max)), den);
    double eps = ihi(eps_i);

    I h_box = iiv(0.0, h);
    I f_box = fc[ORD_P], g_box = gc[ORD_P];
    for (k = ORD_P - 1; k >= 0; k--) {
        f_box = iadd(fc[k], imul(h_box, f_box));
        g_box = iadd(gc[k], imul(h_box, g_box));
    }
    *f_box_out = iadd(f_box, isym(eps));
    *g_box_out = iadd(g_box, isym(eps));

    I f_new = fc[ORD_P], g_new = gc[ORD_P];
    for (k = ORD_P - 1; k >= 0; k--) {
        f_new = iadd(fc[k], imul(h_i, f_new));
        g_new = iadd(gc[k], imul(h_i, g_new));
    }
    *f_h = iadd(f_new, isym(eps));
    *g_h = iadd(g_new, isym(eps));
}

static CertResult run_dirac_barrier(const DiracSpec *spec, double E) {
    CertResult res = {0, 0, 0, 0, 0, 0};
    I f, g;
    double x = 0.0;
    int f_crossed_zero = 0;
    int g_crossed_zero = 0;

    g_bad = 0;
    set_round_up();

    if (!(E > 0.0)) {
        set_round_near();
        return res;
    }

    f = ipt(1.0);
    g = ipt((spec->parity > 0) ? 1.0 : -1.0);

    while (x < spec->R_max - 1e-12 && !g_bad) {
        double h = 0.0625; /* 1/16 */
        if (spec->is_flat && x < 1.0 && x + h > 1.0) {
            h = 1.0 - x;
        }
        if (x + h > spec->R_max) {
            h = spec->R_max - x;
        }
        if (h <= 0.0) break;

        I s[5];
        double smax = 0.0;
        for (;;) {
            eval_S_taylor(spec, x, h, s, &smax);
            double mop = smax + dabs(E);
            if (h * mop <= 0.25 || h <= 1e-5) break;
            h *= 0.5;
        }
        if (h * (smax + dabs(E)) >= 0.85) { g_bad = 1; break; }

        I m00, m10, phi1_box, psi1_box;
        I m01, m11, phi2_box, psi2_box;
        step_dirac_basis(s, E, smax, h, 1.0, 0.0, &m00, &m10, &phi1_box, &psi1_box, &g_bad);
        step_dirac_basis(s, E, smax, h, 0.0, 1.0, &m01, &m11, &phi2_box, &psi2_box, &g_bad);
        if (g_bad) break;

        I f_box = iadd(imul(phi1_box, f), imul(phi2_box, g));
        I g_box = iadd(imul(psi1_box, f), imul(psi2_box, g));
        if (ilo(f_box) <= 0.0) f_crossed_zero = 1;
        if (spec->parity > 0 && ilo(g_box) <= 0.0) g_crossed_zero = 1;

        I f_new = iadd(imul(m00, f), imul(m01, g));
        I g_new = iadd(imul(m10, f), imul(m11, g));
        f = f_new;
        g = g_new;
        if (g_bad) break;

        if (ihi(f) < 0.0) {
            res.ok_upper = 1;
            break;
        }

        double mg = dmax(imag(f), imag(g));
        if (mg > 65536.0) {
            f = iscale_pow2(f, -16);
            g = iscale_pow2(g, -16);
        } else if (mg > 0.0 && mg < 1.0 / 65536.0) {
            f = iscale_pow2(f, 16);
            g = iscale_pow2(g, 16);
        }
        if (g_bad) break;
        x += h;
    }

    if (!g_bad && !res.ok_upper) {
        double s_at_R_lo = 0.0;
        if (spec->is_flat) {
            s_at_R_lo = (x >= 1.0) ? ilo(isub(ipt(x), ipt(1.0))) : -1.0;
        } else {
            I xi = ipt(x);
            I x2 = imul(xi, xi);
            I x4 = imul(x2, x2);
            I si = iadd(imul(ipt(spec->s1), xi),
                   iadd(imul(ipt(spec->s2), x2), imul(ipt(spec->s4), x4)));
            s_at_R_lo = ilo(si);
        }
        res.tail_s_ok = (s_at_R_lo > E);
        res.f_gt_g_ok = (ilo(isub(f, g)) > 0.0);
        res.f_pos_ok = (!f_crossed_zero) && (ilo(f) > 0.0);
        res.g_pos_ok = (spec->parity < 0) || ((!g_crossed_zero) && (ilo(g) > 0.0));
        if (!g_bad && res.tail_s_ok && res.f_pos_ok && res.g_pos_ok && res.f_gt_g_ok) {
            res.ok_lower = 1;
        }
    }

    set_round_near();
    if (g_bad) {
        res.ok_lower = 0;
        res.ok_upper = 0;
    }
    return res;
}

typedef struct {
    double lo, hi;
} Bracket;

static Bracket certify_eigenvalue(const DiracSpec *spec, double init_lo, double init_hi) {
    double lo = init_lo, hi = init_hi;
    CertResult r_lo = run_dirac_barrier(spec, lo);
    CertResult r_hi = run_dirac_barrier(spec, hi);
    if (!r_lo.ok_lower || !r_hi.ok_upper) {
        fprintf(stderr, "Initial bracket failed for parity=%+d [%g, %g] (lo:%d hi:%d)\n",
                spec->parity, init_lo, init_hi, r_lo.ok_lower, r_hi.ok_upper);
        exit(2);
    }
    int iter;
    for (iter = 0; iter < 56; iter++) {
        set_round_up();
        double mid = imid(iiv(lo, hi));
        set_round_near();
        if (mid <= lo || mid >= hi) break;
        CertResult r_mid = run_dirac_barrier(spec, mid);
        if (r_mid.ok_lower) {
            lo = mid;
        } else if (r_mid.ok_upper) {
            hi = mid;
        } else {
            break;
        }
    }
    if (!run_dirac_barrier(spec, lo).ok_lower || !run_dirac_barrier(spec, hi).ok_upper) {
        fprintf(stderr, "Final endpoint re-certification failed!\n");
        exit(3);
    }
    Bracket b = {lo, hi};
    return b;
}

static Bracket interval_ratio(Bracket num, Bracket den) {
    g_bad = 0;
    set_round_up();
    I n_i = iiv(num.lo, num.hi);
    I d_i = iiv(den.lo, den.hi);
    I q = idiv(n_i, d_i);
    set_round_near();
    if (g_bad) {
        fprintf(stderr, "interval_ratio failed (g_bad set)\n");
        exit(8);
    }
    Bracket out = {ilo(q), ihi(q)};
    return out;
}

static int run_sabotage_suite(Bracket e1_cone, Bracket e2_cone, Bracket C_dirac) {
    int passed = 0;
    printf("\n=== Paired Sabotage Suite (6 Targets) ===\n");

    /* Test 1: Swapped upper endpoint passed to lower barrier for E_1(|x|) */
    {
        DiracSpec s = {+1, 0, 1.0, 0.0, 0.0, 9.0};
        int ctrl = run_dirac_barrier(&s, e1_cone.lo).ok_lower;
        int sab  = run_dirac_barrier(&s, e1_cone.hi).ok_lower;
        printf("  Test 1 (E_1(|x|) upper endpoint passed to lower barrier): CTRL=%s SAB=%s\n",
               ctrl ? "PASS" : "FAIL", (!sab) ? "REJECTED (OK)" : "UNEXPECTED PASS");
        if (ctrl && !sab) passed++;
    }
    /* Test 2: Swapped lower endpoint passed to upper barrier for E_2(|x|) */
    {
        DiracSpec s = {-1, 0, 1.0, 0.0, 0.0, 9.0};
        int ctrl = run_dirac_barrier(&s, e2_cone.hi).ok_upper;
        int sab  = run_dirac_barrier(&s, e2_cone.lo).ok_upper;
        printf("  Test 2 (E_2(|x|) lower endpoint passed to upper barrier): CTRL=%s SAB=%s\n",
               ctrl ? "PASS" : "FAIL", (!sab) ? "REJECTED (OK)" : "UNEXPECTED PASS");
        if (ctrl && !sab) passed++;
    }
    /* Test 3: Wrong parity trace (+1 instead of -1) claimed as E_2(|x|) lower bound */
    {
        DiracSpec s_true = {-1, 0, 1.0, 0.0, 0.0, 9.0};
        DiracSpec s_fake = {+1, 0, 1.0, 0.0, 0.0, 9.0};
        int ctrl = run_dirac_barrier(&s_true, e2_cone.lo).ok_lower &&
                   run_dirac_barrier(&s_true, e2_cone.hi).ok_upper;
        int sab  = run_dirac_barrier(&s_fake, e2_cone.lo).ok_lower;
        printf("  Test 3 (wrong parity +1 claimed as E_2(|x|) lower bound): CTRL=%s SAB=%s\n",
               ctrl ? "PASS" : "FAIL", (!sab) ? "REJECTED (OK)" : "UNEXPECTED PASS");
        if (ctrl && !sab) passed++;
    }
    /* Test 4: False claim that S(x) = x^2 satisfies E_2 <= E_1.hi * C_dirac.hi */
    {
        DiracSpec s1 = {+1, 0, 0.0, 1.0, 0.0, 4.5};
        DiracSpec s2 = {-1, 0, 0.0, 1.0, 0.0, 4.5};
        Bracket b1 = certify_eigenvalue(&s1, 0.4, 1.2);
        set_round_up();
        double e_claim = ihi(imul(ipt(b1.hi), ipt(C_dirac.hi)));
        set_round_near();
        int ctrl = run_dirac_barrier(&s2, 2.5).ok_upper;
        int sab  = run_dirac_barrier(&s2, e_claim).ok_upper;
        printf("  Test 4 (false claim S(x)=x^2 ratio <= C_dirac.hi): CTRL=%s SAB=%s\n",
               ctrl ? "PASS" : "FAIL", (!sab) ? "REJECTED (OK)" : "UNEXPECTED PASS");
        if (ctrl && !sab) passed++;
    }
    /* Test 5: False claim that flat-bottom S(x)=(|x|-1)_+ satisfies E_2 <= E_1.hi * C_dirac.hi */
    {
        DiracSpec s1 = {+1, 1, 0.0, 0.0, 0.0, 9.5};
        DiracSpec s2 = {-1, 1, 0.0, 0.0, 0.0, 9.5};
        Bracket b1 = certify_eigenvalue(&s1, 0.2, 0.9);
        set_round_up();
        double e_claim = ihi(imul(ipt(b1.hi), ipt(C_dirac.hi)));
        set_round_near();
        int ctrl = run_dirac_barrier(&s2, 1.8).ok_upper;
        int sab  = run_dirac_barrier(&s2, e_claim).ok_upper;
        printf("  Test 5 (false claim S(x)=(|x|-1)_+ ratio <= C_dirac.hi): CTRL=%s SAB=%s\n",
               ctrl ? "PASS" : "FAIL", (!sab) ? "REJECTED (OK)" : "UNEXPECTED PASS");
        if (ctrl && !sab) passed++;
    }
    /* Test 6: Truncated R_max = 1.0 fails ONLY tail condition S(R_max) > E at E_2(|x|).lo */
    {
        DiracSpec s_ok    = {-1, 0, 1.0, 0.0, 0.0, 9.0};
        DiracSpec s_short = {-1, 0, 1.0, 0.0, 0.0, 1.0};
        CertResult r_ok = run_dirac_barrier(&s_ok, e2_cone.lo);
        CertResult r_sh = run_dirac_barrier(&s_short, e2_cone.lo);
        int isolated = r_sh.f_pos_ok && r_sh.g_pos_ok && r_sh.f_gt_g_ok && (!r_sh.tail_s_ok);
        printf("  Test 6 (truncated R_max=1.0 fails tail S(R)>E check, tail_s=%d f_pos=%d f_gt_g=%d): CTRL=%s SAB=%s\n",
               r_sh.tail_s_ok, r_sh.f_pos_ok, r_sh.f_gt_g_ok,
               r_ok.ok_lower ? "PASS" : "FAIL",
               (!r_sh.ok_lower && isolated) ? "REJECTED (OK)" : "UNEXPECTED PASS");
        if (r_ok.ok_lower && !r_sh.ok_lower && isolated) passed++;
    }

    printf("ALL %d/6 SABOTAGE TARGETS CLEANLY REJECTED [%s]\n",
           passed, passed == 6 ? "PASS" : "FAIL");
    return passed == 6 ? 0 : 1;
}

int main(int argc, char **argv) {
    int only_sabotage = 0;
    int i;
    for (i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--sabotage") == 0) only_sabotage = 1;
    }

    /* Verify MXCSR rounding control and FTZ=0 / DAZ=0 at startup */
    {
        volatile double one = 1.0, tiny = 1e-17;
        g_bad = 0;
        set_round_up();
        if (g_bad || !((one + tiny) > 1.0)) {
            fprintf(stderr, "MXCSR upward rounding / FTZ=0 / DAZ=0 verification failed\n");
            return 9;
        }
        set_round_near();
        if (g_bad || ((one + tiny) > 1.0)) {
            fprintf(stderr, "MXCSR nearest rounding restoration failed\n");
            return 9;
        }
    }

    /* 1. Certify linear cone S(x) = |x| */
    DiracSpec cone1 = {+1, 0, 1.0, 0.0, 0.0, 9.0};
    DiracSpec cone2 = {-1, 0, 1.0, 0.0, 0.0, 9.0};
    Bracket e1_cone = certify_eigenvalue(&cone1, 0.4, 1.3);
    Bracket e2_cone = certify_eigenvalue(&cone2, 1.2, 2.3);
    Bracket C_dirac = interval_ratio(e2_cone, e1_cone);

    if (only_sabotage) {
        return run_sabotage_suite(e1_cone, e2_cone, C_dirac);
    }

    printf("=== Certified Zero-libm Interval Enclosures: 1D Lorentz-Scalar Dirac Cone S(x)=|x| ===\n");
    printf("E_1(|x|) in [%a, %a] ", e1_cone.lo, e1_cone.hi);
    print_outward_13(e1_cone.lo, e1_cone.hi);
    printf("\n");
    printf("E_2(|x|) in [%a, %a] ", e2_cone.lo, e2_cone.hi);
    print_outward_13(e2_cone.lo, e2_cone.hi);
    printf("\n");
    printf("C_Dirac  in [%a, %a] ", C_dirac.lo, C_dirac.hi);
    print_outward_13(C_dirac.lo, C_dirac.hi);
    printf("\n");
    if (g_bad) return 10;

    /* Scaling verification: S(x) = 4|x| scales both eigenvalues by sqrt(4) = 2 */
    {
        DiracSpec cone4_1 = {+1, 0, 4.0, 0.0, 0.0, 5.0};
        DiracSpec cone4_2 = {-1, 0, 4.0, 0.0, 0.0, 5.0};
        Bracket e1_4 = certify_eigenvalue(&cone4_1, 1.0, 2.5);
        Bracket e2_4 = certify_eigenvalue(&cone4_2, 2.5, 4.5);
        Bracket r_4  = interval_ratio(e2_4, e1_4);
        if (r_4.hi < C_dirac.lo || C_dirac.hi < r_4.lo) {
            fprintf(stderr, "Scaling invariance check S(x)=4|x| disjoint from C_Dirac!\n");
            return 4;
        }
        printf("S(x)=4|x| : E_1 in [%a, %a], E_2 in [%a, %a], ratio in [%a, %a] [SCALE OK]\n",
               e1_4.lo, e1_4.hi, e2_4.lo, e2_4.hi, r_4.lo, r_4.hi);
    }

    /* 2. Certify strict inequality on benchmark non-conical even convex wells */
    printf("\n=== Certified Benchmark Convex Scalar Wells (Strict Inequality E_2/E_1 > C_Dirac) ===\n");
    struct {
        const char *name;
        int is_flat;
        double s1, s2, s4, rmax, lo1, hi1, lo2, hi2;
    } benches[4] = {
        {"x^2 (quadratic)",   0, 0.0, 1.0, 0.0, 4.5, 0.4, 1.2, 1.3, 2.6},
        {"x^4 (quartic)",     0, 0.0, 0.0, 1.0, 3.0, 0.3, 1.2, 1.4, 2.8},
        {"|x| + x^2 (pert.)", 0, 1.0, 1.0, 0.0, 4.5, 0.6, 1.6, 1.8, 3.2},
        {"(|x| - 1)_+ (flat)",1, 0.0, 0.0, 0.0, 9.5, 0.2, 0.9, 0.7, 1.8}
    };

    for (i = 0; i < 4; i++) {
        DiracSpec sp1 = {+1, benches[i].is_flat, benches[i].s1, benches[i].s2, benches[i].s4, benches[i].rmax};
        DiracSpec sp2 = {-1, benches[i].is_flat, benches[i].s1, benches[i].s2, benches[i].s4, benches[i].rmax};
        Bracket b1 = certify_eigenvalue(&sp1, benches[i].lo1, benches[i].hi1);
        Bracket b2 = certify_eigenvalue(&sp2, benches[i].lo2, benches[i].hi2);
        Bracket rq = interval_ratio(b2, b1);
        set_round_up();
        double margin_raw = ilo(isub(ipt(rq.lo), ipt(C_dirac.hi)));
        set_round_near();
        uint64_t margin_12 = floor_scaled_12(margin_raw);
        if (g_bad || !(rq.lo > C_dirac.hi)) {
            fprintf(stderr, "Benchmark %s failed strict separation above C_Dirac!\n", benches[i].name);
            return 5 + i;
        }
        printf("%-20s: E_1 in [%a, %a], E_2 in [%a, %a], ratio in [%a, %a] ",
               benches[i].name, b1.lo, b1.hi, b2.lo, b2.hi, rq.lo, rq.hi);
        print_outward_13(rq.lo, rq.hi);
        if (g_bad) return 10;
        printf(" > C_Dirac.hi (margin_lo>=%llu.%012llu) [PASS]\n",
               (unsigned long long)(margin_12 / 1000000000000ULL),
               (unsigned long long)(margin_12 % 1000000000000ULL));
    }

    printf("\nALL CERTIFICATIONS PASSED\n");
    return 0;
}
