.PHONY: all check independent paper experiments
CXX ?= c++
PYTHON ?= python3
ifeq ($(shell uname -s),Darwin)
CPPFLAGS += -isystem "$(shell xcrun --show-sdk-path)/usr/include/c++/v1"
endif
all: check independent experiments paper
check:
	$(PYTHON) -B -O verify.py pivot.rup.gz
independent: build/resolve
	gzip -dc pivot.rup.gz | build/resolve 135
build/resolve: resolve.cpp
	mkdir -p build
	$(CXX) $(CPPFLAGS) -std=c++17 -O2 -Wall -Wextra -pedantic $< -o $@
experiments:
	mkdir -p build
	$(PYTHON) -B experiments.py >build/results.txt
	diff -u checks.txt build/results.txt
paper:
	mkdir -p build output/pdf
	SOURCE_DATE_EPOCH=1798066800 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build paper.tex >build/latex1.log
	SOURCE_DATE_EPOCH=1798066800 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build paper.tex >build/latex2.log
	cp build/paper.pdf output/pdf/paper.pdf

.PHONY: cuts cut-tests cut-paper
all: cuts
cuts: cut-tests cut-paper
cut-tests:
	mkdir -p build
	$(PYTHON) -B cut_tests.py >build/cut_results.txt
	diff -u cut_checks.txt build/cut_results.txt
cut-paper:
	mkdir -p build output/pdf
	SOURCE_DATE_EPOCH=1798243200 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build cuts.tex >build/cuts1.log
	SOURCE_DATE_EPOCH=1798243200 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build cuts.tex >build/cuts2.log
	cp build/cuts.pdf output/pdf/cuts.pdf

.PHONY: nested nested-cert nested-tests nested-paper
all: nested
nested: nested-cert nested-tests nested-paper
nested-cert: build/nested_resolve
	$(PYTHON) -B -O nested_verify.py nested.rup.gz
	gzip -dc nested.rup.gz | build/nested_resolve
build/nested_resolve: nested_resolve.cpp
	mkdir -p build
	$(CXX) $(CPPFLAGS) -std=c++17 -O2 -Wall -Wextra -pedantic $< -o $@
nested-tests: build/nested_resolve
	$(PYTHON) -B nested_tests.py >build/nested_results.txt
	diff -u nested_checks.txt build/nested_results.txt
nested-paper:
	mkdir -p build output/pdf
	SOURCE_DATE_EPOCH=1798297200 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build nested.tex >build/nested1.log
	SOURCE_DATE_EPOCH=1798297200 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build nested.tex >build/nested2.log
	cp build/nested.pdf output/pdf/nested.pdf

.PHONY: reflection reflection-tests reflection-paper
all: reflection
reflection: reflection-tests reflection-paper
reflection-tests:
	mkdir -p build
	$(PYTHON) -B reflection_tests.py >build/reflection_results.txt
	diff -u reflection_checks.txt build/reflection_results.txt
reflection-paper:
	mkdir -p build output/pdf
	SOURCE_DATE_EPOCH=1798306200 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build reflection.tex >build/reflection1.log
	SOURCE_DATE_EPOCH=1798306200 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build reflection.tex >build/reflection2.log
	cp build/reflection.pdf output/pdf/reflection.pdf

.PHONY: centre centre-tests centre-paper
centre: centre-tests centre-paper
centre-tests:
	mkdir -p build
	$(PYTHON) -B centre_tests.py >build/centre_results.txt
	diff -u centre_checks.txt build/centre_results.txt
	$(PYTHON) -B opposing_tests.py >build/opposing_results.txt
	diff -u opposing_checks.txt build/opposing_results.txt
centre-paper:
	mkdir -p build output/pdf
	SOURCE_DATE_EPOCH=1798331700 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build centre.tex >build/centre1.log
	SOURCE_DATE_EPOCH=1798331700 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build centre.tex >build/centre2.log
	cp build/centre.pdf output/pdf/centre.pdf

.PHONY: walk walk-tests walk-paper walk-cert
walk: walk-tests walk-paper
walk-cert:
	$(PYTHON) -B certify.py
walk-tests: walk-cert
	mkdir -p build
	$(PYTHON) -B walk_tests.py >build/walk_results.txt
	diff -u walk_checks.txt build/walk_results.txt
walk-paper:
	mkdir -p build output/pdf
	SOURCE_DATE_EPOCH=1798355700 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build walk.tex >build/walk1.log
	SOURCE_DATE_EPOCH=1798355700 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build walk.tex >build/walk2.log
	cp build/walk.pdf output/pdf/walk.pdf

.PHONY: uniform uniform-tests uniform-paper
uniform: uniform-tests uniform-paper
uniform-tests:
	mkdir -p build
	$(PYTHON) -B uniform_rules.py >build/uniform_rules.txt
	diff -u uniform_rules.txt build/uniform_rules.txt
	$(PYTHON) -B uniform_tests.py >build/uniform_results.txt
	diff -u uniform_checks.txt build/uniform_results.txt
uniform-paper:
	mkdir -p build output/pdf
	SOURCE_DATE_EPOCH=1798358700 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build uniform.tex >build/uniform1.log
	SOURCE_DATE_EPOCH=1798358700 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build uniform.tex >build/uniform2.log
	cp build/uniform.pdf output/pdf/uniform.pdf

.PHONY: choices choices-tests choices-paper
choices: choices-tests choices-paper
choices-tests:
	mkdir -p build
	$(PYTHON) -B choices_tests.py >build/choices_results.txt
	diff -u choices_checks.txt build/choices_results.txt
choices-paper:
	mkdir -p build output/pdf
	SOURCE_DATE_EPOCH=1798359300 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build choices.tex >build/choices1.log
	SOURCE_DATE_EPOCH=1798359300 pdflatex -halt-on-error -interaction=nonstopmode -output-directory build choices.tex >build/choices2.log
	cp build/choices.pdf output/pdf/choices.pdf

.PHONY: profiles
profiles:
	mkdir -p build
	$(PYTHON) -B profiles/profile_checks.py >build/profile_results.txt
	diff -u profiles/profile_checks.txt build/profile_results.txt
	$(PYTHON) -B profiles/box_checks.py >build/box_results.txt
	diff -u profiles/box_checks.txt build/box_results.txt
	$(PYTHON) -B profiles/adjacent_checks.py >build/adjacent_results.txt
	diff -u profiles/adjacent_checks.txt build/adjacent_results.txt
	$(PYTHON) -B profiles/separated_checks.py >build/separated_results.txt
	diff -u profiles/separated_checks.txt build/separated_results.txt
	$(PYTHON) -B profiles/patterns_checks.py >build/patterns_results.txt
	diff -u profiles/patterns_checks.txt build/patterns_results.txt

.PHONY: blocks-tests
blocks-tests:
	mkdir -p build
	$(PYTHON) -B blocks/checks.py >build/blocks_results.txt
	diff -u blocks/checks.txt build/blocks_results.txt
	$(PYTHON) -B blocks/interleave_checks.py >build/interleave_results.txt
	diff -u blocks/interleave_checks.txt build/interleave_results.txt
	$(PYTHON) -B blocks/repair_checks.py >build/repair_results.txt
	diff -u blocks/repair_checks.txt build/repair_results.txt
	$(PYTHON) -B blocks/relocation_checks.py >build/relocation_results.txt
	diff -u blocks/relocation_checks.txt build/relocation_results.txt
	$(PYTHON) -B blocks/single_checks.py >build/single_results.txt
	diff -u blocks/single_checks.txt build/single_results.txt
	$(PYTHON) -B blocks/ray_checks.py >build/ray_results.txt
	diff -u blocks/ray_checks.txt build/ray_results.txt
	$(PYTHON) -B blocks/check_short.py >build/short_results.txt
	diff -u blocks/short_checks.txt build/short_results.txt
	$(PYTHON) -B blocks/finite_checks.py >build/finite_results.txt
	diff -u blocks/finite_checks.txt build/finite_results.txt
	$(PYTHON) -B blocks/tree_checks.py >build/tree_results.txt
	diff -u blocks/tree_checks.txt build/tree_results.txt
	$(PYTHON) -B blocks/windows_checks.py >build/windows_results.txt
	diff -u blocks/windows_checks.txt build/windows_results.txt

.PHONY: outward-tests
outward-tests: walk-cert
	mkdir -p build
	$(PYTHON) -B outward/outward_checks.py >build/outward_results.txt
	diff -u outward/outward_checks.txt build/outward_results.txt
	$(PYTHON) -B outward/sums_checks.py >build/sums_results.txt
	diff -u outward/sums_checks.txt build/sums_results.txt
