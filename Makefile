C_FLAGS := -std=c99 -Wall -Wextra -Werror -ffp-contract=off -frounding-math -fno-fast-math -mno-fma -mno-80387 -fno-builtin
CC ?= gcc
PYTHON ?= python3
MDTEXPDF ?= mdtexpdf
PAPER_PDF := dirac-lorentz-scalar-conical-ratio-lower-bound.pdf
PUBLIC_INPUTS := README.md Makefile PROVENANCE.md paper.md $(PAPER_PDF) \
	intro/intro.md intro/intro.pdf intro/figures/fig1_dirac_well_overview.pdf \
	figures/make_figures.py figures/fig1_dirac_conical_and_spinors.pdf figures/fig2_homotopy_and_benchmarks.pdf \
	code/cert_dirac_cone.c code/mpmath_crosscheck.py code/replay.sh code/gen_lean_interval_audit.py code/c99_parity_record.txt \
	lean/AxiomsCheck.lean lean/DiracConicalRatio.lean lean/lakefile.toml lean/lean-toolchain lean/lake-manifest.json \
	lean/DiracConicalRatio/Basic.lean lean/DiracConicalRatio/SpinorVirial.lean \
	lean/DiracConicalRatio/ConeAlgebra.lean lean/DiracConicalRatio/IntervalAudit.lean \
	results/cert_dirac_cone.txt results/cert_sabotage.txt results/mpmath_crosscheck.txt \
	results/cert_gcc15.txt results/cert_gcc13.txt results/lean_check.txt results/boundary_scan.txt

.PHONY: all check mpmath sabotage figures pdf lean sums verify-sums clean

all: check sabotage mpmath figures pdf

check:
	@mkdir -p results
	bash code/replay.sh code/build_replay
	cp code/build_replay/cert_O2.txt results/cert_dirac_cone.txt
	cp code/build_replay/sabotage.txt results/cert_sabotage.txt

sabotage: check

mpmath:
	@mkdir -p results
	$(PYTHON) -I code/mpmath_crosscheck.py > results/mpmath_crosscheck.txt || { rm -f results/mpmath_crosscheck.txt; exit 1; }
	@tail -n 5 results/mpmath_crosscheck.txt

figures:
	$(PYTHON) -I figures/make_figures.py

pdf: $(PAPER_PDF) intro/intro.pdf

$(PAPER_PDF): paper.md $(wildcard figures/*.pdf)
	$(MDTEXPDF) convert --read-metadata $< $@

intro/intro.pdf: intro/intro.md $(wildcard intro/figures/*.pdf)
	cd intro && $(MDTEXPDF) convert --read-metadata intro.md intro.pdf

lean:
	cd lean && lake build && lake env lean AxiomsCheck.lean && lake env leanchecker DiracConicalRatio

sums:
	printf '%s\n' $(PUBLIC_INPUTS) | LC_ALL=C sort | xargs sha256sum > results/SHA256SUMS

verify-sums:
	sha256sum -c --quiet results/SHA256SUMS

clean:
	rm -f $(PAPER_PDF) intro/intro.pdf
