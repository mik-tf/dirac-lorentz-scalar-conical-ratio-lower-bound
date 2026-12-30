"""Generate and verify lean/DiracConicalRatio/IntervalAudit.lean directly
from the exact IEEE-754 binary64 hexadecimal interval endpoints in
results/cert_dirac_cone.txt (zero manual transcription).
Cone eigenvalues E_1(|x|), E_2(|x|) are scaled by EIG_SCALE = 10^15 (their
common scale cancels in cross-multiplied inequalities), while C_Dirac and all
benchmark ratio lower bounds are scaled by SCALE = 10^12.
"""
from fractions import Fraction
from pathlib import Path
import re

SCALE = 10**12
EIG_SCALE = 10**15


def floor_scaled(hex_str: str, scale: int = SCALE) -> int:
    f = Fraction(float.fromhex(hex_str))
    return (f.numerator * scale) // f.denominator


def ceil_scaled(hex_str: str, scale: int = SCALE) -> int:
    f = Fraction(float.fromhex(hex_str))
    return (f.numerator * scale + f.denominator - 1) // f.denominator


def parse_receipt(cert_path: Path):
    txt = cert_path.read_text(encoding="utf-8")
    m_c = re.search(
        r"^C_Dirac\s+in\s+\[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]",
        txt,
        re.M,
    )
    assert m_c, "Missing C_Dirac interval in receipt"
    c_lo = floor_scaled(m_c.group(1))
    c_hi = ceil_scaled(m_c.group(2))

    m_e1 = re.search(
        r"^E_1\(\|x\|\)\s+in\s+\[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]",
        txt,
        re.M,
    )
    m_e2 = re.search(
        r"^E_2\(\|x\|\)\s+in\s+\[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]",
        txt,
        re.M,
    )
    assert m_e1 and m_e2, "Missing E_1(|x|) or E_2(|x|) interval in receipt"
    e1_lo, e1_hi = floor_scaled(m_e1.group(1), EIG_SCALE), ceil_scaled(m_e1.group(2), EIG_SCALE)
    e2_lo, e2_hi = floor_scaled(m_e2.group(1), EIG_SCALE), ceil_scaled(m_e2.group(2), EIG_SCALE)

    bench_pat = re.compile(
        r"^(x\^2 \(quadratic\)|x\^4 \(quartic\)|\|x\| \+ x\^2 \(pert\.\)|\(\|x\| - 1\)_\+ \(flat\))\s*:\s+.*?ratio in \[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]",
        re.M,
    )
    bench = {}
    for m in bench_pat.finditer(txt):
        bench[m.group(1)] = floor_scaled(m.group(2))
    expected = [
        "x^2 (quadratic)",
        "x^4 (quartic)",
        "|x| + x^2 (pert.)",
        "(|x| - 1)_+ (flat)",
    ]
    for key in expected:
        assert key in bench, f"Missing benchmark {key}"
    return (e1_lo, e1_hi, e2_lo, e2_hi, c_lo, c_hi), [bench[k] for k in expected], expected


def render_lean(cone_tuple, bench_vals, expected) -> str:
    e1_lo, e1_hi, e2_lo, e2_hi, c_lo, c_hi = cone_tuple
    bench_lines = "\n".join(
        f"    cDiracUpperNum < {val}" + (" ∧" if i + 1 < len(expected) else "") + f"  -- {name}"
        for i, (name, val) in enumerate(zip(expected, bench_vals))
    )
    return f"""import DiracConicalRatio.Basic

/-!
Ordered-field interval arithmetic audit lemmas and exact rational verification of the
certified conical bounds `E_1(|x|)`, `E_2(|x|)`, `C_Dirac`, and benchmark strict
inequalities (`x^2`, `x^4`, `|x| + x^2`, `(|x| - 1)_+`) generated directly from the
hexadecimal endpoints in `results/cert_dirac_cone.txt` via `code/gen_lean_interval_audit.py`.
-/
namespace DiracConicalRatio
open Lean.Grind

section
variable {{R : Type}} [OF R]

/-- Outward interval division enclosure:
if `0 < nlo ≤ num ≤ nhi` and `0 < dlo ≤ den ≤ dhi`, then
`nlo / dhi ≤ num / den ≤ nhi / dlo`. -/
theorem interval_div_enclosure {{nlo num nhi dlo den dhi : R}}
    (hnlo : 0 < nlo) (hnl : nlo ≤ num) (hnh : num ≤ nhi)
    (hdlo : 0 < dlo) (hdl : dlo ≤ den) (hdh : den ≤ dhi) :
    nlo / dhi ≤ num / den ∧ num / den ≤ nhi / dlo := by
  have hden_pos : 0 < den := by grind
  have hdhi_pos : 0 < dhi := by grind
  have hinv_den : 0 < den⁻¹ := inv_pos hden_pos
  have hinv_dlo : 0 < dlo⁻¹ := inv_pos hdlo
  have hinv_dhi : 0 < dhi⁻¹ := inv_pos hdhi_pos
  have hinv1 : dhi⁻¹ ≤ den⁻¹ := by
    have hprod_pos : 0 ≤ den⁻¹ * dhi⁻¹ := mul_nonneg (by grind) (by grind)
    have hmul : (den * (den⁻¹ * dhi⁻¹)) ≤ (dhi * (den⁻¹ * dhi⁻¹)) :=
      mul_le_mul_of_nonneg_right hprod_pos hdh
    have hne_den : den ≠ 0 := by grind
    have hne_dhi : dhi ≠ 0 := by grind
    have hi1 : den * den⁻¹ = 1 := Field.mul_inv_cancel hne_den
    have hi2 : dhi * dhi⁻¹ = 1 := Field.mul_inv_cancel hne_dhi
    grind
  have hinv2 : den⁻¹ ≤ dlo⁻¹ := by
    have hprod_pos : 0 ≤ dlo⁻¹ * den⁻¹ := mul_nonneg (by grind) (by grind)
    have hmul : (dlo * (dlo⁻¹ * den⁻¹)) ≤ (den * (dlo⁻¹ * den⁻¹)) :=
      mul_le_mul_of_nonneg_right hprod_pos hdl
    have hne_dlo : dlo ≠ 0 := by grind
    have hne_den : den ≠ 0 := by grind
    have hi1 : dlo * dlo⁻¹ = 1 := Field.mul_inv_cancel hne_dlo
    have hi2 : den * den⁻¹ = 1 := Field.mul_inv_cancel hne_den
    grind
  have hd_nlo : nlo / dhi = nlo * dhi⁻¹ := by grind
  have hd_num : num / den = num * den⁻¹ := by grind
  have hd_nhi : nhi / dlo = nhi * dlo⁻¹ := by grind
  constructor
  · have hm1 : nlo * dhi⁻¹ ≤ nlo * den⁻¹ := mul_le_mul_of_nonneg_left (by grind) hinv1
    have hm2 : nlo * den⁻¹ ≤ num * den⁻¹ := mul_le_mul_of_nonneg_right (by grind) hnl
    grind
  · have hm1 : num * den⁻¹ ≤ nhi * den⁻¹ := mul_le_mul_of_nonneg_right (by grind) hnh
    have hm2 : nhi * den⁻¹ ≤ nhi * dlo⁻¹ := mul_le_mul_of_nonneg_left (by grind) hinv2
    grind

/-- Strict benchmark separation from certified interval enclosures:
if `C ≤ Chi`, `Chi < bench_lo`, and `bench_lo ≤ bench`, then `C < bench`. -/
theorem ratio_strict_gt_of_enclosures {{C Chi bench_lo bench : R}}
    (hC : C ≤ Chi) (hsep : Chi < bench_lo) (hb : bench_lo ≤ bench) :
    C < bench := by
  grind

end

/-! ### Exact rational bounds from `results/cert_dirac_cone.txt` (`E_1, E_2` scaled by `10^15`; ratios scaled by `10^12`) -/

def coneDen : Nat := 1000000000000
def coneEigDen : Nat := 1000000000000000

def e1ConeLowerNum : Nat := {e1_lo}
def e1ConeUpperNum : Nat := {e1_hi}
def e2ConeLowerNum : Nat := {e2_lo}
def e2ConeUpperNum : Nat := {e2_hi}
def cDiracLowerNum : Nat := {c_lo}
def cDiracUpperNum : Nat := {c_hi}

def cDiracLowerRat : Rat := (cDiracLowerNum : Rat) / (coneDen : Rat)
def cDiracUpperRat : Rat := (cDiracUpperNum : Rat) / (coneDen : Rat)

/-- Certified enclosure consistency: `2 < cDiracLowerRat`, `cDiracLowerRat <= e2_lo / e1_hi`,
and `e2_hi / e1_lo <= cDiracUpperRat` (the common `10^15` denominator cancels in cross-multiplication). -/
theorem dirac_cone_above_two :
    2 * coneDen < cDiracLowerNum ∧
    cDiracLowerNum * e1ConeUpperNum ≤ e2ConeLowerNum * coneDen ∧
    e2ConeUpperNum * coneDen ≤ cDiracUpperNum * e1ConeLowerNum := by
  decide

/-- Certified strict separation of `x^2`, `x^4`, `|x| + x^2`, and `(|x| - 1)_+`
benchmark ratios strictly above `C_Dirac` (using `floor(lo * 10^12)` from exact hex endpoints). -/
theorem dirac_benchmarks_strict_above_cone :
{bench_lines}
    := by
  decide

end DiracConicalRatio
"""


def main():
    root = Path(__file__).resolve().parent.parent
    cert_path = root / "results" / "cert_dirac_cone.txt"
    lean_path = root / "lean" / "DiracConicalRatio" / "IntervalAudit.lean"
    cone_tuple, bench_vals, expected = parse_receipt(cert_path)
    lean_src = render_lean(cone_tuple, bench_vals, expected)
    lean_path.write_text(lean_src, encoding="utf-8")
    print(f"Generated {lean_path} from {cert_path} ({len(bench_vals)} benchmark intervals).")


if __name__ == "__main__":
    main()
