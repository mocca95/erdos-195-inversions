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
