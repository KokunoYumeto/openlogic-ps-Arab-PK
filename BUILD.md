# Open Logic — پښتو / Pashto (`v1.2.0-olp-a699128f`)

<!-- olp-26.12-build:begin -->
## Open Logic 26.12 (`a699128f`) — جوړول / Build

دا زېرمتون د اصلي OpenLogic (`a699128f`) په `locale/ps` پوښۍ کښې کېږدئ او لاندې امرونه په `locale/ps` کښې وچلوئ. Place this repository inside upstream OpenLogic (commit `a699128f`) as `OpenLogic/locale/ps` and run these commands in `locale/ps`:

```sh
latexmk open-logic-complete          # open-logic-complete-ps.pdf (01-open-logic-ps-complete-a699128f.pdf)
latexmk open-logic-debug             # open-logic-debug-ps.pdf
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

## Requirements
- Full TeX Live installation (`xelatex`, `latexmk`, `bibtex`, `memoir`, `babel`, `fontspec`, `subfiles`, `amsmath`, `amssymb`, `array`, `cleveref`, `ntheorem`, `thmtools`, `tikz`, `bussproofs`, `prooftrees`, `natbib`, `needspace`, `mathpazo`, TeX Gyre Pagella/Heros/Cursor).
- Amiri font family (`Amiri-Regular.ttf`, `Amiri-Bold.ttf`, `Amiri-Italic.ttf`, `Amiri-BoldItalic.ttf`; SIL Open Font License 1.1; loaded by `open-logic-layout-preamble.tex` and `open-logic-config.sty`).
- Python 3.11+ with `python3 -m pip install -r requirements-native-links.txt` for native PDF link coverage (`tools/olp_xdv_links.py`; see `README.md`).
<!-- olp-26.12-build:end -->

## د خپرونې دوتنې / Release files

په خپرونه کښې بشپړ پښتو کتاب او د سرچينو بسته شته۔ د تېروتنو د موندنې نسخه، د سټونو څپرکی او د بنسټونو برخه د کتنې لپاره جلا جوړېږي۔

The release contains the complete Pashto PDF and the source archive. The debug reader, the sets chapter and the basics section are additional build checks. Their local outputs are `open-logic-debug-ps.pdf`, `sets-ps.pdf` and `basics-ps.pdf`. See [the README](README.md) for the source revision and translation credits.
