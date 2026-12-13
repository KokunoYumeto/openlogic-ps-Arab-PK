# Open Logic — Pashto

<!-- olp-release:begin -->
## Current release: [`v1.2.0-olp-a699128f`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v1.2.0-olp-a699128f)

- `01-open-logic-ps-complete-a699128f.pdf` — complete Pashto text (`latexmk open-logic-complete` → `open-logic-complete-ps.pdf`)
- `02-open-logic-ps-source-a699128f.zip` — this release's complete repository
- `SHA256SUMS.txt` — SHA-256

The files of the earlier release [`v1.1.2`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v1.1.2), including its cumulative LaTeX and EPUB, remain available in that release.
<!-- olp-release:end -->


Check out upstream OpenLogic at `a699128f`, then clone this repository as `OpenLogic/locale/ps`. Start the following commands in `locale/ps`. The root `latexmkrc` selects xelatex. A command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. This edition is synchronized to the accepted upstream English baseline `a699128f` (`722/722` units). The 24 proposed corrections to the English still under upstream review are listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

The Open Logic Project contributors wrote the English text. GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra translated units 1–311 into Pashto. GPT-6 Sol in OpenAI Codex at reasoning effort ultra translated units 312–608. GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra translated units 609–722 and revised earlier material. GPT-6 Astra (ChatGPT Pro mode) carried out the November 2026 synchronization, layout migration, native PDF link work and documentation. Claude Opus 5.5 (Anthropic) at effort max coordinated, integrated and reviewed the earlier work. Gemini 4 Neon (Google) at extra high effort prepared the initial update to a699128f, right-to-left typesetting fixes and release package. GPT-6 Astra (ChatGPT Pro mode) checked the accepted English, restored divergent passages and prepared the current release. This is an AI translation. No independent human or native-speaker review is claimed.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README.en.md](edition/README.en.original.md)
- [README.md](edition/README.original.md)
- [README.ps-Arab-PK.md](edition/README.ps-Arab-PK.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Historical migration record](README_MIGRATION.json)

[Published editions](EDITIONS.tsv)

[LICENSE.md](LICENSE.md)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

New documentation: CC BY 4.0.


## د پایلې دوتنې / Output filenames (26.12)

- `open-logic-complete-ps.pdf`
- `open-logic-debug-ps.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-ps.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.

## Native PDF link coverage

The documented `latexmk` commands use Python 3.11 or later to keep each PDF
link aligned with its linked text or graphic. From this repository's root,
install the pinned Python dependencies into the interpreter used for building:

```sh
python3 -m pip install -r requirements-native-links.txt
```

Set `PYTHON` to that interpreter's executable when it is not `python3`.
The build writes `<source>-<language>.olp-links.json.gz` beside each PDF.
It records the converter and helper hashes, the exact source XDV, link scopes,
glyph and graphic coverage, and the complete page-preservation checks.
The converter stops with an explicit finding when a coverage proof remains open.
The existing `latexmk` commands also apply when started in a content subdirectory.
