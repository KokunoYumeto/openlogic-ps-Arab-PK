# Open Logic Text in Pashto — Pakistan

[Read the PDF](readers/openlogic-ps-Arab-PK-complete.pdf) · [EPUB](readers/openlogic-ps-Arab-PK-complete.epub) · [Reader LaTeX](releases/openlogic-ps-Arab-PK-complete.tex) · [Editable source ZIP](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/download/v1.1.2/openlogic-ps-Arab-PK-complete-source.zip) · [پښتو](README.ps-Arab-PK.md)

This corrected, AI-translated edition covers all 722 source units of the Open Logic Text in Pakistani Pashto in Arabic script. It includes sets, relations and functions, proof methods, propositional and first-order logic, model theory, computability, Turing machines, incompleteness, second-order and nonclassical logics, set theory, proof theory, lambda calculus, and the history of logic and set theory. It includes definitions, examples, exercises, proofs, diagrams and a bibliography.

**Update of 30 November 2026 (v1.1.0):** the changes to the English source since the translation are carried into the Pashto text: the Open Logic Project's revisions up to [2e19d095](https://github.com/OpenLogicProject/OpenLogic/tree/2e19d0957dca5effe1e739efb13018573bbc41ce) (24 November 2026), which changed 71 units, and the 154 corrections of the English proposed upstream on 29 November 2026 from errors this collection's translations found (pull requests [451](https://github.com/OpenLogicProject/OpenLogic/pull/451)–[460](https://github.com/OpenLogicProject/OpenLogic/pull/460)); 370 units changed, nothing else. Carried over by GPT-6.0 Astra (OpenAI), ChatGPT Pro mode; integration, build and checks by Claude Opus 5.5 (Anthropic), effort max. Record: [`evidence/sync-20261130/`](evidence/sync-20261130/README.md). In v1.1.2 the EPUB is rebuilt from this text as well. v1.1.1 also corrects three older errors of the English that the Pashto text followed ([details](evidence/sync-20261130/ENGLISH_ERRATA_CARRIED.tsv)).

The original authors are the [Open Logic Project contributors](https://openlogicproject.org/people/). The translation follows [upstream revision 9620cc7](https://github.com/OpenLogicProject/OpenLogic/tree/9620cc73f9c8e0ad003c514a5d3748f29611c4c0). The text uses [Creative Commons Attribution 4.0 International](LICENSE.md), with component notices preserved in the source package. The reader includes mathematical diagrams and biographical text. Photograph provenance remains in the source package, with links to the credited images and their separate terms.

OpenAI Codex produced the Pashto translation and corrections. GPT-5.6 Sol produced units 1–311, GPT-6 Sol produced units 312–608, and GPT-6.1 Sol produced units 609–722 and revised earlier material. Each used Ultra reasoning.

The editable package includes the Pashto units, cumulative LaTeX, build tools, bibliography and figure inputs. Use the build guide inside the ZIP to reproduce the PDF and EPUB. The unchanged `bussproofs-extra` component uses the [LaTeX Project Public License 1.3 or later](https://www.latex-project.org/lppl/lppl-1-3c/). The [original package source](https://ctan.org/pkg/bussproofs-extra) is available through CTAN. Amiri ([OFL 1.1](https://github.com/aliftype/amiri/blob/main/OFL.txt)), Latin Modern ([GUST Font License](https://ctan.org/tex-archive/fonts/lm)), AMS and Computer Modern ([AMS Fonts](https://ctan.org/tex-archive/fonts/amsfonts)), and the [hfbright](https://ctan.org/pkg/hfbright), [St Mary Road](https://ctan.org/pkg/stmaryrd) and [TX Fonts](https://ctan.org/pkg/txfonts) math fonts retain their own licences.

[Reader and downloads](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v1.1.2) · [Translation catalogue](https://github.com/KokunoYumeto/OpenLogic-translations) · [GitHub editions](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases)

# Open Logic — Pashto

Clone upstream OpenLogic, then clone this repository as `OpenLogic/locale/ps`. Start the following commands in `locale/ps`. The root `latexmkrc` selects xelatex; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. The 2e19d095 English baseline hash records that commit; separately documented proposed corrections are part of the translation's provenance.

The original credits and licenses remain in this repository. This migration and its added documentation are AI-produced by GPT-6 Astra Pro in ChatGPT; the effort setting was not exposed. No human review is claimed.
