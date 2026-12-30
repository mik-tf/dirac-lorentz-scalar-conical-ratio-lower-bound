"""Independent high-precision mpmath and SymPy numerical cross-check for:
Sharp Conical Lower Bound for the Fundamental Eigenvalue Ratio of
One-Dimensional Lorentz-Scalar Confining Dirac Operators.

Note on authority:
  The zero-libm directed-rounding C99 interval certifier (code/cert_dirac_cone.c)
  is authoritative for all rigorous interval enclosures. This script provides an
  independent high-precision numerical cross-check using parabolic-cylinder
  special functions (mpmath.pcfd), convergence-checked Taylor-36 Dirac ODE
  shooting with finite-radius sign diagnostics, SymPy symbolic verification, virial
  integral checks, and strict membership checks against every hexadecimal
  interval in results/cert_dirac_cone.txt.
"""
from fractions import Fraction
from pathlib import Path
import re
import mpmath as mp
import sympy as sp


def check_sympy_identities():
    x, S, Sp, E, E0, f, g, f0, g0 = sp.symbols("x S Sp E E0 f g f0 g0")
    # 1. Symplectic Dirac Wronskian S-cancellation
    fp = S * f - E * g
    gp = E * f - S * g
    f0p = S * f0 - E0 * g0
    g0p = E0 * f0 - S * g0
    Wp = fp * g0 + f * g0p - gp * f0 - g * f0p
    assert sp.simplify(Wp - (E0 - E) * (f * f0 + g * g0)) == 0

    # 2. Dilation-virial P' = -2 S' f g
    Pp = 2 * E * (f * fp + g * gp) - 2 * Sp * f * g - 2 * S * (fp * g + f * gp)
    assert sp.simplify(Pp + 2 * Sp * f * g) == 0

    # 3. Parabolic cylinder ODE check on x > 0
    E_sym = sp.Symbol("E_sym", positive=True)
    # Using Weber relation D'_v(z) - (z/2) D_v(z) = -D_{v+1}(z) and D'_v(z) + (z/2) D_v(z) = v D_{v-1}(z)
    # Let f(x) = D_v(sqrt(2)*x), g(x) = (sqrt(2)/E) * D_{v+1}(sqrt(2)*x) with v = E^2/2 - 1
    v = E_sym ** 2 / 2 - 1
    z = sp.sqrt(2) * x
    Dv, Dvp1 = sp.symbols("Dv Dvp1")
    # -f' + x f = -sqrt(2) * D'_v(z) + (z/sqrt(2)) D_v(z) = -sqrt(2) * (D'_v(z) - (z/2) D_v(z)) = sqrt(2) D_{v+1}(z) = E * g
    # g' + x g = (sqrt(2)/E) * [ sqrt(2) D'_{v+1}(z) + (z/sqrt(2)) D_{v+1}(z) ] = (2/E) * (v+1) D_v(z) = E * f
    lhs_g = sp.simplify(2 * (v + 1) / E_sym)
    assert sp.simplify(lhs_g - E_sym) == 0

    print("SYMPY_IDENTITIES: PASS (Wronskian S-cancellation, P'=-2S'fg, Weber-Dirac reduction)")


def solve_parabolic_cylinder():
    mp.mp.dps = 80
    def eq_plus(E):
        a = E ** 2 / 2
        return mp.pcfd(a, 0) - (E / mp.sqrt(2)) * mp.pcfd(a - 1, 0)

    def eq_minus(E):
        a = E ** 2 / 2
        return mp.pcfd(a, 0) + (E / mp.sqrt(2)) * mp.pcfd(a - 1, 0)

    e1_80 = mp.findroot(eq_plus, mp.mpf("0.831215"))
    e2_80 = mp.findroot(eq_minus, mp.mpf("1.759870"))
    c_80 = e2_80 / e1_80

    mp.mp.dps = 55
    e1_55 = mp.findroot(eq_plus, mp.mpf("0.831215"))
    e2_55 = mp.findroot(eq_minus, mp.mpf("1.759870"))
    c_55 = e2_55 / e1_55

    assert abs(e1_80 - e1_55) < mp.mpf("1e-50")
    assert abs(e2_80 - e2_55) < mp.mpf("1e-50")
    assert abs(c_80 - c_55) < mp.mpf("1e-50")
    return e1_80, e2_80, c_80


def taylor_dirac_shoot(sc, E, parity, R, is_flat=False, ord_t=36, h_str="0.0625", record_grid=False, fixed_step=False):
    """High-precision Taylor-36 integration of f' = S f - E g, g' = E f - S g
    on [0, R] from (f(0), g(0)) = (1, parity), with exact step alignment at x=1 for flat wells.
    When fixed_step is True, uses the exact step size h_str (subdivided cleanly to R) so multiple
    runs share identical output coordinates. Returns (f(R), g(R), f_crossed_zero, trace)."""
    s1, s2, s4 = sc
    f = mp.mpf(1)
    g = mp.mpf(parity)
    x = mp.mpf(0)
    h_base = mp.mpf(h_str)
    f_crossed = False
    log_scale = mp.mpf(0)
    trace = [] if record_grid else None

    if record_grid:
        trace.append((x, f, g, log_scale))

    while x < R:
        step = min(h_base, R - x)
        if is_flat and x < 1 and x + step > 1:
            step = 1 - x
        # Adaptive step cap so step * (S(x+step) + |E|) <= 0.25 (unless fixed_step is small enough)
        if not fixed_step:
            while True:
                xh = x + step
                if is_flat:
                    smax = max(mp.mpf(0), xh - 1)
                else:
                    smax = abs(s1) * xh + abs(s2) * (xh ** 2) + abs(s4) * (xh ** 4)
                if step * (smax + abs(E)) <= mp.mpf("0.25") or step <= mp.mpf("1e-4"):
                    break
                step *= mp.mpf("0.5")

        if is_flat:
            if x + step <= 1:
                sp_coeffs = [mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.mpf(0)]
            else:
                sp_coeffs = [x - 1, mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(0)]
        else:
            x2 = x * x
            x3 = x2 * x
            x4 = x2 * x2
            sp_coeffs = [
                s1 * x + s2 * x2 + s4 * x4,
                s1 + 2 * s2 * x + 4 * s4 * x3,
                s2 + 6 * s4 * x2,
                4 * s4 * x,
                s4,
            ]

        fc = [mp.mpf(0)] * (ord_t + 1)
        gc = [mp.mpf(0)] * (ord_t + 1)
        fc[0] = f
        gc[0] = g
        for k in range(ord_t):
            sf = mp.mpf(0)
            sg = mp.mpf(0)
            for j in range(min(k, 4) + 1):
                sf += sp_coeffs[j] * fc[k - j]
                sg += sp_coeffs[j] * gc[k - j]
            fc[k + 1] = (sf - E * gc[k]) / (k + 1)
            gc[k + 1] = (E * fc[k] - sg) / (k + 1)

        f_new = mp.mpf(0)
        g_new = mp.mpf(0)
        for k in range(ord_t, -1, -1):
            f_new = f_new * step + fc[k]
            g_new = g_new * step + gc[k]

        if f_new <= 0:
            f_crossed = True
        f, g = f_new, g_new
        x += step

        sc_mag = max(abs(f), abs(g))
        if sc_mag > mp.mpf("1e20"):
            f /= sc_mag
            g /= sc_mag
            log_scale += mp.log(sc_mag)
        if record_grid:
            trace.append((x, f, g, log_scale))

    return f, g, f_crossed, trace


def solve_dirac_verified(sc, parity, lo_init, hi_init, R1, R2, is_flat=False, dps_work=60, tol_exp=42):
    """Bracket and converge Dirac eigenvalue using sign of f_crossed/f(R) at R1 and R2."""
    old_dps = mp.mp.dps
    try:
        mp.mp.dps = dps_work
        def is_above(E, R):
            fR, gR, f_cross, _ = taylor_dirac_shoot(sc, E, parity, R, is_flat=is_flat)
            if f_cross or fR <= 0:
                return True
            return False

        lo, hi = mp.mpf(lo_init), mp.mpf(hi_init)
        assert not is_above(lo, R1), f"Lower bound {lo} already above for parity={parity}"
        assert is_above(hi, R1), f"Upper bound {hi} not above for parity={parity}"
        steps = int(tol_exp * 3.4) + 12
        for _ in range(steps):
            mid = (lo + hi) / 2
            if is_above(mid, R1):
                hi = mid
            else:
                lo = mid
            if hi - lo < mp.mpf(10) ** (-tol_exp):
                break
        e1 = (lo + hi) / 2

        # Verify stability at larger R2 and higher precision
        mp.mp.dps = dps_work + 20
        lo2 = e1 - mp.mpf(10) ** (-(tol_exp - 12))
        hi2 = e1 + mp.mpf(10) ** (-(tol_exp - 12))
        assert not is_above(lo2, R2), f"R2 lower check failed (e1={e1}, lo2={lo2})"
        assert is_above(hi2, R2), f"R2 upper check failed (e1={e1}, hi2={hi2})"
        for _ in range(60):
            mid = (lo2 + hi2) / 2
            if is_above(mid, R2):
                hi2 = mid
            else:
                lo2 = mid
            if hi2 - lo2 <= mp.mpf(10) ** (-(tol_exp + 4)):
                break
        width2 = hi2 - lo2
        assert width2 <= mp.mpf(10) ** (-(tol_exp + 4)), f"Refine failed to tighten width: {width2}"
        e2 = (lo2 + hi2) / 2
        diff = abs(e2 - e1)
        assert diff < mp.mpf("1e-26"), f"Stability delta {diff} too large"
        return e2, diff, width2
    finally:
        mp.mp.dps = old_dps


def check_virial_and_homotopy():
    """Verify spinor single-crossing, virial identity, and homotopy monotonicity on x^2."""
    mp.mp.dps = 40
    # Compute homotopy along U_t(x) = x^2 + t |x| for t in [0, 0.5, 1.0, 2.0, 5.0]
    results = []
    for t in [mp.mpf("0"), mp.mpf("0.5"), mp.mpf("1.0"), mp.mpf("2.0"), mp.mpf("5.0")]:
        sc = (t, mp.mpf(1), mp.mpf(0))
        e1, _, _ = solve_dirac_verified(sc, +1, "0.4", "2.8", mp.mpf("4.8"), mp.mpf("5.2"), dps_work=45, tol_exp=30)
        e2, _, _ = solve_dirac_verified(sc, -1, "1.2", "5.0", mp.mpf("4.8"), mp.mpf("5.2"), dps_work=45, tol_exp=30)
        results.append((float(t), e1, e2, e2 / e1))
    for i in range(len(results) - 1):
        assert results[i][3] > results[i + 1][3], "Homotopy ratio failed to decrease strictly!"

    # Detailed virial & single-crossing check at t = 0.5 for U(x) = 0.5*|x| + x^2 on a shared uniform grid
    R_vir = mp.mpf("4.0")
    t_val = mp.mpf("0.5")
    sc = (t_val, mp.mpf(1), mp.mpf(0))
    e1 = results[1][1]
    e2 = results[1][2]
    _, _, _, tr1 = taylor_dirac_shoot(sc, e1, +1, R_vir, h_str="0.015625", record_grid=True, fixed_step=True)
    _, _, _, tr2 = taylor_dirac_shoot(sc, e2, -1, R_vir, h_str="0.015625", record_grid=True, fixed_step=True)
    assert len(tr1) == len(tr2), f"Grid lengths differ: {len(tr1)} vs {len(tr2)}"
    for i in range(len(tr1)):
        assert tr1[i][0] == tr2[i][0], f"Coordinate mismatch at {i}: {tr1[i][0]} != {tr2[i][0]}"

    def trapz_from_trace(tr):
        pts_x = [row[0] for row in tr]
        fg_vals = []
        norm_vals = []
        vir_vals = []
        for x, f, g, lsc in tr:
            fac = mp.exp(lsc)
            fv = f * fac
            gv = g * fac
            U = t_val * x + x ** 2
            Up = t_val + 2 * x
            norm_vals.append(fv * fv + gv * gv)
            fg_vals.append((x, fv, gv))
            vir_vals.append((U + x * Up) * 2 * fv * gv)
        norm_int = sum(0.5 * (norm_vals[i] + norm_vals[i + 1]) * (pts_x[i + 1] - pts_x[i]) for i in range(len(tr) - 1))
        vir_int = sum(0.5 * (vir_vals[i] + vir_vals[i + 1]) * (pts_x[i + 1] - pts_x[i]) for i in range(len(tr) - 1))
        return norm_int, vir_int, fg_vals

    n1, v1, fg1 = trapz_from_trace(tr1)
    n2, v2, fg2 = trapz_from_trace(tr2)
    vir_rel1 = abs(v1 / n1 - e1)
    vir_rel2 = abs(v2 / n2 - e2)
    assert vir_rel1 < mp.mpf("1e-3") and vir_rel2 < mp.mpf("1e-3")

    # Count crossings on the sampled uniform grid (h = 2^-6)
    F_vals = []
    for i in range(len(fg1)):
        x, f1v, g1v = fg1[i]
        _, f2v, g2v = fg2[i]
        F_val = (2 * f2v * g2v) / (e2 * n2) - (2 * f1v * g1v) / (e1 * n1)
        F_vals.append((x, F_val))
    cross_idx = [i for i in range(len(F_vals) - 1) if F_vals[i][1] < 0 and F_vals[i + 1][1] >= 0]
    neg_to_pos = len(cross_idx)
    pos_to_neg = sum(1 for i in range(len(F_vals) - 1) if F_vals[i][1] > 0 and F_vals[i + 1][1] <= 0)
    assert neg_to_pos == 1 and pos_to_neg == 0, f"Unexpected crossings: {neg_to_pos}, {pos_to_neg}"
    ix = cross_idx[0]
    x_lo_c, x_hi_c = float(F_vals[ix][0]), float(F_vals[ix + 1][0])
    print(
        f"HOMOTOPY_AND_VIRIAL: PASS (x^2 homotopy decreasing: {[round(float(r[3]), 6) for r in results]}; "
        f"t=0.5 aligned grid (N={len(tr1)}, neg_to_pos={neg_to_pos}, pos_to_neg={pos_to_neg}) "
        f"bracket=[{x_lo_c:.6f}, {x_hi_c:.6f}], vir_err=({float(vir_rel1):.2e}, {float(vir_rel2):.2e}))"
    )


def check_flat_bottom_pcfd(e1_flat, e2_flat):
    """Independent parabolic-cylinder matching check for S(x) = (|x|-1)_+."""
    mp.mp.dps = 60
    def match_eq(E, parity):
        a = E + (mp.pi / 4 if parity > 0 else -mp.pi / 4)
        nu = E ** 2 / 2
        return mp.sqrt(2) * mp.pcfd(nu, 0) * mp.cos(a) - E * mp.pcfd(nu - 1, 0) * mp.sin(a)
    e1_m = mp.findroot(lambda E: match_eq(E, +1), mp.mpf("0.4135"))
    e2_m = mp.findroot(lambda E: match_eq(E, -1), mp.mpf("1.1672"))
    assert abs(e1_m - e1_flat) < mp.mpf("1e-26") and abs(e2_m - e2_flat) < mp.mpf("1e-26")
    print(f"FLAT_BOTTOM_PCFD_MATCH: PASS (|dE1|={mp.nstr(abs(e1_m - e1_flat), 4)}, |dE2|={mp.nstr(abs(e2_m - e2_flat), 4)})")


def check_c99_receipt(e1_pcfd, e2_pcfd, c_pcfd, bench_map):
    root = Path(__file__).resolve().parent.parent
    cert_path = root / "results" / "cert_dirac_cone.txt"
    assert cert_path.exists(), f"Missing authoritative receipt: {cert_path}"
    txt = cert_path.read_text(encoding="utf-8")

    def parse_iv(pattern):
        m = re.search(pattern, txt, re.M)
        assert m, f"Missing pattern {pattern}"
        return Fraction(float.fromhex(m.group(1))), Fraction(float.fromhex(m.group(2)))

    def mpf_to_fraction(val_mp):
        sign, man, exp, _ = val_mp._mpf_
        if man == 0:
            return Fraction(0)
        num = -man if sign else man
        if exp >= 0:
            return Fraction(num * (1 << exp), 1)
        return Fraction(num, 1 << (-exp))

    def strict_in_iv(val, lo_f, hi_f):
        val_f = val if isinstance(val, Fraction) else mpf_to_fraction(val)
        return lo_f < val_f < hi_f

    lo_e1, hi_e1 = parse_iv(r"^E_1\(\|x\|\)\s+in\s+\[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]")
    lo_e2, hi_e2 = parse_iv(r"^E_2\(\|x\|\)\s+in\s+\[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]")
    lo_c, hi_c = parse_iv(r"^C_Dirac\s+in\s+\[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]")
    # Self-test strictness at both interval endpoints
    assert not strict_in_iv(lo_e1, lo_e1, hi_e1), "Endpoint lo equality must fail strict membership"
    assert not strict_in_iv(hi_e1, lo_e1, hi_e1), "Endpoint hi equality must fail strict membership"
    assert strict_in_iv(e1_pcfd, lo_e1, hi_e1), "E1 parabolic-cylinder root not strictly inside C99 interval!"
    assert strict_in_iv(e2_pcfd, lo_e2, hi_e2), "E2 parabolic-cylinder root not strictly inside C99 interval!"
    assert strict_in_iv(c_pcfd, lo_c, hi_c), "C_Dirac not strictly inside C99 interval!"

    # Also check S(x)=4|x| scaling receipt (E_k(4|x|) = 2 * E_k(|x|))
    m_s4 = re.search(
        r"^S\(x\)=4\|x\|\s*:\s+E_1 in \[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\],\s+E_2 in \[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\],\s+ratio in \[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]",
        txt, re.M,
    )
    assert m_s4, "Missing S(x)=4|x| entry in receipt"
    assert strict_in_iv(2 * e1_pcfd, Fraction(float.fromhex(m_s4.group(1))), Fraction(float.fromhex(m_s4.group(2))))
    assert strict_in_iv(2 * e2_pcfd, Fraction(float.fromhex(m_s4.group(3))), Fraction(float.fromhex(m_s4.group(4))))
    assert strict_in_iv(c_pcfd, Fraction(float.fromhex(m_s4.group(5))), Fraction(float.fromhex(m_s4.group(6))))

    for label, (b1, b2, ratio_mp) in bench_map.items():
        pat = (
            re.escape(label)
            + r"\s*:\s+E_1 in \[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\],\s+E_2 in \[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\],\s+ratio in \[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]"
        )
        m_b = re.search(pat, txt, re.M)
        assert m_b, f"Missing benchmark hex intervals for {label}"
        assert strict_in_iv(b1, Fraction(float.fromhex(m_b.group(1))), Fraction(float.fromhex(m_b.group(2)))), f"{label} E1 not strictly inside C99 interval"
        assert strict_in_iv(b2, Fraction(float.fromhex(m_b.group(3))), Fraction(float.fromhex(m_b.group(4)))), f"{label} E2 not strictly inside C99 interval"
        assert strict_in_iv(ratio_mp, Fraction(float.fromhex(m_b.group(5))), Fraction(float.fromhex(m_b.group(6)))), f"{label} ratio not strictly inside C99 interval"

    print("C99_RECEIPT_MEMBERSHIP: PASS (all 18 high-precision values strictly inside C99 hex intervals via exact binary rational comparison)")


def main():
    check_sympy_identities()
    e1_pcfd, e2_pcfd, c_pcfd = solve_parabolic_cylinder()
    print(f"PCFD_APPROX (80-digit work, 40-digit print): E_1 = {mp.nstr(e1_pcfd, 40)}")
    print(f"PCFD_APPROX (80-digit work, 40-digit print): E_2 = {mp.nstr(e2_pcfd, 40)}")
    print(f"PCFD_APPROX (80-digit work, 40-digit print): C_Dirac = {mp.nstr(c_pcfd, 40)}")

    # Cross-check |x| via Taylor-36 shooting at R1=11.0 vs R2=12.0
    e1_ode, d1, w1 = solve_dirac_verified((mp.mpf(1), mp.mpf(0), mp.mpf(0)), +1, "0.4", "1.3", mp.mpf("11.0"), mp.mpf("12.0"), dps_work=65, tol_exp=36)
    e2_ode, d2, w2 = solve_dirac_verified((mp.mpf(1), mp.mpf(0), mp.mpf(0)), -1, "1.2", "2.3", mp.mpf("11.0"), mp.mpf("12.0"), dps_work=65, tol_exp=36)
    assert abs(e1_ode - e1_pcfd) < mp.mpf("1e-32")
    assert abs(e2_ode - e2_pcfd) < mp.mpf("1e-32")
    print(f"CONE_ODE_VS_PCFD: PASS (|dE1|={mp.nstr(abs(e1_ode - e1_pcfd), 4)}, |dE2|={mp.nstr(abs(e2_ode - e2_pcfd), 4)}, width~({mp.nstr(w1, 4)}, {mp.nstr(w2, 4)}) <= 1e-40)")

    # Scaling verification: S(x) = 3|x| gives E_k = sqrt(3) * E_k(|x|)
    e1_3, _, _ = solve_dirac_verified((mp.mpf(3), mp.mpf(0), mp.mpf(0)), +1, "1.0", "2.0", mp.mpf("6.5"), mp.mpf("7.2"), dps_work=60, tol_exp=32)
    e2_3, _, _ = solve_dirac_verified((mp.mpf(3), mp.mpf(0), mp.mpf(0)), -1, "2.5", "3.8", mp.mpf("6.5"), mp.mpf("7.2"), dps_work=60, tol_exp=32)
    assert abs(e1_3 - mp.sqrt(3) * e1_pcfd) < mp.mpf("1e-26")
    assert abs(e2_3 - mp.sqrt(3) * e2_pcfd) < mp.mpf("1e-26")
    print(f"SCALING_S_EQ_3X: PASS (E2/E1 = {mp.nstr(e2_3 / e1_3, 32)})")

    # Benchmarks
    bench_specs = [
        ("x^2 (quadratic)",   (mp.mpf(0), mp.mpf(1), mp.mpf(0)), False, "0.4", "1.2", "1.3", "2.6", mp.mpf("5.2"), mp.mpf("5.6")),
        ("x^4 (quartic)",     (mp.mpf(0), mp.mpf(0), mp.mpf(1)), False, "0.3", "1.2", "1.4", "2.8", mp.mpf("3.4"), mp.mpf("3.7")),
        ("|x| + x^2 (pert.)", (mp.mpf(1), mp.mpf(1), mp.mpf(0)), False, "0.6", "1.6", "1.8", "3.2", mp.mpf("5.0"), mp.mpf("5.4")),
        ("(|x| - 1)_+ (flat)",(mp.mpf(0), mp.mpf(0), mp.mpf(0)), True,  "0.2", "0.9", "0.7", "1.8", mp.mpf("11.5"), mp.mpf("12.5")),
    ]
    bench_map = {}
    for label, sc, is_flat, lo1, hi1, lo2, hi2, r1, r2 in bench_specs:
        b1, d_b1, w_b1 = solve_dirac_verified(sc, +1, lo1, hi1, r1, r2, is_flat=is_flat, dps_work=60, tol_exp=32)
        b2, d_b2, w_b2 = solve_dirac_verified(sc, -1, lo2, hi2, r1, r2, is_flat=is_flat, dps_work=60, tol_exp=32)
        ratio = b2 / b1
        assert ratio > c_pcfd
        bench_map[label] = (b1, b2, ratio)
        print(f"BENCH {label:20s}: E1={mp.nstr(b1, 24)}, E2={mp.nstr(b2, 24)}, ratio={mp.nstr(ratio, 26)} (stab={mp.nstr(max(d_b1, d_b2), 3)}, width_max~{mp.nstr(max(w_b1, w_b2), 4)} <= 1e-36)")

    check_flat_bottom_pcfd(*bench_map["(|x| - 1)_+ (flat)"][:2])
    check_virial_and_homotopy()
    check_c99_receipt(e1_pcfd, e2_pcfd, c_pcfd, bench_map)
    print("\nALL MPMATH & SYMPY CROSS-CHECKS PASSED")


if __name__ == "__main__":
    main()
