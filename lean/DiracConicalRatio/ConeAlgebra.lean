import DiracConicalRatio.Basic

/-!
Linear-cone virial characterization, convex secant-slope monotonicity, Dirac
amplitude scaling invariance, symplectic Wronskian cancellation of `S`, and the
dilation-virial derivative identity `P' = -2 * S' * f * g`.
-/
namespace DiracConicalRatio
open Lean.Grind

section
variable {R : Type} [OF R]

/-- For a linear scalar cone `S(x) = c * x`, the Dirac virial weight satisfies
`S(x) / x + c = 2 * c` for all `x ≠ 0`. -/
theorem dirac_cone_virial_const {c x : R} (hx : x ≠ 0) :
    (c * x) / x + c = 2 * c := by
  have hinv : x * x⁻¹ = 1 := Field.mul_inv_cancel hx
  have h1 : (c * x) / x = c := by grind
  grind

/-- Conversely, integrating `(x * S(x))' = 2 * c * x` from `S(0) = 0` yields
`x * S(x) = c * x^2`, which cancels `x` to `S(x) = c * x` for every `x > 0`. -/
theorem dirac_cone_of_integrated_ode {Sval c x : R}
    (hx : 0 < x) (hint : x * Sval = c * (x * x)) :
    Sval = c * x := by
  have hxne : x ≠ 0 := by grind
  have hinv : x * x⁻¹ = 1 := Field.mul_inv_cancel hxne
  grind

/-- Convexity slope monotonicity: for convex `S` with `S(0) = 0`, `S(x1) ≤ (x1 / x2) * S(x2)`
gives `S(x1) / x1 ≤ S(x2) / x2` for `0 < x1 ≤ x2`. -/
theorem dirac_convex_slope_mono {S1 S2 x1 x2 : R}
    (hx1 : 0 < x1) (hx2 : 0 < x2) (hconv : x2 * S1 ≤ x1 * S2) :
    S1 / x1 ≤ S2 / x2 := by
  have hinv1 : 0 < x1⁻¹ := inv_pos hx1
  have hinv2 : 0 < x2⁻¹ := inv_pos hx2
  have hprod : 0 < x1⁻¹ * x2⁻¹ := mul_pos hinv1 hinv2
  have hmul : (x2 * S1) * (x1⁻¹ * x2⁻¹) ≤ (x1 * S2) * (x1⁻¹ * x2⁻¹) :=
    mul_le_mul_of_nonneg_right (by grind) (by grind)
  have hne1 : x1 ≠ 0 := by grind
  have hne2 : x2 ≠ 0 := by grind
  have hi1 : x1 * x1⁻¹ = 1 := Field.mul_inv_cancel hne1
  have hi2 : x2 * x2⁻¹ = 1 := Field.mul_inv_cancel hne2
  grind

/-- Dirac cone amplitude scaling invariance: under `S(x) = c |x|` (`c > 0`),
rescaling `y = sqrt(c) * x` scales both positive eigenvalues by `s = sqrt(c) > 0`,
leaving `E_2 / E_1` invariant. -/
theorem dirac_scaling_invariance_ratio {e1 e2 s : R} (he1 : e1 ≠ 0) (hs : s ≠ 0) :
    (s * e2) / (s * e1) = e2 / e1 := by
  have hse1 : s * e1 ≠ 0 := by
    intro h
    have hsinv : s * s⁻¹ = 1 := Field.mul_inv_cancel hs
    grind
  have hinv_se1 : (s * e1) * (s * e1)⁻¹ = 1 := Field.mul_inv_cancel hse1
  have hinv_e1 : e1 * e1⁻¹ = 1 := Field.mul_inv_cancel he1
  have hinv_s : s * s⁻¹ = 1 := Field.mul_inv_cancel hs
  grind

/-- Symplectic Dirac Wronskian cancellation: for any scalar potential value `S`,
differentiating `W = f * g0 - g * f0` along `f' = S f - E g`, `g' = E f - S g`
cancels `S` identically and leaves `(E0 - E) * (f * f0 + g * g0)`. -/
theorem dirac_wronskian_s_cancel (S E E0 f g f0 g0 : R) :
    (S * f - E * g) * g0 + f * (E0 * f0 - S * g0)
    - (E * f - S * g) * f0 - g * (S * f0 - E0 * g0) =
    (E0 - E) * (f * f0 + g * g0) := by
  grind

/-- Dilation-virial derivative identity for `P = E * (f^2 + g^2) - 2 * S * f * g`:
substituting `f' = S f - E g` and `g' = E f - S g` yields `P' = -2 * S' * f * g`. -/
theorem dirac_virial_p_identity (S Sp E f g : R) :
    2 * E * (f * (S * f - E * g) + g * (E * f - S * g))
    - 2 * Sp * f * g
    - 2 * S * ((S * f - E * g) * g + f * (E * f - S * g)) =
    -2 * Sp * f * g := by
  grind

end

end DiracConicalRatio
