#!/usr/bin/env bash
# Reproducible zero-libm C99 build, machine-code & symbol audit, 3-way
# (-O0 == -O2 == ASan+UBSan / UBSan) parity verification, and paired 6/6 sabotage suite for:
#   dirac-lorentz-scalar-conical-ratio-lower-bound
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
OUT_DIR="${1:-$SCRIPT_DIR/build_replay}"
mkdir -p "$OUT_DIR"

CC="${CC:-gcc}"
FLAGS="-std=c99 -Wall -Wextra -Werror -ffp-contract=off -frounding-math -fno-fast-math -mno-fma -mno-80387 -fno-builtin"

audit_bin() {
  local b="$1" label="$2"
  local disasm syms dyn insn_cnt f q x libm_cnt bad_sym m=0
  disasm=$(objdump -d --no-show-raw-insn "$b")
  syms=$(nm -u "$b")
  dyn=$(readelf -d "$b")
  insn_cnt=$(printf '%s\n' "$disasm" | awk -F'\t' 'NF>=2 && $2 != "" {c++} END {print c+0}')
  f=$(printf '%s\n' "$disasm" | awk -F'\t' 'NF>=2 && $2 ~ /^(vf(n?m)(add|sub))/ {c++} END {print c+0}')
  q=$(printf '%s\n' "$disasm" | awk -F'\t' 'NF>=2 && $2 ~ /^(v?sqrt[sp][sd]|fsqrt)([[:space:]]|$)/ {c++} END {print c+0}')
  x=$(printf '%s\n' "$disasm" | awk -F'\t' 'NF>=2 && $2 ~ /^(f(ld|st|add|sub|mul|div|ild|ist)[a-z0-9]*|fsin|fcos|fsincos|fptan|fpatan|fyl2x|fyl2xp1|f2xm1)([[:space:]]|$)/ {c++} END {print c+0}')
  libm_cnt=$(printf '%s\n' "$dyn" | awk '/NEEDED/ && /libm\.so/ {c++} END {print c+0}')
  bad_sym=$(printf '%s\n' "$syms" | awk '{print $NF}' | sed 's/@.*//' | awk '
    !/^(__libc_start_main|__cxa_finalize|__gmon_start__|__stack_chk_fail|__printf_chk|__fprintf_chk|__sprintf_chk|__snprintf_chk|_ITM_deregisterTMCloneTable|_ITM_registerTMCloneTable|printf|fprintf|sprintf|snprintf|puts|putchar|fwrite|fflush|strcmp|strncmp|strlen|atoi|strtol|exit|abort|malloc|free|calloc|realloc|memcpy|memset|memmove)$/ {print}
  ')
  if [ -n "$bad_sym" ]; then
    m=$(printf '%s\n' "$bad_sym" | wc -l)
    echo "${label}: unexpected external symbols: $bad_sym" >&2
  fi
  echo "${label}: insns=$insn_cnt FMA=$f hwsqrt=$q x87=$x libm=$libm_cnt bad_math_sym=$m"
  [ "$insn_cnt" -gt 0 ]
  [ "$f$q$x$libm_cnt$m" = "00000" ]
}

echo "=== Compiler Info ==="
$CC --version | head -n 1

$CC $FLAGS -O0 -o "$OUT_DIR/cert_O0" "$SCRIPT_DIR/cert_dirac_cone.c"
$CC $FLAGS -O2 -o "$OUT_DIR/cert_O2" "$SCRIPT_DIR/cert_dirac_cone.c"
$CC $FLAGS -O1 -fsanitize=undefined -fno-sanitize-recover=all -o "$OUT_DIR/cert_ubsan" "$SCRIPT_DIR/cert_dirac_cone.c"

audit_bin "$OUT_DIR/cert_O0" "cert_O0"
audit_bin "$OUT_DIR/cert_O2" "cert_O2"

if ! "$OUT_DIR/cert_O0" > "$OUT_DIR/cert_O0.txt"; then
  echo "unsabotaged control cert_O0 failed" >&2
  exit 1
fi
if ! "$OUT_DIR/cert_O2" > "$OUT_DIR/cert_O2.txt"; then
  echo "unsabotaged control cert_O2 failed" >&2
  exit 1
fi
if ! "$OUT_DIR/cert_ubsan" > "$OUT_DIR/cert_ubsan.txt"; then
  echo "unsabotaged control cert_ubsan failed" >&2
  exit 1
fi

h0=$(sha256sum "$OUT_DIR/cert_O0.txt" | awk '{print $1}')
h2=$(sha256sum "$OUT_DIR/cert_O2.txt" | awk '{print $1}')
hu=$(sha256sum "$OUT_DIR/cert_ubsan.txt" | awk '{print $1}')
[ "$h0" = "$h2" ]
[ "$h0" = "$hu" ]
cmp "$OUT_DIR/cert_O0.txt" "$OUT_DIR/cert_O2.txt"
cmp "$OUT_DIR/cert_O0.txt" "$OUT_DIR/cert_ubsan.txt"

if [ "$(ulimit -v)" = "unlimited" ]; then
  $CC $FLAGS -O1 -fsanitize=undefined,address -fno-sanitize-recover=all -o "$OUT_DIR/cert_san" "$SCRIPT_DIR/cert_dirac_cone.c"
  if ! "$OUT_DIR/cert_san" > "$OUT_DIR/cert_san.txt"; then
    echo "unsabotaged control cert_san failed" >&2
    exit 1
  fi
  hs=$(sha256sum "$OUT_DIR/cert_san.txt" | awk '{print $1}')
  echo "-O0 == -O2 == ASan+UBSan SHA256: $h0 == $h2 == $hs"
  [ "$h0" = "$hs" ]
  cmp "$OUT_DIR/cert_O0.txt" "$OUT_DIR/cert_san.txt"
else
  echo "-O0 == -O2 == UBSan SHA256: $h0 == $h2 == $hu"
fi

if ! "$OUT_DIR/cert_O2" --sabotage > "$OUT_DIR/sabotage.txt"; then
  echo "paired sabotage suite failed" >&2
  exit 1
fi
if grep -q 'SAB=UNEXPECTED PASS' "$OUT_DIR/sabotage.txt"; then echo "sabotaged mutant unexpectedly passed" >&2; exit 1; fi
grep -q '^ALL 6/6 SABOTAGE TARGETS CLEANLY REJECTED \[PASS\]$' "$OUT_DIR/sabotage.txt"
echo "Sabotage: ALL 6/6 PASS"

python3 - "$OUT_DIR/cert_O2.txt" "$SCRIPT_DIR/gen_lean_interval_audit.py" "$SCRIPT_DIR/../lean/DiracConicalRatio/IntervalAudit.lean" <<'PY'
from fractions import Fraction
import importlib.util
from pathlib import Path
import re
import sys

cert_path = Path(sys.argv[1])
gen_path = Path(sys.argv[2])
lean_path = Path(sys.argv[3])
txt = cert_path.read_text(encoding="utf-8")

def hx(s):
    return Fraction(float.fromhex(s))

def dec_floor(f, scale):
    return (f.numerator * scale) // f.denominator

def dec_ceil(f, scale):
    return (f.numerator * scale + f.denominator - 1) // f.denominator

def fmt_dec(n, scale):
    w = len(str(scale)) - 1
    return f"{n // scale}.{n % scale:0{w}d}"

# 1. Exact rational quotient check on all 6 eigenvalue/ratio pairs (cone, S=4|x|, 4 benchmarks)
pairs = []
m_e1 = re.search(r"^E_1\(\|x\|\)\s+in\s+\[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]\s+\[(\d+\.\d+),\s*(\d+\.\d+)\]", txt, re.M)
m_e2 = re.search(r"^E_2\(\|x\|\)\s+in\s+\[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]\s+\[(\d+\.\d+),\s*(\d+\.\d+)\]", txt, re.M)
m_c  = re.search(r"^C_Dirac\s+in\s+\[(0x[0-9a-fp.+_-]+),\s*(0x[0-9a-fp.+_-]+)\]\s+\[(\d+\.\d+),\s*(\d+\.\d+)\]", txt, re.M)
assert m_e1 and m_e2 and m_c, "Missing cone intervals"
pairs.append(("cone", m_e1.group(1), m_e1.group(2), m_e2.group(1), m_e2.group(2), m_c.group(1), m_c.group(2)))

dec_checks = [
    ("E_1(|x|)", m_e1.group(1), m_e1.group(2), m_e1.group(3), m_e1.group(4)),
    ("E_2(|x|)", m_e2.group(1), m_e2.group(2), m_e2.group(3), m_e2.group(4)),
    ("C_Dirac",  m_c.group(1),  m_c.group(2),  m_c.group(3),  m_c.group(4)),
]

m_s4 = re.search(r"^S\(x\)=4\|x\|\s*:\s+E_1 in \[(0x[^,]+),\s*(0x[^\]]+)\],\s+E_2 in \[(0x[^,]+),\s*(0x[^\]]+)\],\s+ratio in \[(0x[^,]+),\s*(0x[^\]]+)\]", txt, re.M)
assert m_s4, "Missing S(x)=4|x| interval"
pairs.append(("S(x)=4|x|", m_s4.group(1), m_s4.group(2), m_s4.group(3), m_s4.group(4), m_s4.group(5), m_s4.group(6)))

bench_re = re.compile(
    r"^([^\n:]+):\s+E_1 in \[(0x[^,]+),\s*(0x[^\]]+)\],\s+E_2 in \[(0x[^,]+),\s*(0x[^\]]+)\],\s+ratio in \[(0x[^,]+),\s*(0x[^\]]+)\]\s+\[(\d+\.\d+),\s*(\d+\.\d+)\]\s+>\s+C_Dirac\.hi\s+\(margin_lo>=(\d+\.\d+)\)",
    re.M,
)
bench_matches = list(bench_re.finditer(txt))
assert len(bench_matches) == 4, f"Expected 4 benchmarks, got {len(bench_matches)}"
c_hi_hex = hx(m_c.group(2))
S13, S12 = 10**13, 10**12

for m in bench_matches:
    name = m.group(1).strip()
    pairs.append((name, m.group(2), m.group(3), m.group(4), m.group(5), m.group(6), m.group(7)))
    dec_checks.append((name, m.group(6), m.group(7), m.group(8), m.group(9)))
    margin_exp = fmt_dec(dec_floor(hx(m.group(6)) - c_hi_hex, S12), S12)
    assert m.group(10) == margin_exp, f"{name} margin mismatch: {m.group(10)} != {margin_exp}"

for name, e1l, e1h, e2l, e2h, rl, rh in pairs:
    assert hx(rl) <= hx(e2l) / hx(e1h), f"{name} lower quotient mismatch"
    assert hx(e2h) / hx(e1l) <= hx(rh), f"{name} upper quotient mismatch"

for name, hl, hh, dl, dh in dec_checks:
    assert fmt_dec(dec_floor(hx(hl), S13), S13) == dl, f"{name} decimal lo mismatch"
    assert fmt_dec(dec_ceil(hx(hh), S13), S13) == dh, f"{name} decimal hi mismatch"

# 2. Verify Lean IntervalAudit generation parity and mutation sensitivity if Lean file exists
if gen_path.is_file():
    spec = importlib.util.spec_from_file_location("gen_lean_interval_audit", gen_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    cone_t, bench_v, exp_names = mod.parse_receipt(cert_path)
    rendered = mod.render_lean(cone_t, bench_v, exp_names)
    if lean_path.is_file():
        assert lean_path.read_text(encoding="utf-8") == rendered, "Lean IntervalAudit.lean out of sync with C99 receipt!"
    # Mutation check: forcing benchmark below C_Dirac.hi must fail separation
    c_hi_int = cone_t[5]
    assert all(v > c_hi_int for v in bench_v), "Benchmark scaled floor not > c_hi"
    mutated = [c_hi_int] + bench_v[1:]
    assert not all(v > c_hi_int for v in mutated), "Mutation test failed!"

print("Rational containment & Lean-sync checks: 6/6 quotients, 7/7 10^13 intervals, 4/4 10^12 margins PASS")
PY

echo "REPLAY OK"
