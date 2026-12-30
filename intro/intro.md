---
title: "The Sharp Dirac Cone: Why Linear Scalar Confinement Minimizes the Fundamental Energy Ratio"
author: "Michaël Perreault"
description: "A plain-English introduction to the sharp conical lower bound for the fundamental positive eigenvalue ratio of one-dimensional Lorentz-scalar confining Dirac operators: why the linear cone S(x) = c|x| sets the universal floor across all even confining convex scalar potentials."
date: "2026-12-30"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Dirac conical eigenvalue ratio"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** A relativistic spin-1/2 particle on a line trapped by a position-dependent scalar mass $S(x)$ obeys the one-dimensional Lorentz-scalar Dirac equation $H_D(S) = -i\sigma_2 \partial_x + \sigma_1 S(x)$. When $S(x)$ is symmetric, convex, non-constant, and grows without bound at infinity with $S(0) = 0$, the discrete energy spectrum is symmetric about zero with positive levels $0 < E_1(S) < E_2(S) < \cdots$. What is the smallest possible ratio $E_2(S)/E_1(S)$ across all such confining convex scalar wells? This plain-English companion explains why the sharp V-shaped linear cone $S(x) = c|x|$ ($c > 0$) sets the universal minimum $C_{\mathrm{Dirac}} = E_2(|x|)/E_1(|x|) = 2.11722547195\ldots$, strictly below quadratic, quartic, and flat-bottomed convex wells, and outlines the spinor single-crossing and dilation-virial proof without smoothness or derivative-growth assumptions.

**Keywords.** Dirac operator, Lorentz-scalar potential, convex confinement, eigenvalue ratio, parabolic cylinder function, dilation virial identity.

**MSC 2020.** 35P15 (primary); 34L15, 81Q10 (secondary).

*Version 1.0.1, 2026-12-30. DOI: [10.5281/zenodo.25798679](https://doi.org/10.5281/zenodo.25798679). Preprint. CC BY 4.0.*

# Relativistic confinement on a line {#sec.confinement}

In nonrelativistic quantum mechanics, a particle moving in a confining potential $V(x)$ satisfies a scalar second-order Schrödinger equation, and its energy levels grow unboundedly above zero. For a relativistic spin-1/2 particle governed by the one-dimensional Dirac equation, confinement works differently: coupling a real-valued potential $S(x)$ through the Pauli matrix $\sigma_1$ creates a position-dependent effective mass,
$$H_D(S) = -i\sigma_2 \partial_x + \sigma_1 S(x) = \begin{pmatrix} 0 & -\partial_x + S(x) \\ \partial_x + S(x) & 0 \end{pmatrix}.$$
Unlike a purely linear electrostatic vector potential, which couples to energy and exhibits Klein tunneling across steep barriers, a confining Lorentz-scalar mass $S(x) \to +\infty$ as $|x| \to \infty$ traps both particles and antiparticles cleanly without Klein paradoxes. The spectrum is purely discrete and symmetric about $E = 0$, consisting of pairs $\pm E_1(S), \pm E_2(S), \dots$ with $0 < E_1(S) < E_2(S) < \cdots$ and no zero-energy bound state when $S \ge 0$ is confining on both rays.

In general, rescaling $S(x)$ to $a S(a x)$ ($a > 0$) rescales every energy level by $a$ via the coordinate change $y = a x$; in particular, replacing the unit cone $|x|$ by $c|x|$ ($c > 0$) rescales every eigenvalue uniformly by $\sqrt{c}$. Thus the dimensionless ratio $E_2(S)/E_1(S)$ measures the pure geometric shape of the scalar confining well. Figure \ref{fig.intro} illustrates four representative symmetric convex scalar potentials together with the symmetric Dirac spectrum of the sharp unit cone $S(x) = |x|$.

![Comparison of symmetric convex Lorentz-scalar potentials and the spectrum of the linear Dirac cone. Panel (a) plots four even confining convex wells for $-2.1 \le x \le 2.1$: the sharp linear cone $|x|$ (ratio 2.1172), quadratic $x^2$ (2.5687), flat-bottom $(|x|-1)_+$ (2.8229), and quartic $x^4$ (2.8543). Panel (b) shows the symmetric positive and negative energy levels of the linear cone $H_D(|x|)$, with no zero mode and fundamental ratio $E_2/E_1 = C_{\mathrm{Dirac}}$.](figures/fig1_dirac_well_overview.pdf){#fig.intro}

<!-- audio-description
Two-panel vector plot. Panel (a) plots four even convex potentials on [-2.1, 2.1]: |x| (blue solid, ratio 2.1172), x^2 (green dashed, ratio 2.5687), flat-bottom (|x|-1)_+ (purple dash-dot, ratio 2.8229), and x^4 (orange dotted, ratio 2.8543). Panel (b) shows horizontal energy lines for the linear cone H_D(|x|) at -1.7599, -0.8312, +0.8312, and +1.7599, highlighting the positive ground-to-excited ratio E_2/E_1 = C_Dirac = 2.1172...
-->

Across all four examples, narrowing the well toward a sharp corner lowers the ratio, with the linear cone sitting strictly below every curved or flat-bottomed convex competitor.

# Why the sharp linear cone minimizes the ratio {#sec.cone}

For any even, finite, non-constant, confining convex scalar potential $S : \mathbb{R} \to [0, \infty)$ with $S(0) = 0$, the squared operator $H_D(S)^2$ splits diagonally into two partner Schrödinger-type operators $A^* A$ and $AA^*$, where $A = \partial_x + S$ and $A^* = -\partial_x + S$. On the lower spinor component $f$, the positive squared energies $E_k^2$ are simple ordered eigenvalues of $AA^*$, which carries the weak effective potential $S^2 + S'$. By Sturm-Liouville oscillation theory, the ground profile $f_1$ has no zeros, while the excited profile $f_2$ has exactly one zero.

Combining the reflection symmetry $g(x) = \pm f(-x)$ with the integral representation linking the upper component $g$ to $f$ reveals a striking asymmetry in the zeros of the excited spinor:

- **Ground state ($E_1$):** Both components $f_1$ and $g_1$ stay strictly positive everywhere on $\mathbb{R}$, matching at the origin with $g_1(0) = +f_1(0)$.
- **First excited state ($E_2$):** The single zero of $f_2$ lies strictly to the left of the origin, so $f_2 > 0$ on the entire right half-line $[0, \infty)$, whereas $g_2$ starts negative at $g_2(0) = -f_2(0)$ and crosses from negative to positive at a unique point $b > 0$.

Beyond $b$, Wronskian comparison for both components forces the ratios $f_2/f_1$ and $g_2/g_1$ to increase strictly. Normalizing each spinor on the half-line by $\int_0^\infty (f_k^2 + g_k^2)\,dx = 1$, the normalized spinor density difference $F(x) = 2 f_2(x) g_2(x)/E_2 - 2 f_1(x) g_1(x)/E_1$ is strictly negative throughout $[0, b]$ and crosses from negative to positive at most once on $(b, \infty)$.

# Deforming smoothly to the cone {#sec.homotopy}

To compare any symmetric convex well $S(x)$ directly with the linear cone without variational compactness traps, we connect them along the straight-line homotopy $U_t(x) = S(x) + t|x|$ for $t \ge 0$. For $t > 0$, differentiating the Dirac eigenvalues in $t$ and applying a dilation virial identity on the half-line gives
$$\int_0^\infty \bigl(U_t(x) + x U_t'(x)\bigr) F_t(x)\,dx = 0, \qquad \frac{d}{dt}\ln\frac{E_2(U_t)}{E_1(U_t)} = \int_0^\infty x F_t(x)\,dx.$$
Because the positive virial weight $U_t + x U_t'$ is strictly positive almost everywhere on $(0, \infty)$ (and via its left one-sided derivative everywhere on $(0, \infty)$), the vanishing virial integral forces $F_t$ to cross zero at a unique point $s_t > b_t > 0$. Because $U_t$ is convex with $U_t(0) = 0$, the virial slope $H_t(x) = U_t(x)/x + U_t'(x)$ (understood via its one-sided derivatives $H_t^\pm$ at corners) is nondecreasing on $(0, \infty)$. Subtracting an intermediate value $h_t \in [H_t^-(s_t), H_t^+(s_t)]$ ($h_t > 0$) forces $(H_t(x) - h_t) F_t(x) \ge 0$ almost everywhere, driving the logarithmic derivative strictly negative unless $S(x) = c|x|$. Rescaling coordinates by $x = y/\sqrt{t}$ and dividing energies by $\sqrt{t}$ as $t \to \infty$ converges to the unit linear cone $H_D(|y|)$, whose exact eigenvalues solve the parabolic-cylinder equations $D_{E^2/2}(0) = \pm \frac{E}{\sqrt{2}} D_{E^2/2 - 1}(0)$ and yield $C_{\mathrm{Dirac}} \approx 2.11722547195$.

# Verification and scope {#sec.scope}

The finite algebraic and rational consequences of the proof (spinor sign factorization under assumed ordered component ratios, single-crossing logic, virial-convexity sign monotonicity from signed integral inputs, homotopy transitivity, symplectic determinant $S$-cancellation, linear-cone rigidity after virial integration, and rational interval-enclosure audits on the supplied C99 receipt literals) are checked without sorry in the standalone Lean 4.36.0 library under lean/DiracConicalRatio/, audited in lean/AxiomsCheck.lean with lake env leanchecker exit 0 (while the continuum operator theory, differential equations, virial integration, numerical execution, link from C99 hex outputs to literals, and Prüfer barrier steps are proved in prose in paper.md). The certified intervals for $C_{\mathrm{Dirac}}$ and strict separations for the quadratic ($x^2$), quartic ($x^4$), perturbed cone ($|x| + x^2$), and flat-bottom ($(|x|-1)_+$) benchmark wells are verified by the zero-libm directed-rounding C99 interval solver in code/cert_dirac_cone.c with byte-identical dual-compiler parity across GCC 15.2.0 and GCC 13.3.0, a 6-target sabotage suite, and high-precision cross-checks in code/mpmath_crosscheck.py. The theorem applies specifically to even, finite, non-constant, confining convex Lorentz-scalar potentials $S \ge 0$ with $S(0) = 0$; asymmetric scalar potentials, non-convex wells, and electrostatic vector couplings lie outside the scope of the bound.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to John R. Hiller, whose solution of the linear Lorentz-scalar Dirac equation in *Solution of the one-dimensional Dirac equation with a linear scalar potential*, Amer. J. Phys. 70 [Hil02], led us to the exact conical benchmark on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# References {#sec.references .unnumbered}

- **[Hil02]** J. R. Hiller, *Solution of the one-dimensional Dirac equation with a linear scalar potential*, Amer. J. Phys. **70** (2002), 522-524, doi:10.1119/1.1456074, arXiv:quant-ph/0111011.
