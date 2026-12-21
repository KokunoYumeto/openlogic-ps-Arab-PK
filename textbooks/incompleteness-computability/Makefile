# ناتکميلي او محاسبه کېدنه
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: ic-screen-ps.pdf ic-print-ps.pdf ic-print-cover-ps.pdf index.html

print: ic-print-ps.pdf ic-print-cover-ps.pdf

# the cover reads the number of pages of the print version
ic-print-cover-ps.pdf: ic-print-ps.pdf

%-ps.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html ic-screen-ps.pdf
	convert ic-screen-ps.pdf[0] ic.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c ic-screen.tex ic-print.tex ic-print-cover.tex
