"""Publication-grade vector PDF figures for:
Sharp Conical Lower Bound for the Fundamental Eigenvalue Ratio of
One-Dimensional Lorentz-Scalar Confining Dirac Operators.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

plt.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Latin Modern Roman", "Times New Roman"],
    "mathtext.fontset": "cm",
    "font.size": 10.5,
    "axes.titlesize": 11.5,
    "axes.labelsize": 10.5,
    "xtick.labelsize": 10.0,
    "ytick.labelsize": 10.0,
    "legend.fontsize": 8.8,
    "axes.linewidth": 0.9,
    "lines.linewidth": 1.8,
})

BLUE = "#0072B2"
VERMILION = "#D55E00"
GREEN = "#009E73"
ORANGE = "#E69F00"
PURPLE = "#CC79A7"
DARK = "#222222"
GRAY = "#777777"

C_DIRAC = 2.1172254719503736


def solve_dirac_eigenpair(S_fn, R, lo1=0.2, hi1=None, lo2=0.5, hi2=None):
    def shoot(E, eps):
        nsteps = max(400, int(R / 0.01))
        dx = R / nsteps
        f, g = 1.0, float(eps)
        for k in range(nsteps):
            x = k * dx
            s0 = S_fn(x)
            sm = S_fn(x + 0.5 * dx)
            s1 = S_fn(x + dx)
            k1f, k1g = s0 * f - E * g, E * f - s0 * g
            f2, g2 = f + 0.5 * dx * k1f, g + 0.5 * dx * k1g
            k2f, k2g = sm * f2 - E * g2, E * f2 - sm * g2
            f3, g3 = f + 0.5 * dx * k2f, g + 0.5 * dx * k2g
            k3f, k3g = sm * f3 - E * g3, E * f3 - sm * g3
            f4, g4 = f + dx * k3f, g + dx * k3g
            k4f, k4g = s1 * f4 - E * g4, E * f4 - s1 * g4
            f += (dx / 6.0) * (k1f + 2.0 * k2f + 2.0 * k3f + k4f)
            g += (dx / 6.0) * (k1g + 2.0 * k2g + 2.0 * k3g + k4g)
            if f <= 0.0:
                return -1.0
            sc = max(abs(f), abs(g))
            if sc > 1e12:
                f /= sc
                g /= sc
        return f

    def find_first(eps, start_e):
        e = start_e
        while shoot(e, eps) > 0.0:
            e += 0.15
            if e > 25.0:
                raise RuntimeError("Bracket failed")
        return brentq(lambda E: shoot(E, eps), max(0.05, e - 0.15), e)

    e1 = find_first(+1, 0.2)
    e2 = find_first(-1, max(0.5, e1))
    return e1, e2


def compute_spinor_profiles(S_fn, R_grid, e1, e2):
    """Integrate forward on [0, R_tail] where R_tail is safely before growing mode blows up,
    or integrate inward from R_inf to 0 for clean decaying tail and match at x=0."""
    # Backward shooting from R_inf with asymptotic ratio f/g = E/(2 S) gives exact decaying mode!
    def back_solve(E, eps, R_inf=6.0):
        def rhs(x, y):
            f, g = y
            s = S_fn(x)
            return [s * f - E * g, E * f - s * g]
        sR = S_fn(R_inf)
        yR = [E / (2.0 * sR) * 1e-6, 1e-6]
        xs = np.linspace(R_inf, 0.0, 601)
        sol = solve_ivp(rhs, [R_inf, 0.0], yR, t_eval=xs, rtol=1e-12, atol=1e-15, max_step=0.02)
        x_fwd = sol.t[::-1]
        f_fwd = sol.y[0, ::-1]
        g_fwd = sol.y[1, ::-1]
        # Normalize half-line L^2 norm int_0^inf (f^2 + g^2) dx = 1
        nrm = np.sqrt(np.trapz(f_fwd ** 2 + g_fwd ** 2, x_fwd))
        f_fwd /= nrm
        g_fwd /= nrm
        # Ensure f_fwd[0] > 0
        if f_fwd[0] < 0:
            f_fwd = -f_fwd
            g_fwd = -g_fwd
        return np.interp(R_grid, x_fwd, f_fwd), np.interp(R_grid, x_fwd, g_fwd)

    f1, g1 = back_solve(e1, +1)
    f2, g2 = back_solve(e2, -1)
    return f1, g1, f2, g2


def make_fig1(out_path):
    xs = np.linspace(0.0, 3.2, 400)
    # Perturbed well S(x) = 0.5|x| + x^2
    S_fn = lambda x: 0.5 * abs(x) + x ** 2
    e1, e2 = solve_dirac_eigenpair(S_fn, 4.5, 0.6, 1.4, 1.5, 2.8)
    f1, g1, f2, g2 = compute_spinor_profiles(S_fn, xs, e1, e2)
    F = (2.0 * f2 * g2) / e2 - (2.0 * f1 * g1) / e1

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.4), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.07, right=0.97, top=0.88, bottom=0.14)

    # Panel (a): Spinor components on x >= 0
    ax1.plot(xs, f1, "-", color=BLUE, label=r"$f_1(x) > 0$ (ground, $g_1(0)=+f_1(0)$)")
    ax1.plot(xs, g1, "--", color=BLUE, alpha=0.75, label=r"$g_1(x) > 0$")
    ax1.plot(xs, f2, "-", color=VERMILION, label=r"$f_2(x) > 0$ (excited, $g_2(0)=-f_2(0)$)")
    ax1.plot(xs, g2, "-.", color=GREEN, label=r"$g_2(x)$ (crosses at $b > 0$)")
    ax1.axhline(0.0, color=GRAY, linewidth=0.8, linestyle=":")

    # Find zero b of g2
    idx_b = np.where((g2[:-1] <= 0) & (g2[1:] > 0))[0][0]
    b_val = xs[idx_b] - g2[idx_b] * (xs[idx_b + 1] - xs[idx_b]) / (g2[idx_b + 1] - g2[idx_b])
    ax1.plot([b_val], [0.0], "o", color=GREEN, markersize=5.5, zorder=5)
    ax1.annotate(rf"$b \approx {b_val:.2f}$", xy=(b_val, 0.0), xytext=(b_val + 0.25, -0.22),
                 fontsize=9.2, color=GREEN, arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.0))

    ax1.set_xlim(0.0, 2.6)
    ax1.set_ylim(-0.85, 1.05)
    ax1.set_xlabel(r"Position $x \geq 0$")
    ax1.set_ylabel(r"Normalized spinor amplitude")
    ax1.set_title(r"(a) Spinor signs for $S(x) = 0.5|x| + x^2$")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=8.0)

    # Panel (b): Single crossing of F(x) = 2 f2 g2 / E2 - 2 f1 g1 / E1
    idx_s = np.where((F[:-1] <= 0) & (F[1:] > 0))[0][0]
    s_val = xs[idx_s] - F[idx_s] * (xs[idx_s + 1] - xs[idx_s]) / (F[idx_s + 1] - F[idx_s])
    ax2.plot(xs, F, "-", color=DARK, linewidth=2.0, label=r"$F(x) = \frac{2 f_2 g_2}{E_2} - \frac{2 f_1 g_1}{E_1}$")
    ax2.fill_between(xs, F, 0.0, where=(F <= 0), color=BLUE, alpha=0.14, label=r"$F(x) < 0$ ($0 \leq x < s$)")
    ax2.fill_between(xs, F, 0.0, where=(F >= 0), color=VERMILION, alpha=0.18, label=r"$F(x) > 0$ ($x > s$)")
    ax2.axhline(0.0, color=GRAY, linewidth=0.9, linestyle=":")
    ax2.axvline(b_val, color=GREEN, linewidth=1.1, linestyle="--", alpha=0.8)
    ax2.plot([s_val], [0.0], "o", color=VERMILION, markersize=6.0, zorder=5)
    ax2.annotate(rf"Unique crossing $s \approx {s_val:.2f} > b$",
                 xy=(s_val, 0.0), xytext=(s_val + 0.25, 0.22),
                 fontsize=9.0, color=VERMILION, arrowprops=dict(arrowstyle="->", color=VERMILION, lw=1.0))
    ax2.annotate(r"$g_2(b)=0$", xy=(b_val, -0.55), xytext=(b_val - 0.08, -0.78),
                 fontsize=8.8, color=GREEN)

    ax2.set_xlim(0.0, 2.6)
    ax2.set_ylim(-1.15, 0.55)
    ax2.set_xlabel(r"Position $x \geq 0$")
    ax2.set_ylabel(r"Virial density difference $F(x)$")
    ax2.set_title(r"(b) Single-crossing structure ($F < 0$ on $[0, b]$)")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=8.2)

    fig.savefig(out_path)
    plt.close(fig)


def make_fig2(out_path):
    # Panel (a): Homotopy decay U_t(x) = S(x) + t|x|
    ts = np.array([0.0, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0])
    def homotopy_curve(S_fn, R):
        ratios = []
        for t in ts:
            Ut = lambda x, tv=t: S_fn(x) + tv * abs(x)
            e1, e2 = solve_dirac_eigenpair(Ut, R)
            ratios.append(e2 / e1)
        return np.array(ratios)

    r_x2 = homotopy_curve(lambda x: x ** 2, 4.2)
    r_x4 = homotopy_curve(lambda x: x ** 4, 3.0)
    r_flat = homotopy_curve(lambda x: max(0.0, abs(x) - 1.0), 8.5)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.4), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.07, right=0.97, top=0.88, bottom=0.14)

    # Panel (a): Homotopy decay U_t(x) = S(x) + t|x|
    ax1.plot(ts, r_x4, "^:", color=ORANGE, markersize=5.5, label=r"$S(x) = x^4$ ($2.8543 \to C_{\mathrm{Dirac}}$)")
    ax1.plot(ts, r_flat, "D-.", color=PURPLE, markersize=4.8, label=r"$S(x) = (|x|-1)_+$ ($2.8229 \to C_{\mathrm{Dirac}}$)")
    ax1.plot(ts, r_x2, "s--", color=GREEN, markersize=5.0, label=r"$S(x) = x^2$ ($2.5687 \to C_{\mathrm{Dirac}}$)")
    ax1.axhline(C_DIRAC, color=BLUE, linewidth=1.8, linestyle="-", label=rf"Sharp floor $C_{{\mathrm{{Dirac}}}} = {C_DIRAC:.4f}$")
    ax1.fill_between([-0.5, 16.5], 1.8, C_DIRAC, color=VERMILION, alpha=0.09)
    ax1.set_xlim(-0.4, 16.4)
    ax1.set_ylim(1.95, 2.95)
    ax1.set_xlabel(r"Homotopy parameter $t$ in $U_t(x) = S(x) + t|x|$")
    ax1.set_ylabel(r"Eigenvalue ratio $E_2(U_t)/E_1(U_t)$")
    ax1.set_title(r"(a) Strict homotopy monotonicity toward $C_{\mathrm{Dirac}}$")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=8.2)

    # Panel (b): Certified ratios & margins for Theorem 2 benchmarks
    labels = [r"$|x|$" + "\n(cone)", r"$|x|+x^2$" + "\n(pert.)", r"$x^2$" + "\n(quad.)", r"$(|x|-1)_+$" + "\n(flat)", r"$x^4$" + "\n(quart.)"]
    vals = [2.11722547, 2.33135205, 2.56872782, 2.82288179, 2.85430665]
    colors = [BLUE, DARK, GREEN, PURPLE, ORANGE]
    x_pos = np.arange(len(labels))
    bars = ax2.bar(x_pos, vals, color=colors, width=0.56, alpha=0.88, edgecolor=DARK, linewidth=0.8)
    ax2.axhline(C_DIRAC, color=BLUE, linestyle="--", linewidth=1.4, label=rf"$C_{{\mathrm{{Dirac}}}} = {C_DIRAC:.4f}$")
    for b, v in zip(bars, vals):
        ax2.text(b.get_x() + b.get_width() / 2.0, v + 0.03, f"{v:.4f}", ha="center", va="bottom", fontsize=8.8)
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(labels, fontsize=9.2)
    ax2.set_ylim(1.8, 3.05)
    ax2.set_ylabel(r"Certified eigenvalue ratio $E_2(S)/E_1(S)$")
    ax2.set_title(r"(b) Certified Theorem 2 benchmark separation")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=8.5)

    fig.savefig(out_path)
    plt.close(fig)


def make_intro_fig(out_path):
    xs = np.linspace(-2.1, 2.1, 400)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.07, right=0.97, top=0.88, bottom=0.15)

    ax1.plot(xs, np.abs(xs), "-", color=BLUE, linewidth=2.1, label=r"Cone $|x|$ ($E_2/E_1 = 2.1172$)")
    ax1.plot(xs, xs ** 2, "--", color=GREEN, label=r"Quadratic $x^2$ ($2.5687$)")
    ax1.plot(xs, np.maximum(0.0, np.abs(xs) - 1.0), "-.", color=PURPLE, label=r"Flat-bottom $(|x|-1)_+$ ($2.8229$)")
    ax1.plot(xs, xs ** 4, ":", color=ORANGE, label=r"Quartic $x^4$ ($2.8543$)")
    ax1.set_xlim(-2.1, 2.1)
    ax1.set_ylim(-0.1, 4.2)
    ax1.set_xlabel(r"Position $x$")
    ax1.set_ylabel(r"Lorentz-scalar mass $S(x)$")
    ax1.set_title(r"(a) Symmetric confining convex scalar potentials")
    ax1.legend(loc="upper center", frameon=True, framealpha=0.94, fontsize=8.2)

    # Panel (b): Positive and negative symmetric Dirac spectrum for S(x) = |x|
    levels = [-1.759870, -0.831215, 0.831215, 1.759870]
    names = [r"$-E_2$", r"$-E_1$", r"$+E_1$", r"$+E_2$"]
    cols = [GRAY, GRAY, BLUE, VERMILION]
    for lv, nm, c in zip(levels, names, cols):
        ax2.axhline(lv, color=c, linewidth=2.0, linestyle="-" if lv > 0 else "--")
        ax2.text(0.86, lv + 0.08, f"{nm} = {lv:+.4f}", color=c, fontsize=9.0, ha="right")
    ax2.axhline(0.0, color=DARK, linewidth=0.8, linestyle=":")
    ax2.annotate("", xy=(0.35, 1.759870), xytext=(0.35, 0.831215),
                 arrowprops=dict(arrowstyle="<->", color=DARK, lw=1.3))
    ax2.text(0.38, 1.29, r"$E_2 / E_1 = C_{\mathrm{Dirac}}$" + "\n" + r"$= 2.1172\dots$", fontsize=9.2, va="center")
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(-2.2, 2.2)
    ax2.set_xticks([])
    ax2.set_ylabel(r"Dirac energy $E$")
    ax2.set_title(r"(b) Symmetric spectrum of $H_D(|x|)$ (no zero mode)")

    fig.savefig(out_path)
    plt.close(fig)


def main():
    root = Path(__file__).resolve().parent.parent
    make_fig1(root / "figures" / "fig1_dirac_conical_and_spinors.pdf")
    make_fig2(root / "figures" / "fig2_homotopy_and_benchmarks.pdf")
    make_intro_fig(root / "intro" / "figures" / "fig1_dirac_well_overview.pdf")
    print("FIGURES GENERATED OK")


if __name__ == "__main__":
    main()
