# سټونه، منطق، محاسبه
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: slc-screen-ps.pdf slc-print-ps.pdf slc-print-cover-ps.pdf index.html

print: slc-print-ps.pdf slc-print-cover-ps.pdf

# the cover reads the number of pages of the print version
slc-print-cover-ps.pdf: slc-print-ps.pdf

%-ps.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html slc-screen-ps.pdf
	convert slc-screen-ps.pdf[0] slc.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c slc-screen.tex slc-print.tex slc-print-cover.tex
