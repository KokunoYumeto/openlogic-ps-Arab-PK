# Open Logic — پښتو

<!-- olp-release:begin -->
## اوسنۍ خپرونه / Current release: [`v1.2.0-olp-a699128f`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v1.2.0-olp-a699128f)

- `01-open-logic-ps-complete-a699128f.pdf` — بشپړ پښتو متن / complete Pashto text (`latexmk open-logic-complete` → `open-logic-complete-ps.pdf`)
- `02-open-logic-ps-source-a699128f.zip` — د دې خپرونې بشپړ زېرمتون / this release's complete repository
- `SHA256SUMS.txt` — SHA-256

د پخوانۍ خپرونې [`v1.1.2`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v1.1.2) فایلونه (له EPUB او بشپړ LaTeX سره) په هماغه خپرونه کښې پاتې دي. The files of the earlier release [`v1.1.2`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/releases/tag/v1.1.2), including its cumulative LaTeX and EPUB, remain available in that release.
<!-- olp-release:end -->


## جوړول او سمون

دا پښتو نسخه د اوپن لاجک پروژې د منل شوي انګرېزي متن (`a699128f`) ټول ۷۲۲ واحدونه رانغاړي۔ د انګرېزي متن ۲۴ وړانديز شوي سمونونه چې لا د اصلي پروژې تر کتنې لاندې دي، په `PROPOSED_CORRECTIONS_CARRIED.tsv` کښې لست شوي دي۔

د انګرېزي متن ليکوالان د اوپن لاجک پروژې ونډه‌وال دي۔ د پښتو ژباړې ۱–۳۱۱ واحدونه GPT-5.6 Sol in OpenAI Codex at reasoning effort ultra ژباړلي دي۔ د ۳۱۲–۶۰۸ واحدونو ژباړه GPT-6 Sol in OpenAI Codex at reasoning effort ultra کړې ده۔ د ۶۰۹–۷۲۲ واحدونو ژباړه او د پخواني متن بياکتنه GPT-6.1 Sol in OpenAI Codex at reasoning effort ultra کړې ده۔ د ۲۰۲۶ کال د نومبر بدلونونه، د بڼې لېږد، د پي ډي اېف د تړنو کار او لارښودونه GPT-6 Astra (ChatGPT Pro mode) برابر کړي دي۔ د پخواني کار همغږي، يوځاے کول او کتنه Claude Opus 5.5 (Anthropic) at effort max کړې ده۔ د a699128f لومړنے سمون، له ښي نه کيڼ لوري ته د ليکدود سمونونه او د خپرونې لومړنۍ بسته Gemini 4 Neon (Google) at extra high effort چمتو کړې ده۔ GPT-6 Astra (ChatGPT Pro mode) له منل شوي انګرېزي متن سره پرتله کړې، توپير لرونکې برخې ئې بېرته ورسره برابرې کړې او اوسنۍ خپرونه ئې چمتو کړې ده۔ دا د مصنوعي ځيرکتيا ژباړه ده۔ د انسان يا د پښتو د مورنۍ ژبې د ويونکي د خپلواکې کتنې ادعا نۀ کېږي۔

دا زېرمتون د OpenLogic په locale/ps کې کلون کړئ. لاندې امرونه بشپړ متن، د تېروتنو د موندنې نسخه او د سټونو څپرکی او د هغه د بنسټونو برخه جوړوي. د content/ د فایلونو د سمون لپاره د بدلون غوښتنه واستوئ. د اصطلاحاتو لپاره TERMS.tsv وګورئ او د «د X اصطلاح باید Y وژباړل شي» تر سرلیک لاندې وړاندیز ثبت کړئ.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```


# Open Logic — Pashto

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

Photographs in `assets/photos/` are not covered by CC BY 4.0. Their terms, and the permission under which this edition prints them with their credits, are in [assets/photos/README.md](assets/photos/README.md) and in the README of each photograph.

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

New documentation: CC BY 4.0.


## د پایلې دوتنې / Output filenames (26.12)

- `open-logic-complete-ps.pdf`
- `open-logic-debug-ps.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-ps.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.

## د PDF د تړنو جوړول

د لاندې `latexmk` امرونو لپاره Python 3.11 یا نوې نسخه پکار ده. د دې زېرمتون په اصلي پوښۍ کې `python3 -m pip install -r requirements-native-links.txt` وچلوئ. که Python بل اجرایي نوم یا ځای ولري، `PYTHON` هماغه اجرایي فایل ته وټاکئ.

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
