# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI)
Priority auditor model family: ChatGPT (OpenAI)
Writing reviewer model family: Qwen (Alibaba, self-hosted)

## Commit log

| Date (UTC) | Milestone |
|---|---|
| 2026-12-29 | Milestone 1: Zero-libm C99 directed-rounding interval Dirac ODE solver (`code/cert_dirac_cone.c`, `code/replay.sh`), dual-compiler GCC 15.2.0 / GCC 13.3.0 machine-code and 3-way `-O0 == -O2 == ASan+UBSan` parity verification, paired 6/6 sabotage suite (`results/cert_sabotage.txt`), independent high-precision `mpmath`/SymPy cross-checks (`code/mpmath_crosscheck.py`, `results/mpmath_crosscheck.txt`), adversarial boundary-hypothesis scan (`results/boundary_scan.txt`), and zero-`sorry` standalone Lean 4.36.0 library (`lean/DiracConicalRatio/`, `lean/AxiomsCheck.lean`, 30 audited declarations, `lake env leanchecker` exit `0`, `results/lean_check.txt`). |
| 2026-12-29 | Milestone 2: Manuscript (`paper.md`), plain-English companion (`intro/intro.md`), three two-panel vector PDF figures (`figures/make_figures.py`), compiled PDFs (`0` errors, `0` overfulls), dated 2026-12-29 literature and Lean Zulip priority logs, and release packaging metadata (`8f7bab147`). |
| 2026-12-29 | Milestone 3 (Round 1 referee fixes): Repaired Lemma 2.1 two-ray confinement hypothesis (`max(x, 0)` exclusion) and exact Gaussian constant `-c X_0^2`, Lemma 2.2 $L^1$ spinor-determinant simplicity and compact-node Dirichlet exhaustion, Lemma 4.1 integration-by-parts moment control, Lemma 4.2 Schur kernel differentiability and [Kat95] citation, Proposition 5.1 all-$k$ parity proof with [dCas02]/[Cav02]/[BL06]/[Vir21] attributions, Prüfer case split and Picard-Lindelöf enclosure bound, exact zero-libm outward binary64 decimal export (`10^13`), aligned uniform-grid `mpmath` crossing verification, and clarified Lean formal boundary (`454bb59b9`). |
| 2026-12-29 | Milestone 4 (Round 2 referee fixes): Fixed Lemma 2.1 dilated-bump residual wording, Lemma 2.2 subsequence quantifier and enlarged $[-M, M]$ neighborhood argument, Lemma 4.2(b) one-sided corner representatives and distinct plateau threshold $a_0$, separated `[HZ15]`/`[HZ16]` and exponential/superexponential classifications, restricted approximate vs C99/Lean precision claims, aligned Theorem 1 / Theorem 2 numbering across figures/README/PROVENANCE, added immediate C99 export error propagation and exact rational checks in `code/replay.sh` and `code/mpmath_crosscheck.py`, and re-verified GCC 15.2.0 / 13.3.0 parity and Lean 4.36.0. |

## Authorship

- Idea and mathematical direction: Michaël Perreault (ORCID 0009-0003-0017-7658).
- AI assistance: disclosed in the `Use of AI` sections of `paper.md` and `intro/intro.md` using canonical product-family names (`Gemini (Google)`, `ChatGPT (OpenAI)`, `Qwen (Alibaba)`).

## Cross-Family Adversarial Priority Audit

Priority auditor model family: ChatGPT (OpenAI)

- Scope checked: Cross-family adversarial priority audit (Round 1 and Round 2 cross-family referee reports at `8f7bab147` and `454bb59b9`, priority verdict `OVERLAP` due to exact parabolic-cylinder matching in [Hil02; dCas02; Cav02] and established virial/comparison background in [HZ15; HZ16; BL06; Vir21], with no prior statement or proof found for the sharp universal lower bound $E_2(S)/E_1(S) \ge C_{\mathrm{Dirac}}$ or cone rigidity among inspected sources). The audit inspected proof bodies and intermediate estimates of accessible prior work rather than titles/abstracts only. Note that Zenodo API queries in the 2026-12-29 literature search log were supplemented by direct reference and web checks during the audit.
- Finding: The exact parabolic-cylinder secular equation $D_{E^2/2}(0) = \pm \frac{E}{\sqrt{2}} D_{E^2/2 - 1}(0)$ is known from [Hil02; dCas02; Cav02]. No prior proof of the universal lower bound $E_2(S)/E_1(S) \ge C_{\mathrm{Dirac}}$ or equality rigidity $S(x) = c|x|$ for even confining convex Lorentz-scalar potentials was found among the inspected sources.

## Unformalized-Prose Lemma Inventory

Within the layered verification boundary, Lean 4.36.0 (`lean/DiracConicalRatio/`, 30 audited declarations in `lean/AxiomsCheck.lean`, 0 `sorry`, 0 `native_decide`, `lake env leanchecker` exit 0, standard axioms `{propext, Classical.choice, Quot.sound}` only) checks finite algebraic and rational consequences of supplied assumptions and literals: the ordered-field prelude (`Basic.lean`), the spinor density sign logic on $[0, b]$ and $(b, \infty)$ under assumed ordered component ratios and threshold, monotone-crossing virial kernel nonnegativity, virial sign theorem from signed integral inputs, and homotopy transitivity bounds (`SpinorVirial.lean`), the linear-cone characterization after virial integration, convex slope monotonicity, Dirac scaling invariance, symplectic Wronskian cancellation of $S$, and dilation-virial derivative identity (`ConeAlgebra.lean`), and the interval division enclosure and rational separation audits (`dirac_cone_above_two` and `dirac_benchmarks_strict_above_cone`, with eigenvalues scaled by $10^{15}$ and ratios by $10^{12}$) generated directly from `results/cert_dirac_cone.txt` (`IntervalAudit.lean`). Continuum ODEs, virial integration, numerical execution, and the link from C99 hex outputs to the Lean rational literals remain outside Lean and are verified in `paper.md` and `code/replay.sh`.

The following analytic continuum steps and numerical bridge proofs are proved in full in prose in `paper.md` (Sections 2 through 5) rather than inside the standalone zero-Mathlib Lean 4 kernel:

| Lemma / Result | Exact Proof Location in `paper.md` | Status (`new` or `cited`) | Checked by Referee Family | Why not in Lean |
|---|---|---|---|---|
| Maximal locally AC domain $D(A), D(A^*)$, self-adjoint $H_D(S)$, zero-mode absence, Gaussian kernel decay $\exp(-\int_y^x S)$, compact inverse $A^{-1}$ and $(AA^*)^{-1}$, and $AA^*$ Dirichlet exhaustion nodal proof | Section 2 (Lemmas 2.1 and 2.2) | cited [Tha92] + new deduction | ChatGPT (OpenAI) | Sobolev/AC operator domains, Schur compactness, and Dirichlet exhaustion outside standalone zero-Mathlib Lean kernel |
| Reflection symmetry $g(x) = \epsilon f(-x)$, integral representation $g(x) = E \int_{-\infty}^x e^{-\int_y^x S} f(y)\,dy$, spinor signs, Wronskian monotonicity on $(b, \infty)$, and single-crossing of $F$ | Section 3 (Lemmas 3.1 and 3.2) | new | ChatGPT (OpenAI) | Differential equations, improper Lebesgue integrals, and Wronskian limits outside standalone Lean kernel |
| Exponential tail decay $f^2 + g^2 \le 2 g(R_0)^2 e^{-V}$, integration-by-parts moment control, and non-smooth Dirac dilation-virial identity | Section 4 (Lemma 4.1) | cited [Vir21] + new deduction | ChatGPT (OpenAI) | Lebesgue integration by parts, tail moment bounds, and a.e. convex derivatives outside standalone Lean kernel |
| Norm continuity at $t = 0^+$, Schur kernel differentiability of $A_t^{-1}$, Feynman-Hellmann derivative via [Kat95], and $t \to \infty$ rescaled convergence | Section 4 (Lemmas 4.2 and 4.3) | cited [Kat95] + new deduction | ChatGPT (OpenAI) | Operator-norm analyticity, Schur tails, and unitary dilation convergence outside standalone Lean kernel |
| Exact parabolic-cylinder matching equation ([Hil02; dCas02; Cav02]) and massless squared-equation root bracketing ([Cav02, Appendix A]), combined with self-contained nodal derivation of the alternating parity assignment $g_k(0) = (-1)^{k-1} f_k(0)$ | Section 5 (Proposition 5.1) | cited [Hil02; dCas02; Cav02] (matching equation and root bracketing) + new deduction (self-contained nodal parity assignment) | ChatGPT (OpenAI) | Parabolic-cylinder special functions and Sturm-Liouville node parity outside standalone Lean kernel |
| Picard-Lindelöf Taylor-18 remainder enclosure $\|e\|_\infty \le hD/(1-hM)$ and continuous Prüfer-lift barrier mapping machine execution to eigenvalue bounds | Section 5 (Theorem 2) | new | ChatGPT (OpenAI) | Continuous ODE flow and IEEE-754 hardware MXCSR semantics outside standalone Lean kernel |
