# Sharp Conical Lower Bound for the Fundamental Eigenvalue Ratio of One-Dimensional Lorentz-Scalar Confining Dirac Operators

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25798679.svg)](https://doi.org/10.5281/zenodo.25798679)

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

*Version 1.0.1, 2026-12-30. DOI: [10.5281/zenodo.25798679](https://doi.org/10.5281/zenodo.25798679). Preprint. CC BY 4.0.*

Universal sharp lower bound for the fundamental positive eigenvalue ratio $E_2(S)/E_1(S)$ of one-dimensional Lorentz-scalar confining Dirac operators $H_D(S) = -i\sigma_2 \partial_x + \sigma_1 S(x)$ over all even, non-constant, confining convex scalar potentials $S : \mathbb{R} \to [0, \infty)$ with $S(0) = 0$, together with exact equality characterization $S(x) = c|x|$.

## Main results

- **Sharp Universal Conical Lower Bound and Rigidity (Theorem 1):** For every even, non-constant, confining convex scalar potential $S : \mathbb{R} \to [0, \infty)$ finite everywhere on $\mathbb{R}$ with $S(0) = 0$, the positive spectrum $0 < E_1(S) < E_2(S) < \cdots$ of $H_D(S)$ satisfies
  $$\frac{E_2(S)}{E_1(S)} \ge C_{\mathrm{Dirac}} := \frac{E_2(|x|)}{E_1(|x|)} \approx 2.11722547195037358663,$$
  with equality if and only if $S(x) = c|x|$ for some $c > 0$. Here $E_1(|x|)$ and $E_2(|x|)$ are the smallest positive roots of the parabolic-cylinder equations $D_{E^2/2}(0) = \pm \frac{E}{\sqrt{2}} D_{E^2/2 - 1}(0)$.
- **Certified Constant and Strict Non-Conical Separation (Theorem 2):** Dual-compiler zero-libm C99 interval enclosures certify $E_1(|x|)$, $E_2(|x|)$, $C_{\mathrm{Dirac}}$, and strict inequality separation $E_2(S)/E_1(S) > C_{\mathrm{Dirac}}$ on benchmark even convex scalar wells ($S(x) = x^2$, $S(x) = x^4$, $S(x) = |x| + x^2$, and the flat-bottom corner well $S(x) = (|x|-1)_+$).

## Contents

- `dirac-lorentz-scalar-conical-ratio-lower-bound.pdf` and `paper.md`: the research paper.
- `intro/`: plain-language companion introduction (`intro.md`, `intro.pdf`) and figure (`intro/figures/fig1_dirac_well_overview.pdf`).
- `figures/`: manuscript figures and `figures/make_figures.py`.
- `code/`: zero-libm C99 directed-rounding interval ODE certifier (`code/cert_dirac_cone.c`), dual-compiler parity/audit script (`code/replay.sh`), Lean audit generator (`code/gen_lean_interval_audit.py`), and high-precision `mpmath`/SymPy cross-check (`code/mpmath_crosscheck.py`).
- `lean/`: standalone zero-`sorry` Lean 4.36.0 library (`lean/DiracConicalRatio/`, `lean/AxiomsCheck.lean`, 30 audited declarations).
- `results/`: verification transcripts (`cert_dirac_cone.txt`, `cert_sabotage.txt`, `mpmath_crosscheck.txt`, `cert_gcc15.txt`, `cert_gcc13.txt`, `lean_check.txt`, `boundary_scan.txt`) and `results/SHA256SUMS`.
- `PROVENANCE.md`: timeline, model-family provenance, unformalized-prose inventory, and authorship record.

## Verification

```bash
make check      # C99 zero-libm build, FMA=0/hwsqrt=0/x87=0/libm=0, 3-way parity, 6/6 sabotage
make mpmath     # High-precision mpmath + SymPy cross-checks
make figures    # redraws vector PDF figures
make pdf        # builds both PDFs via mdtexpdf
make lean       # runs lake build, AxiomsCheck.lean, and leanchecker
```

## Licenses

The manuscripts and figures are under CC BY 4.0 (`LICENSE-paper.md`). The code and Lean formalization are under the MIT License (`LICENSE`).
