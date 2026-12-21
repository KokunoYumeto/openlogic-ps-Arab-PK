# منځنے منطق
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: il-screen-ps.pdf il-print-ps.pdf il-print-cover-ps.pdf index.html

print: il-print-ps.pdf il-print-cover-ps.pdf

# the cover reads the number of pages of the print version
il-print-cover-ps.pdf: il-print-ps.pdf

%-ps.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html il-screen-ps.pdf
	convert il-screen-ps.pdf[0] il.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c il-screen.tex il-print.tex il-print-cover.tex
