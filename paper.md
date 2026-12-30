---
title: "Sharp Conical Lower Bound for the Fundamental Eigenvalue Ratio of One-Dimensional Lorentz-Scalar Confining Dirac Operators"
author: "Michaël Perreault"
description: "Universal sharp lower bound E_2(S)/E_1(S) >= C_Dirac = 2.11722547195037358663... for one-dimensional Lorentz-scalar confining Dirac operators H_D(S) = -i sigma_2 d/dx + sigma_1 S(x) with even confining convex potentials S >= 0, S(0) = 0, and equality if and only if S(x) = c|x|."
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
    \usepackage{needspace}
    \numberwithin{lemma}{section}
    \newtheorem{proposition}[lemma]{Proposition}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We prove a sharp universal lower bound for the fundamental positive eigenvalue ratio $E_2(S)/E_1(S)$ of one-dimensional Lorentz-scalar confining Dirac operators $H_D(S) = -i\sigma_2 \partial_x + \sigma_1 S(x)$ over all even, non-constant, confining convex scalar potentials $S : \mathbb{R} \to [0, \infty)$ that are finite everywhere on $\mathbb{R}$ with $S(0) = 0$. Writing $H_D(S)$ in off-diagonal supersymmetric form with $A = \partial_x + S$ and $A^* = -\partial_x + S$, we prove without any smoothness or derivative-growth assumptions on $S$ that $H_D(S)$ has purely discrete symmetric spectrum $\pm E_k(S)$ with $0 < E_1(S) < E_2(S) < \cdots$, absence of a zero mode, and exact parity traces $g_1(0) = +f_1(0)$ and $g_2(0) = -f_2(0)$. Combining compact Gaussian-decay inverse kernels, $AA^*$ nodal reduction, exact spinor sign and Wronskian monotonicity analysis, a non-smooth Dirac dilation-virial identity, and the straight-line homotopy $U_t(x) = S(x) + t|x|$ ($t \ge 0$), we establish $E_2(S)/E_1(S) \ge C_{\mathrm{Dirac}} := E_2(|x|)/E_1(|x|) \approx 2.11722547195037358663$, with equality if and only if $S(x) = c|x|$ for some $c > 0$. Here $E_1(|x|)$ and $E_2(|x|)$ are the smallest positive roots of the parabolic-cylinder secular equations $D_{E^2/2}(0) = \pm \frac{E}{\sqrt{2}} D_{E^2/2 - 1}(0)$. Zero-libm C99 directed-rounding interval verification certifies the stated intervals for $E_1(|x|)$, $E_2(|x|)$, $C_{\mathrm{Dirac}}$, and strict separation $E_2(S)/E_1(S) > C_{\mathrm{Dirac}}$ on benchmark even convex scalar wells ($x^2$, $x^4$, $|x| + x^2$, and the flat-bottom corner well $(|x|-1)_+$), and a standalone sorry-free Lean 4.36.0 library formalizes the finite algebraic steps (spinor single-crossing from ordered ratios, virial-convexity from signed integral inputs, cone rigidity after virial integration, and rational interval-containment checks on the supplied receipt literals; the continuum operator, ODE, and Prüfer barrier steps are proved in prose).

**Keywords.** Dirac operator, Lorentz-scalar potential, convex confinement, eigenvalue ratio, parabolic cylinder function, dilation virial identity, Lean 4.

**MSC 2020.** 35P15 (primary); 34L15, 81Q10 (secondary).

*Version 1.0.1, 2026-12-30. DOI: [10.5281/zenodo.25798679](https://doi.org/10.5281/zenodo.25798679). Preprint. CC BY 4.0.*

# Introduction {#sec.intro}

Eigenvalue comparisons and universal spectral ratio bounds for Schrödinger operators with single-well or convex potentials form a classical pillar of spectral geometry, initiated by Ashbaugh and Benguria's fundamental gap bound [AB89] and Sturm-Liouville upper-ratio theory [AB93], and extended to additive gaps by Lavine [Lav94] and Andrews and Clutterbuck [AC11] and to ball-domain comparisons by Benguria and Linde [BL06]. For relativistic spin-1/2 particles, however, confinement cannot be achieved by a purely linear electrostatic vector potential because of Klein tunneling [Tha92]; instead, relativistic quark-bag and scalar-mass models couple the confining potential $S(x)$ through the Lorentz-scalar matrix $\sigma_1$ [Tha92; CKS95]. The resulting one-dimensional Lorentz-scalar Dirac operator
$$H_D(S) = -i\sigma_2 \partial_x + \sigma_1 S(x) = \begin{pmatrix} 0 & -\partial_x + S(x) \\ \partial_x + S(x) & 0 \end{pmatrix}$$
possesses a remarkable supersymmetric partner factorization into $A^* A$ and $AA^*$, yet its spectral ratio $E_2(S)/E_1(S)$ between the first excited positive level and the ground positive level behaves quite differently from nonrelativistic Schrödinger ratios. Whereas Schrödinger operators $-\partial_x^2 + V$ with linear cone $V(x) = c|x|$ satisfy $\lambda_2/\lambda_1 = |a_1|/|a_1'| \approx 2.2950$ via Airy zeros, the linear Lorentz-scalar Dirac cone $S(x) = c|x|$ was solved explicitly by Hiller [Hil02] (see also the companion notes by de Castro [dCas02] and Cavalcanti [Cav02]) in terms of parabolic cylinder functions $D_\nu$ and yields a strictly smaller universal ratio $C_{\mathrm{Dirac}} \approx 2.1172$. Comparison inequalities for Dirac eigenvalues under attractive decaying vector potentials [HZ15] or under spin and pseudospin symmetry $S = \pm V$ [HZ16] have been studied in $d$ dimensions, relativistic virial identities via coordinate variation are classical [Vir21], and approximation theory for confining Lorentz-scalar shell interactions continues to develop [Zre24; SL25], yet no sharp scale-invariant lower bound on $E_2(S)/E_1(S)$ over convex confining scalar potentials appears to be known.

In this paper, we prove that the linear cone $S(x) = c|x|$ ($c > 0$) uniquely minimizes $E_2(S)/E_1(S)$ across the entire class of even, finite, non-constant, confining convex scalar potentials $S : \mathbb{R} \to [0, \infty)$ with $S(0) = 0$. Crucially, our proof avoids both variational compactness selection over convex functions and any smoothness or derivative-growth assumptions on $S$: piecewise-linear corners such as $(|x|-1)_+$ and exponentially or superexponentially growing convex wells such as $\cosh(x) - 1$ (exponential) or $\exp(x^2) - 1$ (superexponential) are covered unconditionally. The core mechanism pairs the exact spinor reflection symmetry $g(x) = \epsilon f(-x)$ with the integral representation linking $g$ and $f$ to prove that $f_2$ vanishes strictly to the left of zero while $g_2$ crosses at a unique $b > 0$, forcing both component ratios $f_2/f_1$ and $g_2/g_1$ to increase strictly on $(b, \infty)$ and constraining the virial density difference $F(x) = 2 f_2 g_2 / E_2 - 2 f_1 g_1 / E_1$ to cross from negative to positive at most once on $(0, \infty)$. Feeding this single-crossing property into a non-smooth Dirac dilation-virial identity along the straight-line homotopy $U_t(x) = S(x) + t|x|$ ($t \ge 0$) drives $\frac{d}{dt}\ln(E_2(U_t)/E_1(U_t)) < 0$ for every non-cone and lands on $C_{\mathrm{Dirac}}$ under coordinate rescaling $x = y/\sqrt{t}$ as $t \to \infty$.

## Main theorems {#sec.theorems}

Throughout, an admissible scalar potential is a function $S : \mathbb{R} \to [0, \infty)$ that is even ($S(-x) = S(x)$), convex, finite everywhere on $\mathbb{R}$, non-constant, and satisfies $S(0) = 0$. By finiteness and convexity on $\mathbb{R}$, $S$ is locally Lipschitz everywhere (hence differentiable almost everywhere with nondecreasing one-sided derivatives $S'_-(x) \le S'_+(x)$), and choosing any $x_0 > 0$ with $S(x_0) > 0$ yields $S(x) \ge (S(x_0)/x_0)|x|$ for all $|x| \ge x_0$, so $\lim_{|x|\to\infty} S(x) = +\infty$ automatically. Let $\sigma_1 = \bigl(\begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix}\bigr)$ and $\sigma_2 = \bigl(\begin{smallmatrix} 0 & -i \\ i & 0 \end{smallmatrix}\bigr)$, so $-i\sigma_2 = \bigl(\begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix}\bigr)$, and define
$$\begin{aligned}
A &= \partial_x + S(x), \qquad A^* = -\partial_x + S(x), \\
H_D(S) &= -i\sigma_2 \partial_x + \sigma_1 S(x) = \begin{pmatrix} 0 & A^* \\ A & 0 \end{pmatrix}
\end{aligned}$$
acting on two-component spinors $\psi = \begin{pmatrix} g \\ f \end{pmatrix} \in D(A) \oplus D(A^*)$, where $D(A)$ and $D(A^*)$ are the maximal locally absolutely continuous $L^2$-graph domains specified in Section \ref{sec.compact}. The eigenvalue equation $H_D(S)\psi = E\psi$ reads
$$-f'(x) + S(x) f(x) = E g(x), \qquad g'(x) + S(x) g(x) = E f(x).$$

```{=latex}
\begin{theorem}[Sharp universal conical lower bound and rigidity for Lorentz-scalar Dirac confinement]\label{thm.main}
Let $S : \mathbb{R} \to [0, \infty)$ be even, convex, finite everywhere on $\mathbb{R}$, non-constant, and satisfy $S(0) = 0$. Then $H_D(S)$ is self-adjoint on $D(A) \oplus D(A^*)$ with purely discrete spectrum symmetric about zero, no zero mode, and simple positive eigenvalues $0 < E_1(S) < E_2(S) < \cdots$ satisfying the trace conditions $g_1(0) = +f_1(0)$ and $g_2(0) = -f_2(0)$. Moreover,
\[\frac{E_2(S)}{E_1(S)} \ge C_{\mathrm{Dirac}} := \frac{E_2(|x|)}{E_1(|x|)} \approx 2.11722547195037358663,\]
with equality if and only if $S(x) = c|x|$ for some $c > 0$. Here $E_1(|x|) \approx 0.83121514404103653187$ and $E_2(|x|) \approx 1.75986987563458133222$ are the smallest positive roots of the parabolic-cylinder secular equations
\[D_{E^2/2}(0) = \pm \frac{E}{\sqrt{2}} D_{E^2/2 - 1}(0)\]
for the positive ($+$) and negative ($-$) parity traces, respectively.
\end{theorem}
```

<!-- statement
id: thm-main
label: PROVED
certificate: [results/cert_dirac_cone.txt, results/cert_sabotage.txt]
-->

```{=latex}
\begin{theorem}[Certified conical constant and strict non-conical benchmarks]\label{thm.cert}
Authoritative zero-libm IEEE-754 binary64 outward-rounded C99 interval integration yields the verified enclosures (conservative 15-decimal outward displays of the exact binary64 hexadecimal intervals)
\[\begin{aligned}
E_1(|x|) &\in [0.831215144040925,\; 0.831215144041131], \\
E_2(|x|) &\in [1.759869875623553,\; 1.759869875639561], \\
C_{\mathrm{Dirac}} &\in [2.117225471936867,\; 2.117225471956648],
\end{aligned}\]
and certifies strict inequality separation $E_2(S)/E_1(S) > C_{\mathrm{Dirac}}$ on four representative even convex scalar wells: quadratic $S(x) = x^2$ (outward lower ratio bound $2.5687278153385$), quartic $S(x) = x^4$ ($2.8543066495448$), perturbed cone $S(x) = |x| + x^2$ ($2.3313520533173$), and the non-smooth flat-bottom well $S(x) = (|x|-1)_+$ ($2.8228817911558$). All enclosures pass byte-identical three-way parity across optimization levels and sanitizers under separate dual-compiler GCC runs and six paired sabotage checks.
\end{theorem}
```

<!-- statement
id: thm-cert
label: PROVED
certificate: [results/cert_dirac_cone.txt, results/cert_sabotage.txt]
-->

Figure \ref{fig.spinors} illustrates the exact spinor sign structure and unique virial density crossing $s > b > 0$ on the half-line $[0, \infty)$ for the perturbed cone $S(x) = 0.5|x| + x^2$.

![Spinor sign structure and single-crossing virial density difference for $S(x) = 0.5|x| + x^2$. Panel (a) plots the half-line normalized ground spinor $(f_1, g_1)$ (both strictly positive everywhere) and first excited spinor $(f_2, g_2)$, where $f_2 > 0$ throughout $[0, \infty)$ while $g_2$ starts at $g_2(0) = -f_2(0) < 0$ and crosses zero at a unique point $b > 0$. Panel (b) displays $F(x) = 2f_2 g_2/E_2 - 2f_1 g_1/E_1$, which remains strictly negative on $[0, b]$ and crosses from negative to positive at a unique point $s > b$.](figures/fig1_dirac_conical_and_spinors.pdf){#fig.spinors}

<!-- audio-description
Two-panel vector plot for S(x) = 0.5|x| + x^2 on [0, 2.6]. Panel (a) shows f_1(x) > 0 and g_1(x) > 0 everywhere, f_2(x) > 0 everywhere on [0, 2.6], and g_2(x) starting negative at g_2(0) = -f_2(0) and crossing zero at b near 0.35. Panel (b) shows F(x) = 2 f_2 g_2/E_2 - 2 f_1 g_1/E_1 negative on [0, b] (shaded blue) and crossing from negative to positive at a single point s near 0.80 (shaded vermilion above zero for x > s).
-->

The remaining sections develop the operator-theoretic foundations, prove the spinor monotonicity and dilation-virial homotopy estimates, and verify the certified numerical and formal-kernel bounds.

# Compact inverse, zero-mode absence, and spectral reduction {#sec.compact}

We establish the operator-theoretic foundations without assuming any $C^1$ smoothness or derivative-growth upper bound on $S$. Define the maximal locally absolutely continuous $L^2$-graph domains
$$\begin{aligned}
D(A) &:= \{g \in AC_{\mathrm{loc}}(\mathbb{R}) \cap L^2(\mathbb{R}) : g' + S g \in L^2(\mathbb{R})\}, \\
D(A^*) &:= \{f \in AC_{\mathrm{loc}}(\mathbb{R}) \cap L^2(\mathbb{R}) : -f' + S f \in L^2(\mathbb{R})\},
\end{aligned}$$
with $A g := g' + S g$ and $A^* f := -f' + S f$.

```{=latex}
\begin{lemma}[Self-adjointness, zero-mode exclusion, and Gaussian compact inverse]\label{lem.compact}
Let $S : \mathbb{R} \to [0, \infty)$ be convex, finite everywhere on $\mathbb{R}$, satisfy $S(0) = 0$, and be confining on both rays ($\lim_{x\to\pm\infty} S(x) = +\infty$; for instance $S$ even and non-constant). Then:
\begin{enumerate}[label=(\alph*)]
\item $A$ is closed and densely defined with adjoint $A^*$ on $D(A^*)$, and $H_D(S) = \bigl(\begin{smallmatrix} 0 & A^* \\ A & 0 \end{smallmatrix}\bigr)$ is self-adjoint on $D(A) \oplus D(A^*)$ with $C_c^\infty(\mathbb{R}) \oplus C_c^\infty(\mathbb{R})$ as a core.
\item Neither $A$ nor $A^*$ has a nontrivial kernel in $L^2(\mathbb{R})$; in particular $0 \notin \sigma_p(H_D(S))$.
\item The formal inverse operators
\[\begin{aligned}
(A^{-1} h)(x) &= \int_{-\infty}^x e^{-\int_y^x S(s)\,ds} h(y)\,dy, \\
((A^*)^{-1} h)(x) &= \int_x^{\infty} e^{-\int_x^y S(s)\,ds} h(y)\,dy
\end{aligned}\]
define bounded, compact operators on $L^2(\mathbb{R})$ (with $(A^*)^{-1} = (A^{-1})^*$) whose ranges coincide with $D(A)$ and $D(A^*)$, respectively. Consequently, $(A A^*)^{-1} = (A^*)^{-1} A^{-1}$ is compact, positive, and self-adjoint on $L^2(\mathbb{R})$, and $H_D(S)$ has purely discrete spectrum $\pm E_1(S), \pm E_2(S), \dots$ with $0 < E_1(S) \le E_2(S) \le \cdots \to +\infty$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-compact
label: PROVED
-->

*Proof of Lemma \ref{lem.compact}.* (a) Let $A_{\min} := (\partial_x + S)|_{C_c^\infty(\mathbb{R})}$. By definition of distributional derivatives, $f \in D(A_{\min}^*)$ if and only if there exists $h \in L^2(\mathbb{R})$ such that $\int_{\mathbb{R}} \overline{f}(\varphi' + S\varphi)\,dx = \int_{\mathbb{R}} \overline{h}\varphi\,dx$ for all $\varphi \in C_c^\infty(\mathbb{R})$. Since $S \in L_{\mathrm{loc}}^\infty(\mathbb{R})$ and $f \in L^2(\mathbb{R})$, $S f - h \in L_{\mathrm{loc}}^1(\mathbb{R})$, so $f \in AC_{\mathrm{loc}}(\mathbb{R})$ and $-f' + Sf = h \in L^2(\mathbb{R})$, proving $A_{\min}^* = A^*$ (and symmetrically $(A_{\min}^*)^* = A$ by applying the same argument in both directions, giving closedness of $A$ and $A^*$). To verify directly that $C_c^\infty(\mathbb{R})$ is a core for $A$, let $g \in D(A)$ and choose $\chi \in C_c^\infty(\mathbb{R})$ with $\chi \equiv 1$ on $[-1, 1]$; setting $\chi_R(x) = \chi(x/R)$ gives $(\chi_R g)' + S(\chi_R g) = \chi_R(g' + S g) + R^{-1}\chi'(x/R) g \to g' + S g$ in $L^2(\mathbb{R})$ as $R \to \infty$. For fixed $R$, $S(\chi_R g) \in L^2(\mathbb{R})$ and $S \in L^\infty_{\mathrm{loc}}$ imply $\chi_R g \in H^1(\mathbb{R})$, so mollifying on an enlarged compact neighborhood by a smooth kernel $\rho_\varepsilon$ gives $\rho_\varepsilon * (\chi_R g) \to \chi_R g$ in $H^1(\mathbb{R})$ and $S(\rho_\varepsilon * (\chi_R g)) \to S \chi_R g$ in $L^2(\mathbb{R})$. The same argument shows $C_c^\infty(\mathbb{R})$ is a core for $A^*$. Hence $H_D(S) = \bigl(\begin{smallmatrix} 0 & A^* \\ A & 0 \end{smallmatrix}\bigr)$ is self-adjoint on $D(A) \oplus D(A^*)$ [Tha92].

(b) Any $g \in \ker(A)$ solves $g' + S g = 0$ a.e., so $g(x) = g(0) \exp(-\int_0^x S(s)\,ds)$. Because $S \ge 0$, for $x \le 0$ we have $-\int_0^x S(s)\,ds = \int_x^0 S(s)\,ds \ge 0$, so $|g(x)| \ge |g(0)|$ on $(-\infty, 0]$. Thus $g \in L^2(\mathbb{R})$ forces $g(0) = 0$, giving $\ker(A) = \{0\}$. Likewise any $f \in \ker(A^*)$ has $f(x) = f(0)\exp(+\int_0^x S(s)\,ds)$, which satisfies $|f(x)| \ge |f(0)|$ on $[0, \infty)$ and forces $f(0) = 0$, giving $\ker(A^*) = \{0\}$.

(c) Note that two-ray confinement is essential here: for the one-sided convex ramp $S(x) = \max(x, 0)$, taking a unit smooth bump $\phi \in C_c^\infty((-2, -1))$ and dilating $u_L(x) := L^{-1/2}\phi(x/L)$ gives $\|u_L\|_2 = 1$ and $\|A u_L\|_2 = \|\phi'\|_2/L \to 0$ as $L \to \infty$ (with graph norm tending to $1$), so the spinors $(u_L, 0)$ converge weakly to zero with Dirac residuals $\|H_D(S)(u_L, 0)\|_2 = \|A u_L\|_2 \to 0$, placing $0 \in \sigma_{\mathrm{ess}}(H_D(S))$ and making $A^{-1}$ unbounded. Under two-ray confinement, convexity with $S(0) = 0$ yields $c > 0$ and $X_0 > 0$ such that $S(s) \ge c|s|\mathbf{1}_{|s|\ge X_0}$ everywhere on $\mathbb{R}$. For any $y < x$, centering $[y, x]$ shows $\int_y^x |s|\,ds \ge \frac{1}{4}(x - y)^2$ (equality when $y = -x$), while the omitted region $[-X_0, X_0]$ contributes $\int_{-X_0}^{X_0} c|s|\,ds = c X_0^2$. Hence
$$\int_y^x S(s)\,ds \ge \int_y^x c|s|\mathbf{1}_{|s|\ge X_0}\,ds \ge \frac{c}{4}(x - y)^2 - c X_0^2.$$
Thus the Volterra kernel $K(x, y) := \mathbf{1}_{y < x} \exp(-\int_y^x S(s)\,ds)$ satisfies $K(x, y) \le e^{c X_0^2} e^{-c(x-y)^2/4}$ everywhere, so $\sup_x \int_{\mathbb{R}} K(x,y)\,dy < \infty$ and $\sup_y \int_{\mathbb{R}} K(x,y)\,dx < \infty$, making $T h(x) := \int_{-\infty}^x e^{-\int_y^x S} h(y)\,dy$ bounded on $L^2(\mathbb{R})$ by Schur's test. For $h \in C_c^\infty(\mathbb{R})$, $T h$ is locally AC, decays rapidly at $\pm\infty$, and satisfies $(T h)' + S (T h) = h$, so $A(Th) = h$; by closedness of $A$ and injectivity $\ker(A) = \{0\}$, $T = A^{-1}$ on $L^2(\mathbb{R})$ and $T^* = (A^*)^{-1}$ (note $T$ itself is Volterra and not self-adjoint). To prove compactness of $T$: on any bounded square $[-M, M]^2$, $K \in L^2([-M, M]^2)$ defines a Hilbert-Schmidt operator. Outside $[-M, M]^2$, the Schur row and column integrals split into two pieces: separations $x - y > L$ contribute at most $e^{c X_0^2}\int_L^\infty e^{-c u^2/4}\,du \to 0$ as $L \to \infty$, while bounded separations $0 < x - y \le L$ with $\max(|x|, |y|) > M$ lie in $\{|s| \ge M - L\}$ where $\mu_M := \inf_{|s|\ge M-L} S(s) \to +\infty$ as $M \to \infty$, so $K(x,y) \le e^{-\mu_M (x-y)}$ has Schur integral at most $\mu_M^{-1} \to 0$ (even for superexponential growth of $S$). Thus $T$ is the operator-norm limit of Hilbert-Schmidt truncations and is compact. Hence $(AA^*)^{-1} = (A^*)^{-1} A^{-1} = T^* T$ is compact, positive, and self-adjoint on $L^2(\mathbb{R})$, and unitary conjugation $\mathrm{diag}(1, -1) H_D(S) \mathrm{diag}(1, -1) = -H_D(S)$ gives the symmetric discrete spectrum $\pm E_k(S)$ with $E_k(S)^2$ equal to the eigenvalues of $A A^*$. $\square$

```{=latex}
\begin{lemma}[$AA^*$ nodal reduction and spectral simplicity]\label{lem.nodal}
Under the hypotheses of Lemma \ref{lem.compact}, every eigenvalue $E_k(S)^2$ of $A A^*$ is simple, so $0 < E_1(S) < E_2(S) < \cdots$, and the $k$-th eigenfunction $f_k \in D(A A^*)$ has exactly $k - 1$ simple zeros on $\mathbb{R}$.
\end{lemma}
```

<!-- statement
id: lem-nodal
label: PROVED
-->

*Proof of Lemma \ref{lem.nodal}.* An element $f \in D(A^*)$ lies in $D(AA^*)$ with $AA^* f = E^2 f$ if and only if $q(f, \varphi) := \langle A^* f, A^* \varphi \rangle = E^2 \langle f, \varphi \rangle$ for all $\varphi \in D(A^*)$. On $C_c^\infty(\mathbb{R})$ (which is a core for $A^*$ by Lemma \ref{lem.compact}(a)), expanding $\|-\varphi' + S\varphi\|^2$ and integrating $-2\mathrm{Re}(\overline{\varphi'}\varphi) S$ by parts against the locally Lipschitz function $S$ gives the local representation
$$q(\varphi) = \int_{\mathbb{R}} \bigl(|\varphi'(x)|^2 + \bigl(S(x)^2 + S'(x)\bigr)|\varphi(x)|^2\bigr)\,dx \qquad (\varphi \in C_c^\infty(\mathbb{R})),$$
where $S' \in L_{\mathrm{loc}}^\infty(\mathbb{R})$ is defined a.e. (note that $S'$ can be arbitrarily negative on $(-\infty, 0)$, so separate global integrability of $|\varphi'|^2$ and $(S^2 + S')|\varphi|^2$ is neither assumed nor needed). Since $H_D(S)$ has no zero mode, $E_k(S)^2 > 0$. Any solution of $A A^* f = E^2 f$ has $f \in AC_{\mathrm{loc}}(\mathbb{R})$ and $g := E^{-1} A^* f \in AC_{\mathrm{loc}}(\mathbb{R})$, so $f' = S f - E g$ is continuous and $f \in C^1(\mathbb{R})$; in particular, zeros of $f$ are simple because $f(x_0) = f'(x_0) = 0$ implies $g(x_0) = 0$ and hence $f \equiv g \equiv 0$ by first-order ODE uniqueness.

To prove simplicity of every eigenvalue $E > 0$ directly without an unproved limit-point assertion, let $(g_a, f_a)$ and $(g_b, f_b)$ be two $L^2(\mathbb{R}; \mathbb{C}^2)$ eigenspinors at the same $E > 0$. Because $H_D(S)\psi = E\psi$ is a trace-zero first-order system ($f' = S f - E g$, $g' = E f - S g$), their spinor determinant $W := f_a g_b - g_a f_b$ has derivative $W' = 0$ everywhere, so $W$ is constant. By Cauchy-Schwarz, $W \in L^1(\mathbb{R})$, forcing $W \equiv 0$, so $(g_a, f_a)$ and $(g_b, f_b)$ are linearly dependent.

For the node count, exhaust $\mathbb{R}$ by Dirichlet intervals $[-L, L]$ using the $C_c^\infty(\mathbb{R})$ core of $q$. Extending any normalized real-valued Dirichlet eigenfunction $u_{k,L} \in H_0^1((-L, L))$ by zero to $\mathbb{R}$ places $u_{k,L} \in D(A^*)$ with $q(u_{k,L}) = \lambda_{k,L} \|u_{k,L}\|^2$, so min-max gives decreasing convergence $\lambda_{k,L} \downarrow E_k(S)^2$ as $L \to \infty$. For fixed $k$, fix a uniform bound $B \ge \lambda_{k,L_0}$; because $\{u_{k,L}\}$ is bounded in the $D(A^*)$ form norm and $u = (A^*)^{-1}(A^* u)$ with $(A^*)^{-1}$ compact, every sequence $L_n \to \infty$ admits a subsequence (still denoted $u_{k,L}$) converging weakly in the $D(A^*)$ form norm and strongly in $L^2(\mathbb{R})$ to a unit eigenfunction solving the whole-line equation (verified by testing locally against $C_c^\infty(\mathbb{R})$ and passing to the $D(A^*)$ core limit), which by simplicity and real normalization is $\pm f_k$ (or $e^{i\alpha} f_k$ in general; align the sign along the subsequence so $u_{k,L} \to f_k$). On every compact interval, $u_{k,L}'' = (S^2 + S' - \lambda_{k,L}) u_{k,L}$ in the weak sense (with $S, S' \in L^\infty_{\mathrm{loc}}(\mathbb{R})$) gives uniform local $H^2$ bounds, and hence local $C^1$ convergence along a further subsequence. Choose $M_0 > 0$ such that $S(x) > \sqrt{B}$ for all $|x| \ge M_0$, and enlarge slightly to $M := M_0 + 1$. On either tail $\{|x| \ge M_0\}$, between any two zeros of $u_{k,L}$ (including the Dirichlet endpoint $\pm L$), integrating by parts on that nodal subinterval $I$ gives $\|A^* u_{k,L}\|_{L^2(I)}^2 = \lambda_{k,L}\|u_{k,L}\|_{L^2(I)}^2 \le B \|u_{k,L}\|_{L^2(I)}^2$, whereas
$$\mathrm{Re}\langle u_{k,L}, A^* u_{k,L}\rangle_{L^2(I)} = \int_I S(x)|u_{k,L}(x)|^2\,dx > \sqrt{B}\,\|u_{k,L}\|_{L^2(I)}^2,$$
contradicting Cauchy-Schwarz ($\|u_{k,L}\| \|A^* u_{k,L}\| \le \sqrt{B}\|u_{k,L}\|^2$). Hence all interior zeros of $u_{k,L}$ lie in $(-M_0, M_0) \subset (-M, M)$, and likewise the same tail argument on $(x_*, \infty)$ or $(-\infty, x_*)$ shows $f_k$ has no zeros in $\{|x| \ge M_0\}$, so all zeros of $f_k$ lie strictly inside $(-M, M)$ with no endpoint ambiguity at $\pm M$. Since $u_{k,L}$ has exactly $k - 1$ simple interior zeros by regular finite-interval Sturm-Liouville oscillation on $[-L, L]$, and on $[-M, M]$ we have $u_{k,L} \to f_k$ in $C^1([-M, M])$, in disjoint open neighborhoods of the simple zeros of $f_k$ inside $(-M, M)$ the derivative $f_k'$ stays bounded away from zero (forcing a unique zero of $u_{k,L}$ in each neighborhood for large $L$) while on the compact remainder of $[-M, M]$ outside those neighborhoods $|f_k|$ stays bounded away from zero (forbidding extraneous zeros). Thus exactly $k - 1$ simple zeros survive on $f_k$. $\square$

# Spinor signs, Wronskian monotonicity, and single crossing {#sec.crossing}

Now impose evenness $S(-x) = S(x)$. We determine the exact signs of the lowest two spinors $(g_1, f_1)$ and $(g_2, f_2)$, their boundary traces at $x = 0$, and the single-crossing structure of their virial density difference on $(0, \infty)$.

```{=latex}
\begin{lemma}[Reflection symmetry, integral representation, and spinor signs]\label{lem.signs}
Assume $S : \mathbb{R} \to [0, \infty)$ is even, convex, finite everywhere on $\mathbb{R}$, non-constant, and $S(0) = 0$. For each $k \ge 1$, the eigenpair $(g_k, f_k)$ normalized with $\int_0^\infty (f_k^2 + g_k^2)\,dx = 1$ (real-valued) satisfies:
\begin{enumerate}[label=(\alph*)]
\item \textbf{Reflection pairing:} $g_k(x) = \epsilon_k f_k(-x)$ for some $\epsilon_k \in \{+1, -1\}$, and
\[\begin{aligned}
g_k(x) &= E_k \int_{-\infty}^x e^{-\int_y^x S(s)\,ds} f_k(y)\,dy, \\
f_k(x) &= E_k \int_x^\infty e^{-\int_x^y S(s)\,ds} g_k(y)\,dy.
\end{aligned}\]
\item \textbf{Ground state ($k = 1$):} Choosing $f_1(0) > 0$, both $f_1(x) > 0$ and $g_1(x) > 0$ for all $x \in \mathbb{R}$, with $\epsilon_1 = +1$ and $g_1(0) = +f_1(0)$.
\item \textbf{First excited state ($k = 2$):} Choosing $f_2(x) > 0$ on its right tail, the unique zero $x_0$ of $f_2$ lies strictly in $(-\infty, 0)$. Hence $f_2(x) > 0$ on $[0, \infty)$, $\epsilon_2 = -1$ with $g_2(0) = -f_2(0) < 0$, and $g_2$ vanishes at the unique reflected point $b := -x_0 > 0$, being strictly negative on $[0, b)$ and strictly positive on $(b, \infty)$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-signs
label: PROVED
-->

*Proof of Lemma \ref{lem.signs}.* (a) Because $E_k^2$ is simple (Lemma \ref{lem.nodal}) and $S$ is real-valued, we choose $f_k$ real-valued, so $g_k = E_k^{-1}(-f_k' + S f_k)$ is real-valued as well. Define $\tilde{f}(x) := g_k(-x)$ and $\tilde{g}(x) := f_k(-x)$. Since $S(-x) = S(x)$, we have $-\tilde{f}'(x) + S(x)\tilde{f}(x) = g_k'(-x) + S(-x)g_k(-x) = E_k f_k(-x) = E_k \tilde{g}(x)$ and $\tilde{g}'(x) + S(x)\tilde{g}(x) = -f_k'(-x) + S(-x)f_k(-x) = E_k g_k(-x) = E_k \tilde{f}(x)$. By simplicity of $E_k$, $(\tilde{g}, \tilde{f}) = \epsilon_k (g_k, f_k)$ for some $\epsilon_k \in \mathbb{R}$, and applying the involution twice gives $\epsilon_k^2 = 1$, hence $\epsilon_k \in \{+1, -1\}$ and $g_k(x) = \epsilon_k f_k(-x)$. In particular, $\int_{\mathbb{R}} f_k^2 = \int_{\mathbb{R}} g_k^2 = \frac{1}{2}\int_{\mathbb{R}} (f_k^2 + g_k^2) = \int_0^\infty (f_k^2 + g_k^2) = 1$, so half-line unit norm in $L^2((0, \infty); \mathbb{R}^2)$ is equivalent to unit $L^2(\mathbb{R})$ norm of each component. The integral formulas are simply the bounded inverse identities $g_k = E_k A^{-1} f_k$ and $f_k = E_k (A^*)^{-1} g_k$ from Lemma \ref{lem.compact}(c).

(b) By Lemma \ref{lem.nodal}, $f_1$ has zero nodes on $\mathbb{R}$; normalizing $f_1(0) > 0$ gives $f_1(x) > 0$ everywhere on $\mathbb{R}$. Since $E_1 > 0$ and the kernel $e^{-\int_y^x S}$ is strictly positive, the integral formula for $g_1$ immediately gives $g_1(x) > 0$ for all $x \in \mathbb{R}$. Comparing signs at $x = 0$ forces $\epsilon_1 = +1$, so $g_1(0) = +f_1(0)$.

(c) By Lemma \ref{lem.nodal}, $f_2$ has a unique simple zero $x_0 \in \mathbb{R}$. Choose the sign of $f_2$ so that $f_2(x) > 0$ for all $x > x_0$ and $f_2(x) < 0$ for all $x < x_0$. By the integral representation $g_2(x) = E_2 \int_{-\infty}^x e^{-\int_y^x S(s)\,ds} f_2(y)\,dy$, every $x \le x_0$ integrates exclusively negative values $f_2(y) < 0$ on $(-\infty, x)$, so $g_2(x) < 0$ for all $x \le x_0$. On the other hand, by reflection $g_2(x) = \epsilon_2 f_2(-x)$, the unique zero of $g_2$ occurs at $-x_0$. Since $g_2 < 0$ on $(-\infty, x_0]$, we must have $-x_0 > x_0$, which forces $x_0 < 0$ strictly. Setting $b := -x_0 > 0$, we obtain $f_2(x) > 0$ on $[0, \infty)$, $g_2(x) \ne 0$ on $[0, b)$, and since $f_2(0) > 0$ while $g_2(0) < 0$ (as $0 < b$ and $g_2$ has no zero in $(-\infty, b)$), we have $\epsilon_2 = -1$ and $g_2(0) = -f_2(0) < 0$. Finally, $g_2(x) = -f_2(-x) > 0$ for all $x > b$ because $-x < x_0$. $\square$

```{=latex}
\begin{lemma}[Wronskian monotonicity and single crossing on $(0, \infty)$]\label{lem.crossing}
Let $(g_1, f_1)$ and $(g_2, f_2)$ be the spinors of Lemma \ref{lem.signs}, and define the normalized virial density difference on $[0, \infty)$ by
\[F(x) := \frac{2 f_2(x) g_2(x)}{E_2} - \frac{2 f_1(x) g_1(x)}{E_1}.\]
Then:
\begin{enumerate}[label=(\alph*)]
\item On $(b, \infty)$, both component ratios $R_f(x) := f_2(x)/f_1(x)$ and $R_g(x) := g_2(x)/g_1(x)$ are strictly positive and strictly increasing ($R_f'(x) > 0$ and $R_g'(x) > 0$).
\item $F(x) < 0$ strictly for all $x \in [0, b]$, and $F$ changes sign from negative to positive at most once on $(b, \infty)$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-crossing
label: PROVED
-->

*Proof of Lemma \ref{lem.crossing}.* (a) Define the Wronskians $W_f(x) := f_1(x) f_2'(x) - f_1'(x) f_2(x)$ and $W_g(x) := g_1(x) g_2'(x) - g_1'(x) g_2(x)$. Substituting the first-order system $f_k' = S f_k - E_k g_k$ and $g_k' = E_k f_k - S g_k$ cancels $S(x)$ identically:
$$W_f(x) = E_1 f_2(x) g_1(x) - E_2 f_1(x) g_2(x), \qquad W_g(x) = E_2 g_1(x) f_2(x) - E_1 g_2(x) f_1(x).$$
Notice that $W_f$ and $W_g$ are continuous and $L^1(\mathbb{R})$-integrable because $f_k, g_k \in L^2(\mathbb{R})$. Differentiating a.e. using $f_k'' = (S^2 + S' - E_k^2) f_k$ and $g_k'' = (S^2 - S' - E_k^2) g_k$ (or directly differentiating the first-order expressions $W_f = E_1 f_2 g_1 - E_2 f_1 g_2$ and $W_g = E_2 g_1 f_2 - E_1 g_2 f_1$, which completely avoids second derivatives of $S$!) yields
$$\begin{aligned}
W_f'(x) &= E_1(f_2' g_1 + f_2 g_1') - E_2(f_1' g_2 + f_1 g_2') = -(E_2^2 - E_1^2) f_1(x) f_2(x), \\
W_g'(x) &= E_2(g_1' f_2 + g_1 f_2') - E_1(g_2' f_1 + g_2 f_1') = -(E_2^2 - E_1^2) g_1(x) g_2(x).
\end{aligned}$$
In both identities, $S$ cancels identically without differentiating $S$ at corners! Since $W_f, W_f' \in L^1(\mathbb{R})$ and $W_g, W_g' \in L^1(\mathbb{R})$, both $\lim_{x\to\infty} W_f(x) = 0$ and $\lim_{x\to\infty} W_g(x) = 0$. On $[0, \infty)$, $f_1 > 0$ and $f_2 > 0$, so $W_f'(x) < 0$ everywhere on $[0, \infty)$, which forces $W_f(x) = \int_x^\infty (E_2^2 - E_1^2) f_1(y) f_2(y)\,dy > 0$ for all $x \ge 0$. On $(b, \infty)$, $g_1 > 0$ and $g_2 > 0$, so $W_g'(x) < 0$ on $(b, \infty)$, forcing $W_g(x) = \int_x^\infty (E_2^2 - E_1^2) g_1(y) g_2(y)\,dy > 0$ for all $x \ge b$. Therefore
$$R_f'(x) = \frac{W_f(x)}{f_1(x)^2} > 0 \quad (x \ge 0), \qquad R_g'(x) = \frac{W_g(x)}{g_1(x)^2} > 0 \quad (x > b).$$

(b) On $[0, b]$, Lemma \ref{lem.signs} gives $f_1, g_1, f_2 > 0$ and $g_2 \le 0$, so $2 f_2 g_2 / E_2 \le 0 < 2 f_1 g_1 / E_1$, hence $F(x) < 0$ strictly throughout $[0, b]$. On $(b, \infty)$, factor
$$F(x) = \frac{2 f_1(x) g_1(x)}{E_2} \left(\frac{f_2(x)}{f_1(x)} \cdot \frac{g_2(x)}{g_1(x)} - \frac{E_2}{E_1}\right).$$
The prefactor $2 f_1 g_1 / E_2$ is strictly positive on $(b, \infty)$, and by part (a) both positive factors $R_f(x)$ and $R_g(x)$ are strictly increasing on $(b, \infty)$, so their product $R_f(x) R_g(x)$ is strictly increasing on $(b, \infty)$. Consequently $F(x)$ can vanish at most once on $(b, \infty)$, and any zero must cross strictly from negative to positive. $\square$

# Dilation virial identity, homotopy, and cone rigidity {#sec.homotopy}

To compare an arbitrary admissible convex scalar potential $S$ with the linear cone without variational selection, introduce the one-parameter homotopy
$$U_t(x) := S(x) + t |x|, \qquad t \ge 0.$$
For every $t \ge 0$, $U_t$ is even, convex, finite everywhere on $\mathbb{R}$, non-constant, and satisfies $U_t(0) = 0$. Denote its first two positive eigenvalues and normalized spinors by $E_{1,t} < E_{2,t}$ and $(g_{k,t}, f_{k,t})$ ($k = 1, 2$), and write $F_t(x) := 2 f_{2,t}(x) g_{2,t}(x)/E_{2,t} - 2 f_{1,t}(x) g_{1,t}(x)/E_{1,t}$.

```{=latex}
\begin{lemma}[Exponential tail decay and non-smooth Dirac dilation virial identity]\label{lem.virial}
For every $t \ge 0$ and $k \in \{1, 2\}$, let $(g, f) = (g_{k,t}, f_{k,t})$, $E = E_{k,t}$, and $U = U_t$. Then:
\begin{enumerate}[label=(\alph*)]
\item On the eventual positive tail $\{x \ge R_0 : U(x) \ge 2E\}$, we have $g(x)^2 - f(x)^2 > 0$, $(g^2 - f^2)'(x) \le -U(x)(f(x)^2 + g(x)^2) < 0$, and $f(x)^2 + g(x)^2 \le 2 g(R_0)^2 e^{-V(x)}$ where $V(x) := \int_{R_0}^x U(s)\,ds$. Consequently, $x^m (f^2 + g^2)$ and $x^m U (f^2 + g^2)$ are integrable on $(0, \infty)$ for every $m \ge 0$.
\item Defining $P(x) := E(f(x)^2 + g(x)^2) - 2 U(x) f(x) g(x)$, we have $P'(x) = -2 U'(x) f(x) g(x)$ a.e. on $(0, \infty)$, and integrating $(x P)'$ along a sequence $x_n \to \infty$ with $x_n P(x_n) \to 0$ yields the exact Dirac dilation virial identity
\[\int_0^\infty \bigl(U(x) + x U'(x)\bigr)\, 2 f(x) g(x)\,dx = E.\]
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-virial
label: PROVED
-->

*Proof of Lemma \ref{lem.virial}.* (a) Choose $R_0 > b_{k,t}$ (with $b_{1,t} := 0$) sufficiently large that $U(x) \ge 2E$ for all $x \ge R_0$. On $[R_0, \infty)$, both $f(x) > 0$ and $g(x) > 0$ by Lemma \ref{lem.signs}. Computing $(g^2 - f^2)'$ from $f' = U f - E g$ and $g' = E f - U g$ gives
$$(g^2 - f^2)' = 2 g (E f - U g) - 2 f (U f - E g) = 4 E f g - 2 U (f^2 + g^2).$$
Since $4 E f g \le 2 E (f^2 + g^2) \le U(x) (f^2 + g^2)$ for $x \ge R_0$, it follows that
$$(g^2 - f^2)'(x) \le -U(x)\bigl(f(x)^2 + g(x)^2\bigr) < 0 \qquad (x \ge R_0).$$
Because $g^2 - f^2 \in L^1((0, \infty))$ and $(g^2 - f^2)' < 0$ on $[R_0, \infty)$, the function $g^2 - f^2$ is strictly decreasing on $[R_0, \infty)$ and tends to $0$ as $x \to \infty$, which forces $g(x)^2 - f(x)^2 > 0$, hence $0 < f(x) < g(x)$, for all $x \ge R_0$. Consequently, on $[R_0, \infty)$ we have $g'(x) = E f(x) - U(x) g(x) < (E - U(x)) g(x) \le -\frac{1}{2} U(x) g(x)$ since $U(x) \ge 2E$. Setting $V(x) := \int_{R_0}^x U(s)\,ds$ and integrating gives $g(x) \le g(R_0) e^{-V(x)/2}$, so $f(x)^2 + g(x)^2 \le 2 g(R_0)^2 e^{-V(x)}$. Because $U(s) \ge c s$ for large $s$, $e^{-V(x)}$ decays at least as fast as a Gaussian $e^{-c x^2/2}$ as $x \to \infty$, controlling $x^m(f^2 + g^2)$ for every $m \ge 0$. Note that $U(f^2 + g^2)$ need not decay pointwise (if $U'$ jumps rapidly along a fast-slope convex sequence); instead, integrating $x^m U(x) e^{-V(x)} = -x^m (e^{-V(x)})'$ by parts on $[R_0, L]$ yields
$$\int_{R_0}^L x^m U(x) e^{-V(x)}\,dx = R_0^m - L^m e^{-V(L)} + m \int_{R_0}^L x^{m-1} e^{-V(x)}\,dx,$$
which converges as $L \to \infty$ by Gaussian decay of $e^{-V(x)}$ and controls $\int_0^\infty x^m U(f^2 + g^2)\,dx$ for every $m \ge 0$.

(b) Because $U$ is locally Lipschitz on $[0, \infty)$ and $f, g \in C^1([0, \infty))$, $P = E(f^2 + g^2) - 2 U fg$ is locally Lipschitz on $[0, \infty)$ with weak derivative
$$P'(x) = 2 E (f f' + g g') - 2 U' f g - 2 U (f' g + f g') = -2 U'(x) f(x) g(x)$$
a.e. on $(0, \infty)$ (the $E$-terms and $U$-terms cancel identically; formally checked in Lean 4 in ConeAlgebra.lean). By part (a), $|P(x)| \le E(f^2+g^2) + U(f^2+g^2)$ is integrable against $(1 + x)$ on $(0, \infty)$, so there exists an increasing sequence $x_n \to \infty$ with $x_n P(x_n) \to 0$. Moreover $0 \cdot P(0) = 0$. Since $U' \ge 0$ a.e. and $f(x) g(x) > 0$ on $(b, \infty)$, the integrand $x U'(x) f(x) g(x)$ is nonnegative a.e. on $(b, \infty)$ and bounded on $[0, b]$ (as $U' \in L^\infty([0, b])$). Integrating $(x P)' = P + x P' = E(f^2 + g^2) - (U + x U') 2 f g$ over $[0, x_n]$ and sending $n \to \infty$ via monotone convergence on $(b, \infty)$ gives $\int_0^\infty (U + x U') 2 f g\,dx = E \int_0^\infty (f^2 + g^2)\,dx = E$ (generalizing classical relativistic virial identities [Vir21] to non-smooth locally AC spinors). $\square$

```{=latex}
\begin{lemma}[Homotopy differentiability, Feynman-Hellmann sign, and cone characterization]\label{lem.homotopy}
Along $U_t(x) = S(x) + t|x|$ ($t \ge 0$):
\begin{enumerate}[label=(\alph*)]
\item For each $k \in \{1, 2\}$, $E_{k,t}$ is continuous at $t = 0^+$ and continuously differentiable on $(0, \infty)$ with derivative
\[\begin{aligned}
\frac{d E_{k,t}}{dt} &= \int_0^\infty 2 x f_{k,t}(x) g_{k,t}(x)\,dx, \\
\frac{d}{dt} \ln\frac{E_{2,t}}{E_{1,t}} &= \int_0^\infty x F_t(x)\,dx.
\end{aligned}\]
\item For every $t > 0$, $\int_0^\infty x F_t(x)\,dx \le 0$, with strict inequality $< 0$ unless $H_t(x) := U_t(x)/x + U_t'(x)$ is constant a.e. on $(0, \infty)$, which holds if and only if $S(x) = c|x|$ for some $c > 0$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-homotopy
label: PROVED
-->

*Proof of Lemma \ref{lem.homotopy}.* (a) Write $A_t = \partial_x + U_t$ and $T_t := A_t^{-1}$ with kernel $K_t(x,y) = \mathbf{1}_{y<x} e^{-\Phi_t(x,y)}$, where $\Phi_t(x,y) := \int_y^x U_t(s)\,ds$. For $t_0 \ge 0$ and $\delta > 0$, $U_t(s) \ge c|s|\mathbf{1}_{|s|\ge X_0}$ uniformly for $t \ge 0$ yields uniform Gaussian tails $K_t(x,y) \le e^{c X_0^2} e^{-c(x-y)^2/4}$; on any bounded square $[-M, M]^2$, $|K_{t_0+\delta} - K_{t_0}| \to 0$ in $L^2([-M,M]^2)$ as $\delta \to 0^+$, while outside $[-M, M]^2$ the uniform Schur bounds vanish as $M \to \infty$ (Lemma \ref{lem.compact}(c)). Hence $\|T_t - T_0\|_{\mathcal{B}(L^2)} \to 0$ as $t \to 0^+$, forcing $E_{k,t} \to E_{k,0}$ by continuity of simple isolated eigenvalues of $T_t^* T_t = (A_t A_t^*)^{-1}$ [Kat95].

For $t_0 > 0$, avoiding differentiation on unproved common domains of unbounded operators, note first that $|x| \le C(1 + S(x))$ and $U_t(x) K_t(x,y) = -\partial_x K_t(x,y)$ for $x > y$, so $\int_y^\infty U_t(x) K_t(x,y)\,dx = 1$ bounds column integrals of $|x| K_t$, while for rows at large $|x|$ splitting at separation $x - y \le |x|/2$ (where $U_t \ge c|x|/2$ giving row integral $\le 2/c$) and $x - y > |x|/2$ (bounded by the Gaussian kernel $e^{-t(x-y)^2/4}$) shows $|x| T_t$ is bounded on $L^2(\mathbb{R})$. Setting $J(x,y) := \int_y^x |s|\,ds \ge \frac{1}{4}(x-y)^2$, the first two kernel derivatives in $t$ near $t_0 > 0$ are bounded in modulus by $C(t_0) e^{-t_0 J(x,y)/4} \le C(t_0) e^{-t_0(x-y)^2/16}$, so Schur's test and Taylor's formula give operator-norm $C^1$ differentiability of $t \mapsto T_t$ on $(0, \infty)$, and Fubini's theorem on the integral kernels yields $T_t' = -T_t |x| T_t$.

Now let $f := f_{k,t}$ and $g := g_{k,t}$ with half-line normalization $\int_0^\infty (f^2 + g^2)\,dx = 1$, so $\|f\|_{L^2(\mathbb{R})} = \|g\|_{L^2(\mathbb{R})} = 1$ (Lemma \ref{lem.signs}(a)), $T_t f = E_{k,t}^{-1} g$, and $T_t^* g = E_{k,t}^{-1} f$. Because $E_{k,t}^{-2}$ is a simple isolated eigenvalue of the compact self-adjoint operator $T_t^* T_t$ [Kat95], differentiating $E_{k,t}^{-2} = \langle f, T_t^* T_t f\rangle_{\mathbb{R}}$ yields
$$-\frac{2 E_{k,t}'}{E_{k,t}^3} = 2\mathrm{Re}\langle T_t f, T_t' f\rangle_{\mathbb{R}} = -2\mathrm{Re}\langle T_t f, T_t |x| T_t f\rangle_{\mathbb{R}} = -2\langle T_t^* T_t f, |x| T_t f\rangle_{\mathbb{R}} = -\frac{2}{E_{k,t}^3} \langle f, |x| g\rangle_{\mathbb{R}}.$$
Using $f(-x) g(-x) = \epsilon_k^2 g(x) f(x) = f(x) g(x)$, we obtain $\frac{d E_{k,t}}{dt} = \langle f, |x| g\rangle_{\mathbb{R}} = \int_0^\infty 2 x f_{k,t}(x) g_{k,t}(x)\,dx$. Dividing by $E_{k,t}$ and subtracting $k = 1$ from $k = 2$ gives $\frac{d}{dt} \ln(E_{2,t}/E_{1,t}) = \int_0^\infty x F_t(x)\,dx$.

(b) Fix $t > 0$. Dividing the virial identity of Lemma \ref{lem.virial}(b) by $E_{k,t}$ and subtracting $k = 1$ from $k = 2$ yields
$$\int_0^\infty \bigl(U_t(x) + x U_t'(x)\bigr) F_t(x)\,dx = 0.$$
Notice that using the left one-sided derivative representative $K_t^-(x) := U_t(x) + x U_{t,-}'(x)$ everywhere on $(0, \infty)$ gives $K_t^-(x) \ge 2 t x > 0$ for all $x > 0$ when $t > 0$ (and $K_t(x) := U_t(x) + x U_t'(x) = K_t^-(x) \ge 2 t x > 0$ almost everywhere on $(0, \infty)$; even at $t = 0$, $K_0^-(x) \ge 0$ everywhere and $K_0^-(x) > 0$ for all $x > a_0$, where $a_0 := \inf\{x \ge 0 : S(x) > 0\}$ denotes the plateau endpoint, distinct from the node $x_0$ of $f_2$). If $F_t$ never changed sign on $(0, \infty)$, then $F_t < 0$ everywhere on $(0, \infty)$ by Lemma \ref{lem.crossing}(b), making
$$\int_0^\infty K_t(x) F_t(x)\,dx < 0,$$
a contradiction. Hence $F_t$ has a unique crossing $s_t \in (b_{2,t}, \infty)$ where $F_t < 0$ on $[0, s_t)$ and $F_t > 0$ on $(s_t, \infty)$. Because $U_t$ is convex with $U_t(0) = 0$, both $U_t(x)/x$ and the one-sided derivatives $U_{t,-}'(x) \le U_{t,+}'(x)$ are nondecreasing on $(0, \infty)$, so $H_t^\pm(x) := U_t(x)/x + U_{t,\pm}'(x)$ is nondecreasing on $(0, \infty)$, agrees a.e. with $H_t(x) := U_t(x)/x + U_t'(x)$, and satisfies $H_t^-(s_t) \ge 2t > 0$. Choosing any $h_t \in [H_t^-(s_t), H_t^+(s_t)]$, we have $h_t \ge 2t > 0$, $H_t(x) \le h_t$ a.e. on $(0, s_t)$, and $H_t(x) \ge h_t$ a.e. on $(s_t, \infty)$. Rewriting $K_t(x) = x H_t(x)$ a.e. in the virial identity gives
$$0 = h_t \int_0^\infty x F_t(x)\,dx + \int_0^\infty x \bigl(H_t(x) - h_t\bigr) F_t(x)\,dx.$$
Everywhere a.e. on $(0, \infty)$, the integrand $x(H_t(x) - h_t) F_t(x)$ is nonnegative (proved in Lean 4 in SpinorVirial.lean). Thus $\int_0^\infty x F_t(x)\,dx \le 0$, with equality if and only if $H_t(x) = h_t$ a.e. on $(0, \infty)$, i.e., $(x U_t(x))' = h_t x$ a.e. Integrating from $U_t(0) = 0$ gives $x U_t(x) = \frac{h_t}{2} x^2$, hence $U_t(x) = \frac{h_t}{2} x$ on $(0, \infty)$, and subtracting $t|x|$ forces $S(x) = c|x|$ with $c = \frac{h_t}{2} - t > 0$ (since $S$ is non-constant). $\square$

```{=latex}
\begin{lemma}[Large-$t$ rescaled convergence to the linear cone]\label{lem.rescaled}
As $t \to \infty$, $\frac{E_{k,t}}{\sqrt{t}} \to E_k(|x|)$ for each $k \in \{1, 2\}$, so $\lim_{t\to\infty} \frac{E_{2,t}}{E_{1,t}} = C_{\mathrm{Dirac}}$.
\end{lemma}
```

<!-- statement
id: lem-rescaled
label: PROVED
-->

*Proof of Lemma \ref{lem.rescaled}.* Define the unitary dilation $(W_t \psi)(y) := t^{-1/4} \psi(t^{-1/2} y)$ on $L^2(\mathbb{R}; \mathbb{C}^2)$, corresponding to $x = y/\sqrt{t}$. Under $W_t$, $H_D(U_t)$ is unitarily equivalent to $\sqrt{t}\, H_D(\widetilde{U}_t)$, where
$$\widetilde{U}_t(y) := \frac{U_t(y/\sqrt{t})}{\sqrt{t}} = |y| + \frac{S(y/\sqrt{t})}{\sqrt{t}}.$$
Because $S \ge 0$ is locally Lipschitz with $S(0) = 0$, for every fixed $M > 0$ we have $\sup_{|y|\le M} S(y/\sqrt{t})/\sqrt{t} \to 0$ as $t \to \infty$, while $\widetilde{U}_t(y) \ge |y|$ everywhere on $\mathbb{R}$. Consequently the inverse operators $\widetilde{T}_t := (\partial_y + \widetilde{U}_t)^{-1}$ have integral kernels dominated uniformly by the cone kernel $\mathbf{1}_{z < y} \exp(-\int_z^y |s|\,ds) \le e^{-(y-z)^2/4}$ (using $|y| + |z| \ge |y-z|$ and exact Gaussian decay of $\int_z^y |s|\,ds$), converge pointwise and in Hilbert-Schmidt norm on every bounded square $[-M, M]^2$ to $T_{\mathrm{cone}} := (\partial_y + |y|)^{-1}$, and have uniformly small Schur tails outside $[-M, M]^2$. Thus $\|\widetilde{T}_t - T_{\mathrm{cone}}\|_{\mathcal{B}(L^2)} \to 0$ as $t \to \infty$, so $\widetilde{T}_t^* \widetilde{T}_t \to T_{\mathrm{cone}}^* T_{\mathrm{cone}}$ in operator norm, forcing $(E_{k,t}/\sqrt{t})^{-2} \to E_k(|y|)^{-2}$ and hence $E_{k,t}/\sqrt{t} \to E_k(|x|)$ for $k = 1, 2$. $\square$

*Proof of Theorem \ref{thm.main}.* Self-adjointness, discrete symmetric spectrum, absence of zero mode, simplicity, and parity traces follow from Lemmas \ref{lem.compact}, \ref{lem.nodal}, and \ref{lem.signs}. By Lemma \ref{lem.homotopy}(a)-(b), $t \mapsto \ln(E_{2,t}/E_{1,t})$ is continuous on $[0, \infty)$ and nonincreasing on $(0, \infty)$, so by Lemma \ref{lem.rescaled},
$$\frac{E_2(S)}{E_1(S)} = \frac{E_{2,0}}{E_{1,0}} \ge \lim_{t\to\infty} \frac{E_{2,t}}{E_{1,t}} = \frac{E_2(|x|)}{E_1(|x|)} = C_{\mathrm{Dirac}}.$$
If $S(x) = c|x|$ ($c > 0$), the unitary dilation $x = y/\sqrt{c}$ gives $E_k(c|x|) = \sqrt{c}\, E_k(|x|)$ for every $k$, so $E_2(S)/E_1(S) = C_{\mathrm{Dirac}}$. Conversely, if $S$ is not a linear cone $c|x|$, then $H_t$ is not constant a.e. for any $t > 0$, so Lemma \ref{lem.homotopy}(b) yields $\frac{d}{dt}\ln(E_{2,t}/E_{1,t}) < 0$ for all $t > 0$; hence $E_2(S)/E_1(S) > E_{2,1}/E_{1,1} \ge C_{\mathrm{Dirac}}$ strictly. $\square$

# Exact conical constant, certified intervals, and non-conical benchmarks {#sec.benchmarks}

```{=latex}
\begin{proposition}[Parabolic-cylinder secular equations for the linear cone]\label{prop.pcfd}
For $S(x) = |x|$ and every $k \ge 1$, the $k$-th positive eigenvalue $E_k(|x|)$ is the $k$-th ordered positive root across the alternating family of parabolic-cylinder secular equations
\[D_{E^2/2}(0) = (-1)^{k-1} \frac{E}{\sqrt{2}} D_{E^2/2 - 1}(0),\]
where $D_\nu(z)$ denotes the standard parabolic cylinder function decaying as $z \to +\infty$, with parity trace $g_k(0) = (-1)^{k-1} f_k(0)$. In particular, 80-digit working-precision special-function root finding gives $E_1(|x|) \approx 0.83121514404103653187$, $E_2(|x|) \approx 1.75986987563458133222$, and $C_{\mathrm{Dirac}} \approx 2.11722547195037358663$ (with 40 significant digits printed in the companion numerical log).
\end{proposition}
```

<!-- statement
id: prop-pcfd
label: PROVED
-->

*Proof of Proposition \ref{prop.pcfd}.* On $x > 0$, $S(x) = x$ and $S'(x) = 1$, so $AA^* f = E^2 f$ reads $-f''(x) + (x^2 + 1) f(x) = E^2 f(x)$. Setting $z = \sqrt{2}\, x$ transforms this into Weber's parabolic-cylinder equation $\frac{d^2 f}{dz^2} + (\nu + \frac{1}{2} - \frac{z^2}{4}) f = 0$ with parameter $\nu = E^2/2 - 1$. The unique decaying $L^2((0, \infty))$ solution up to scale is $f(x) = D_{E^2/2 - 1}(\sqrt{2}\,x)$ [Hil02; dCas02; Cav02]. Applying $E g = -f' + x f$ together with the standard Weber recurrence $D_\nu'(z) - \frac{z}{2} D_\nu(z) = -D_{\nu+1}(z)$ gives
$$\begin{aligned}
g(x) &= \frac{-\sqrt{2}\, D_{E^2/2 - 1}'(\sqrt{2}\,x) + x D_{E^2/2 - 1}(\sqrt{2}\,x)}{E} \\
&= \frac{\sqrt{2}}{E} D_{E^2/2}(\sqrt{2}\,x).
\end{aligned}$$
For the $k$-th positive eigenvalue $E_k(|x|)$, normalize $f_k > 0$ on the eventual right tail; since $f_k$ has $k - 1$ simple zeros (Lemma \ref{lem.nodal}), $f_k$ has sign $(-1)^{k-1}$ on the eventual left tail, and the positive Volterra kernel in Lemma \ref{lem.signs}(a) implies $g_k$ shares the sign $(-1)^{k-1}$ on the left tail, forcing $\epsilon_k = (-1)^{k-1}$ and $g_k(0) = (-1)^{k-1} f_k(0)$ by reflection. Evaluating $g_k(0) = (-1)^{k-1} f_k(0)$ produces $D_{E^2/2}(0) = (-1)^{k-1}\frac{E}{\sqrt{2}} D_{E^2/2 - 1}(0)$ [Hil02; dCas02; Cav02]. Conversely, any positive root $E > 0$ of the $(+)$ or $(-)$ secular equation yields an exponentially decaying half-line spinor $(g, f)$ whose signed reflection extension $(g(x), f(x)) := (\pm f(-x), \pm g(-x))$ for $x < 0$ matches continuously at $x = 0$ and defines an $L^2$-eigenspinor in $D(A) \oplus D(A^*)$. Simplicity of every eigenvalue and the traces for $k = 1, 2$ identify $E_1(|x|)$ and $E_2(|x|)$ as the smallest positive roots of the $(+)$ and $(-)$ branches, respectively. Solving at 80-digit working precision in code/mpmath_crosscheck.py gives the stated decimals (stable to more than 50 digits between 55-digit and 80-digit solves; these are high-precision special-function approximations, distinct from the authoritative C99 interval bounds in Theorem \ref{thm.cert}). $\square$

To prove Theorem \ref{thm.cert} rigorously in finite-precision arithmetic, we replace floating-point approximations with a standalone zero-libm C99 interval solver (code/cert_dirac_cone.c) that controls hardware MXCSR rounding (upward and nearest-even, verifying FTZ = 0 and DAZ = 0) and propagates two basis spinors over adaptive power-of-2 steps $[x_0, x_0 + h]$. Writing $f_T(t), g_T(t)$ for the degree-18 Taylor polynomials of $f, g$ on $[0, h]$, let $D$ bound the maximum component polynomial defect of $S f_T - E g_T - f_T'$ and $E f_T - S g_T - g_T'$ on $[0, h]$, and let $M := \sup_{[0, h]} |S| + |E|$ with $h M < 1$. Integrating the error equation gives $\|e\|_\infty \le h D + h M \|e\|_\infty$, so every step rigorously inflates the Horner enclosures of $f$ and $g$ by $\varepsilon = h D / (1 - h M)$.

To convert finite-interval propagation on $[0, R]$ into two-sided eigenvalue enclosures, write $(f(x; E), g(x; E)) = r(x)(\cos\theta(x; E), \sin\theta(x; E))$ with continuous Prüfer lift $\theta(0; E) = \pm \pi/4$ ($+$ for $E_1$, $-$ for $E_2$). Differentiating $\tan\theta = g/f$ yields $\theta'(x; E) = E - S(x)\sin(2\theta(x; E))$. Since $\theta'(x; E) = E > 0$ whenever $\theta \in \{-\pi/2, 0, \pi/2\}$, $\theta$ can never cross $-\pi/2$ or $0$ downward, and $\delta(x) := \theta(x; E_b) - \theta(x; E_a)$ satisfies $\delta(0) = 0$ and $\delta' = E_b - E_a > 0$ at any zero of $\delta$, forcing $\theta(x; E_b) > \theta(x; E_a)$ for all $x > 0$ whenever $E_b > E_a$. For the lower barrier, suppose $f(x; E) > 0$ on $[0, R]$ (and $g(x; E) > 0$ for $k = 1$), $S(R) > E$, and $f(R; E) > g(R; E)$. If $S(R) \le E_k$, then $E < S(R) \le E_k$ immediately; otherwise $S(x) \ge S(R) > E_k$ for all $x \ge R$. In that case $Q_k := g_k^2 - f_k^2$ satisfies $Q_k' = 4 E_k f_k g_k - 2 S(f_k^2 + g_k^2) \le -2(S - E_k)(f_k^2 + g_k^2) < 0$ on $[R, \infty)$ whenever $f_k g_k \le \frac{1}{2}(f_k^2 + g_k^2)$, forcing $Q_k > 0$ throughout $[R, \infty)$ by integrability; combined with eventual positivity and continuity of $f_k, g_k$ (Lemma \ref{lem.signs}), this yields $g_k(R) > f_k(R) > 0$ and $\theta_k(R) \in (\pi/4, \pi/2)$. Since the trial angle satisfies $\theta(R; E) \in (-\pi/2, \pi/4)$, parameter monotonicity forces $E < E_k$. For the upper barrier, because downward crossing of $-\pi/2$ is impossible and $\theta_k(x) < \pi/2$ everywhere, observing $f(x; E) < 0$ at any $x \in (0, R]$ forces $\theta(x; E) > \pi/2 > \theta_k(x)$, proving $E > E_k$.

*Proof of Theorem \ref{thm.cert}.* Running code/replay.sh compiles code/cert_dirac_cone.c in strict IEEE-754 C99 mode with FMA, x87, and built-in math disabled under separate GCC 15.2.0 and GCC 13.3.0 invocations, verifying zero detected FMA, hardware square-root, or filtered x87 mnemonics and zero libm linkage on the -O0 and -O2 binaries, byte-identical SHA-256 outputs across -O0, -O2, and ASan+UBSan (note that UBSan/ASan binaries are checked for byte-identical output parity rather than the non-instrumented symbol filter), exact rational quotient/scaling/margin consistency, and six paired sabotage rejections (6/6 PASS, with Test 6 isolating the tail check tail_s = 0 while f_pos = 1 and f_gt_g = 1). Table 1 reports the certified conical constant and benchmark enclosures exported directly via exact outward binary64 scaling ($10^{13}$ for intervals, $10^{12}$ floor for margins) from results/cert_dirac_cone.txt, and Figure \ref{fig.homotopy} visualizes the homotopy decay and benchmark separation. All 18 benchmark, scaling, and conical values lie strictly inside the C99 hexadecimal intervals by exact binary rational comparison and agree with the independent Taylor-36 and parabolic-cylinder cross-checks in results/mpmath_crosscheck.txt. $\square$

| Scalar $S(x)$ | $E_1$ (9 digits) | $E_2$ (9 digits) | $\underline{r}$ | $\overline{r}$ | Margin ($\ge$) |
|---|---:|---:|---:|---:|---:|
| $\|x\|$ (cone)$^*$ | $0.831215144$ | $1.759869876$ | $2.1172254719$ | $2.1172254720$ | $0^{\dagger}$ |
| $\|x\| + x^2$ | $1.059208726$ | $2.469388438$ | $2.3313520533$ | $2.3313520534$ | $0.214126581$ |
| $x^2$ | $0.749757034$ | $1.925921749$ | $2.5687278153$ | $2.5687278154$ | $0.451502343$ |
| $(\|x\| - 1)_+$ | $0.413487856$ | $1.167227340$ | $2.8228817911$ | $2.8228817912$ | $0.705656319$ |
| $x^4$ | $0.707143700$ | $2.018404964$ | $2.8543066495$ | $2.8543066496$ | $0.737081177$ |

: Certified zero-libm IEEE-754 outward-rounded ratio enclosures $[\underline{r}, \overline{r}]$ and strict margins $\underline{r} - \overline{C}_{\mathrm{Dirac}}$ from results/cert_dirac_cone.txt, with 9-digit approximations of $E_1(S)$ and $E_2(S)$. ^\*^80-digit working-precision special-function approximation $C_{\mathrm{Dirac}} \approx 2.11722547195037358663$; scaling $S(x) = 4|x|$ analytically preserves the ratio ($E_k(4|x|) = 2 E_k(|x|)$), and its C99 enclosure contains the unit-cone interval. $^{\dagger}$Theoretical zero margin from equality $r(|x|) = C_{\mathrm{Dirac}}$, rather than endpoint subtraction $\underline{r} - \overline{C}_{\mathrm{Dirac}}$.

Figure \ref{fig.homotopy} complements the certified benchmark endpoints in Table 1 by tracing the homotopy trajectories toward the conical floor and comparing the five benchmark wells side by side.

![Homotopy decay and certified benchmark separation. Panel (a) tracks $E_2(U_t)/E_1(U_t)$ along the homotopy $U_t(x) = S(x) + t|x|$ for $S(x) = x^4$, $(|x|-1)_+$, and $x^2$, illustrating strict monotone convergence toward the sharp floor $C_{\mathrm{Dirac}}$ (forbidden region below shaded). Panel (b) compares the certified benchmark ratios of Theorem \ref{thm.cert} against $C_{\mathrm{Dirac}}$.](figures/fig2_homotopy_and_benchmarks.pdf){#fig.homotopy}

<!-- audio-description
Two-panel vector plot. Panel (a) plots E_2(U_t)/E_1(U_t) versus t in [0, 16] for three wells: quartic x^4 starting at 2.8543, flat-bottom (|x|-1)_+ starting at 2.8229, and quadratic x^2 starting at 2.5687, all decaying monotonically toward the horizontal blue line C_Dirac = 2.1172 (forbidden region below shaded peach). Panel (b) shows a five-bar chart comparing certified ratios: |x| (2.1172), |x|+x^2 (2.3314), x^2 (2.5687), (|x|-1)_+ (2.8229), and x^4 (2.8543).
-->

Both the continuous homotopy curves and the discrete certified bars confirm strict separation above the conical minimum across every non-conical test well.

# Formalization in Lean 4 and verification summary {#sec.lean}

The standalone zero-Mathlib Lean 4.36.0 library under lean/DiracConicalRatio/ formalizes the finite ordered-field algebra, spinor density single-crossing logic (taking ordered component ratios and a threshold as hypotheses), virial-convexity sign theorem (from signed integral inputs), homotopy transitivity lower bounds, linear-cone virial rigidity (after integration of the virial ODE), symplectic Wronskian cancellation of $S$ (distinct from the two component Wronskian derivative identities), and exact rational interval checks generated from the hexadecimal endpoints in results/cert_dirac_cone.txt (eigenvalues scaled by $10^{15}$, ratios by $10^{12}$). Lean checks the algebraic and arithmetic consequences on these supplied assumptions and rational literals; the analytic continuum steps, differential equations, and machine-code execution mapping are proved in prose in Sections \ref{sec.compact}-\ref{sec.benchmarks} and inventoried in PROVENANCE.md. All 30 audited declarations in lean/AxiomsCheck.lean compile without sorry or native_decide, depend solely on the standard axioms propext, Classical.choice, and Quot.sound (with the rational certificate theorems using zero axioms), and pass lake env leanchecker DiracConicalRatio with exit status 0 (results/lean_check.txt). Table 2 summarizes the four Lean modules and their audited theorems.

| Module | Audited declarations | Verification scope |
|---|:---:|---|
| Basic.lean | 7 | Ordered-field positivity and strict product monotonicity (plus supporting helper instances) |
| SpinorVirial.lean | 13 | Spinor crossing sign, virial kernel, and homotopy decrease |
| ConeAlgebra.lean | 6 | Linear-cone rigidity, scaling, and Wronskian cancellation |
| IntervalAudit.lean | 4 | Exact rational enclosures generated from C99 hex receipts |

: Standalone Lean 4.36.0 library modules and audited declaration counts in lean/AxiomsCheck.lean (30 audited declarations total, lake env leanchecker exit 0, 0 sorry).

All four modules compile without sorry under Lean 4.36.0 and pass independent kernel checking via lake env leanchecker with exit status 0.

# Concluding remarks {#sec.concluding}

We have established the sharp universal conical lower bound $E_2(S)/E_1(S) \ge C_{\mathrm{Dirac}} := E_2(|x|)/E_1(|x|) \approx 2.11722547195037358663$ for all even, finite, non-constant, confining convex Lorentz-scalar potentials $S : \mathbb{R} \to [0, \infty)$ with $S(0) = 0$, together with exact equality characterization $S(x) = c|x|$ ($c > 0$). By combining Gaussian-decay inverse operators, $AA^*$ nodal reduction, reflection-induced spinor signs, and a non-smooth Dirac dilation-virial homotopy, the proof removes all smoothness and derivative-growth restrictions and covers piecewise-linear corners such as $(|x|-1)_+$ as well as exponential and superexponential convex wells. The certified intervals for $E_1(|x|)$, $E_2(|x|)$, $C_{\mathrm{Dirac}}$ (interval width $1.98 \times 10^{-11}$), and the four non-conical benchmark separations stated in Theorem \ref{thm.cert} are verified by the zero-libm C99 interval solver and corresponding rational arithmetic checks in the standalone Lean 4.36.0 library, while the 40-digit parabolic-cylinder decimals are supported by independent 80-digit working-precision special-function and Taylor-36 cross-checks. Asymmetric scalar potentials, non-convex wells, and electrostatic vector couplings lie outside the scope of the theorem.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/dirac-lorentz-scalar-conical-ratio-lower-bound (DOI: 10.5281/zenodo.25798679): code/, lean/, figures/, intro/, and results/ contain the source scripts, Lean 4 formalization, vector figures, and SHA-256 manifests (results/SHA256SUMS). Specifically, code/cert_dirac_cone.c and code/replay.sh reproduce the dual-compiler zero-libm C99 intervals and 6-target sabotage suite; code/gen_lean_interval_audit.py generates lean/DiracConicalRatio/IntervalAudit.lean directly from results/cert_dirac_cone.txt; and code/mpmath_crosscheck.py reproduces all SymPy, parabolic-cylinder, homotopy, virial, and high-precision Taylor-36 cross-checks.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to John R. Hiller, whose solution of the linear Lorentz-scalar Dirac equation in *Solution of the one-dimensional Dirac equation with a linear scalar potential*, Amer. J. Phys. 70 [Hil02], is the starting point of the exact conical constant in this text.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.references .unnumbered}

- **[AB89]** M. S. Ashbaugh, R. D. Benguria, *Optimal lower bound for the gap between the first two eigenvalues of one-dimensional Schrödinger operators with symmetric single-well potentials*, Proc. Amer. Math. Soc. **105** (1989), no. 2, 419-424, doi:10.2307/2046959.
- **[AB93]** M. S. Ashbaugh, R. D. Benguria, *Eigenvalue ratios for Sturm-Liouville operators*, J. Differential Equations **103** (1993), no. 1, 205-219, doi:10.1006/jdeq.1993.1047.
- **[AC11]** B. Andrews, J. Clutterbuck, *Proof of the fundamental gap conjecture*, J. Amer. Math. Soc. **24** (2011), no. 3, 899-916, doi:10.1090/s0894-0347-2011-00699-1, arXiv:1006.1686.
- **[BL06]** R. D. Benguria, H. Linde, *A second eigenvalue bound for the Dirichlet Schrödinger operator*, Commun. Math. Phys. **267** (2006), 741-755, doi:10.1007/s00220-006-0041-1, arXiv:math-ph/0511032.
- **[Cav02]** R. M. Cavalcanti, *Comment on "Fun and frustration with quarkonium in a 1+1 dimension," by R. S. Bhalerao and B. Ram [Am. J. Phys. 69 (7), 817-818 (2001)]*, arXiv:quant-ph/0201125 (2002).
- **[CKS95]** F. Cooper, A. Khare, U. Sukhatme, *Supersymmetry and quantum mechanics*, Phys. Rep. **251** (1995), no. 5-6, 267-385, doi:10.1016/0370-1573(94)00080-m.
- **[dCas02]** A. S. de Castro, *Comment on "Fun and frustration with quarkonium in a 1+1 dimension," by R. S. Bhalerao and B. Ram [Am. J. Phys. 69 (7), 817-818 (2001)]*, arXiv:quant-ph/0110178 (2002).
- **[Hil02]** J. R. Hiller, *Solution of the one-dimensional Dirac equation with a linear scalar potential*, Amer. J. Phys. **70** (2002), 522-524, doi:10.1119/1.1456074, arXiv:quant-ph/0111011.
- **[HZ15]** R. L. Hall, P. Zorin, *Refined comparison theorems for the Dirac equation in d dimensions*, arXiv:1506.00486 (2015).
- **[HZ16]** R. L. Hall, P. Zorin, *Refined comparison theorems for the Dirac equation with spin and pseudo-spin symmetry in $d$ dimensions*, Eur. Phys. J. Plus **131** (2016), 102, arXiv:1601.04022.
- **[Kat95]** T. Kato, *Perturbation Theory for Linear Operators*, Springer-Verlag, Berlin (1995).
- **[Lav94]** R. B. Lavine, *The eigenvalue gap for one-dimensional convex potentials*, Proc. Amer. Math. Soc. **121** (1994), no. 3, 815-821, doi:10.1090/s0002-9939-1994-1185270-4.
- **[SL25]** C. Stelzer-Landauer, *Approximation of Dirac operators with confining electrostatic and Lorentz scalar $\delta$-shell potentials*, arXiv:2505.22191 (2025).
- **[Tha92]** B. Thaller, *The Dirac Equation*, Texts and Monographs in Physics, Springer-Verlag, Berlin (1992).
- **[Vir21]** C. Froese Fischer, M. Godefroid, *Relativistic variational methods and the Virial Theorem*, arXiv:2109.12693 (2021).
- **[Zre24]** M. Zreik, *On the approximation of the Dirac operator coupled with confining Lorentz scalar $\delta$-shell interactions*, arXiv:2404.07784 (2024).
