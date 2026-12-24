# Records of the full reading

Every file of this edition (777 files) was read against Richard Zach's English (the master branch of OpenLogicProject/OpenLogic, e96cf52b), sentence by sentence and formula by formula, by Claude Opus 5.5 (Anthropic) at effort max, from 2026-12-22 16:35 to 2026-12-23 03:22 UTC. The changes are in commit [`98663c6c`](https://github.com/KokunoYumeto/openlogic-ps-Arab-PK/commit/98663c6c) and later commits that name this reading. A row whose reason names another model was written by that model.

- `full_reading_changes.tsv`: one row for each change: the file, the line, the kind of change, the text before and after, and the reason, which quotes his English at that place. The kinds:
  - `less` (588): words of his that had been dropped, put back;
  - `more` (145): words he does not have, taken out;
  - `meaning` (347): the meaning corrected;
  - `grammar` (45): the grammar corrected;
  - `term` (1,017): a term of the edition's glossary corrected;
  - `ours` (57): a correction of ours that his master does not have, taken out (it stays in our separate list of proposed corrections).
- `full_reading_ledger.tsv`: one row for each file read: its paragraphs, its changes and the places where his own text has a slip. A later row for the same file counts it again after a later change.

Where his own text has a slip (684 places), the edition keeps his reading. These places are reported to him separately and are not listed here.

## Term pass

After the full reading, each point of the edition's term list (one sense of his English written in more than one way) was decided by Claude Opus 5.5 (Anthropic) at effort max on 23 December 2026: one form for each sense, read at every place against his English, with the source the form is taken from. The changes are in the commit that adds these files.

- `term_pass_decisions.tsv`: one row for each decision (66 rows; a point with several senses has a row for each): the sense of his English, the forms the edition had, the decision, the reason, the source and the places changed.
- `term_pass_changes.tsv`: one row for each change (4,235 rows, in 602 files): the file, the line, the kind, the text before and after, and the reason, which quotes his English at that place. The kinds:
  - `term` (3,671): a term set to the form decided for its sense;
  - `grammar` (551): the grammar around a changed term corrected;
  - `less` (7): words of his that had been dropped, put back;
  - `more` (3): words he does not have, taken out;
  - `meaning` (3).
- 31 of the rows (the guide pages, CITATION.cff and three photo credits, which the pass had not reached) were written by Claude Opus 5.5 at effort max, which gave those places the forms decided in the pass; their reasons say so.
- `TERMS.tsv` (in the top folder) has a column `source`: for each row the work its form is taken from, or `ours` where no source was found.

## Case forms

In the text the terms are tokens (`!!{formula}s` and so on), which print the word that the configuration sets, always in the direct form. 850 tokens that stand after د, له, په, پر or before a postposition, and need the oblique, were put into `\psOblique{...}` on 24 December 2026 by Claude Opus 5.6 (Anthropic) at effort max, with the headings. After په and پر a feminine noun in the singular keeps the direct form, as in the rest of the text (په ژبه کښې). The names that a reference prints have an oblique form too: `\refcase{oblique}` before `\olref` sets it for that reference (545 places). The other rows are 36 places of "ثابته" beside a feminine noun, four of "ثابت", the plural يادونې, nouns or د that stood twice, and single forms.

A second look on the same day, at the words beside the tokens and at the textbooks' own texts (introductions and summaries), gave 113 more places: 31 tokens and 22 references in the textbooks, three references to several chapters, the feminine بشپړه of a theory (21 places), other words in the wrong gender beside a token, and four headings.

- `case_forms_changes.tsv`: one row for each place (1,622 rows): the file, the line, and the text before and after, with one word on each side.
