import DiracConicalRatio.Basic

/-!
Core abstract algebra for the 1D Lorentz-scalar Dirac dilation-virial homotopy proof:
1. Spinor sign lemma on `[0, b]`: `F(x) = 2*f2*g2/E2 - 2*f1*g1/E1 < 0` when `f1, g1, f2 > 0`
   and `g2 ≤ 0`.
2. Spinor product monotonicity and single-crossing lemma on `(b, inf)` via exact factorization
   `2*f2*g2/E2 - 2*f1*g1/E1 = (2*f1*g1/E2) * ((f2/f1) * (g2/g1) - E2/E1)`.
3. Monotone-crossing virial kernel nonnegativity `(H(x) - h) * F(x) ≥ 0` and strict positivity
   away from linear cones.
4. Virial-convexity sign theorem and homotopy lower bound / strict separation.
-/
namespace DiracConicalRatio
open Lean.Grind

section
variable {R : Type} [OF R]

/-- On `[0, b]`, where `f1, g1, f2 > 0` and `g2 ≤ 0` with `E1, E2 > 0`, the spinor density
difference `F(x) = 2*f2*g2/E2 - 2*f1*g1/E1` is strictly negative. -/
theorem dirac_flux_neg_on_left {f1 g1 f2 g2 E1 E2 : R}
    (hf1 : 0 < f1) (hg1 : 0 < g1) (hf2 : 0 < f2) (hg2 : g2 ≤ 0)
    (hE1 : 0 < E1) (hE2 : 0 < E2) :
    (2 * f2 * g2) / E2 - (2 * f1 * g1) / E1 < 0 := by
  have h2 : (0 : R) < 2 := by grind
  have hnum1 : 0 < 2 * f1 * g1 := mul_pos (mul_pos h2 hf1) hg1
  have hterm1 : 0 < (2 * f1 * g1) / E1 := div_pos hnum1 hE1
  have h2f2 : 0 ≤ 2 * f2 := by
    have hp : 0 < 2 * f2 := mul_pos h2 hf2
    grind
  have hng2 : 0 ≤ -g2 := by grind
  have hprod : 0 ≤ (2 * f2) * (-g2) := mul_nonneg h2f2 hng2
  have hnum2_le : 2 * f2 * g2 ≤ 0 := by grind
  have hinvE2 : 0 < E2⁻¹ := inv_pos hE2
  have hdiv_le : (2 * f2 * g2) / E2 ≤ 0 := by
    have hd : (2 * f2 * g2) / E2 = (2 * f2 * g2) * E2⁻¹ := by grind
    have hnn : 0 ≤ (-(2 * f2 * g2)) * E2⁻¹ := mul_nonneg (by grind) (by grind)
    grind
  grind

/-- Exact algebraic factorization of the Dirac spinor density difference on `(b, inf)`
where `f1 ≠ 0`, `g1 ≠ 0`, `E1 ≠ 0`, `E2 ≠ 0`. -/
theorem dirac_flux_factorization {f1 g1 f2 g2 E1 E2 : R}
    (hf1 : f1 ≠ 0) (hg1 : g1 ≠ 0) (hE1 : E1 ≠ 0) (hE2 : E2 ≠ 0) :
    (2 * f2 * g2) / E2 - (2 * f1 * g1) / E1 =
    ((2 * f1 * g1) / E2) * ((f2 / f1) * (g2 / g1) - E2 / E1) := by
  have hif1 : f1 * f1⁻¹ = 1 := Field.mul_inv_cancel hf1
  have hig1 : g1 * g1⁻¹ = 1 := Field.mul_inv_cancel hg1
  have hiE1 : E1 * E1⁻¹ = 1 := Field.mul_inv_cancel hE1
  have hiE2 : E2 * E2⁻¹ = 1 := Field.mul_inv_cancel hE2
  have h1 : f2 / f1 = f2 * f1⁻¹ := by grind
  have h2 : g2 / g1 = g2 * g1⁻¹ := by grind
  have h3 : E2 / E1 = E2 * E1⁻¹ := by grind
  have h4 : (2 * f2 * g2) / E2 = (2 * f2 * g2) * E2⁻¹ := by grind
  have h5 : (2 * f1 * g1) / E1 = (2 * f1 * g1) * E1⁻¹ := by grind
  have h6 : (2 * f1 * g1) / E2 = (2 * f1 * g1) * E2⁻¹ := by grind
  grind

/-- Single-crossing lemma on `(b, inf)`: when `Rf = f2/f1` and `Rg = g2/g1` are both positive
and strictly increasing with `Rf(s) * Rg(s) = E2 / E1`, `F(x) < 0` for `x < s`, `F(s) = 0`,
and `F(x) > 0` for `x > s`. -/
theorem dirac_flux_single_crossing_lt {w Rf_x Rf_s Rg_x Rg_s beta : R}
    (hw : 0 < w) (hRf0 : 0 ≤ Rf_x) (hRf : Rf_x < Rf_s)
    (hRg0 : 0 < Rg_x) (hRg : Rg_x < Rg_s) (hcross : Rf_s * Rg_s = beta) :
    w * (Rf_x * Rg_x - beta) < 0 := by
  have hprod : Rf_x * Rg_x < Rf_s * Rg_s := pos_prod_strict_mono hRf0 hRf hRg0 hRg
  have hdiff : 0 < -(Rf_x * Rg_x - beta) := by grind
  have hp : 0 < w * (-(Rf_x * Rg_x - beta)) := mul_pos hw hdiff
  grind

theorem dirac_flux_single_crossing_eq {w Rf_s Rg_s beta : R}
    (hcross : Rf_s * Rg_s = beta) :
    w * (Rf_s * Rg_s - beta) = 0 := by
  grind

theorem dirac_flux_single_crossing_gt {w Rf_s Rf_x Rg_s Rg_x beta : R}
    (hw : 0 < w) (hRf0 : 0 ≤ Rf_s) (hRf : Rf_s < Rf_x)
    (hRg0 : 0 < Rg_s) (hRg : Rg_s < Rg_x) (hcross : Rf_s * Rg_s = beta) :
    0 < w * (Rf_x * Rg_x - beta) := by
  have hprod : Rf_s * Rg_s < Rf_x * Rg_x := pos_prod_strict_mono hRf0 hRf hRg0 hRg
  have hdiff : 0 < Rf_x * Rg_x - beta := by grind
  exact mul_pos hw hdiff

/-- Pointwise nonnegativity and strict positivity of `(H(x) - h) * F(x)` when `H` is
nondecreasing relative to `h` at the crossing `s`. -/
theorem dirac_virial_kernel_nonneg_left {Hval h Fval : R}
    (hH : Hval ≤ h) (hF : Fval < 0) :
    0 ≤ (Hval - h) * Fval := by
  have ha : 0 ≤ h - Hval := by grind
  have hb : 0 ≤ -Fval := by grind
  have hm : 0 ≤ (h - Hval) * (-Fval) := mul_nonneg ha hb
  grind

theorem dirac_virial_kernel_nonneg_right {Hval h Fval : R}
    (hH : h ≤ Hval) (hF : 0 < Fval) :
    0 ≤ (Hval - h) * Fval := by
  have ha : 0 ≤ Hval - h := by grind
  have hb : 0 ≤ Fval := by grind
  exact mul_nonneg ha hb

theorem dirac_virial_kernel_strict_left {Hval h Fval : R}
    (hH : Hval < h) (hF : Fval < 0) :
    0 < (Hval - h) * Fval := by
  have ha : 0 < h - Hval := by grind
  have hb : 0 < -Fval := by grind
  have hm : 0 < (h - Hval) * (-Fval) := mul_pos ha hb
  grind

theorem dirac_virial_kernel_strict_right {Hval h Fval : R}
    (hH : h < Hval) (hF : 0 < Fval) :
    0 < (Hval - h) * Fval := by
  have ha : 0 < Hval - h := by grind
  exact mul_pos ha hF

/-- Virial-convexity sign theorem:
from `h * I1 + I2 = 0` with `0 < h` and `0 ≤ I2`, deduce `I1 ≤ 0`;
when `0 < I2`, deduce `I1 < 0`. -/
theorem dirac_virial_sign_nonpos {h I1 I2 : R}
    (hh : 0 < h) (hI2 : 0 ≤ I2) (hvir : h * I1 + I2 = 0) :
    I1 ≤ 0 := by
  by_cases hi : I1 ≤ 0
  · exact hi
  · have hip : 0 < I1 := by grind
    have hp : 0 < h * I1 := mul_pos hh hip
    grind

theorem dirac_virial_sign_strict_neg {h I1 I2 : R}
    (hh : 0 < h) (hI2 : 0 < I2) (hvir : h * I1 + I2 = 0) :
    I1 < 0 := by
  by_cases hi : I1 < 0
  · exact hi
  · have hnn : 0 ≤ I1 := by grind
    have hp : 0 ≤ h * I1 := mul_nonneg (by grind) hnn
    grind

/-- Homotopy monotonicity & equality characterization. -/
theorem dirac_homotopy_lower_bound {f0 f1 L : R}
    (hdec : f1 ≤ f0) (hlim : L ≤ f1) :
    L ≤ f0 := by
  grind

theorem dirac_homotopy_strict_lower_bound {f0 f1 L : R}
    (hdrop : f1 < f0) (hlim : L ≤ f1) :
    L < f0 := by
  grind

end

end DiracConicalRatio
