# Decisions made during synchronization

## D001 — Model and effort disclosure
The system identifies this model as GPT-6 Astra Pro but does not expose an effort label. We record “effort setting not exposed” rather than invent a setting.

## D002 — Existing mathematical corrections
Some translations already correct errors that their nominal English pin still contains. Preserve those corrections, record the actual evidence as `already so`, and explain literal checker deltas individually. Reintroducing an error to recreate the English sequence would violate the purpose of this task.

## D003 — Intermediate Hintikka misspelling
An upstream hunk changes Jaako to Jaakoo; C:29 corrects it to Jaakko. Where a translation already has Jaakko (including a correct localized form), keep it through both hunks and record both as already so. No intermediate erroneous spelling is introduced.

## D004 — Prose line wrapping and nonbreaking spaces
An English-only rewrap or typographic nonbreaking space has no semantic target when the translation has its own line wrapping and typography. Preserve edition layout, record the affected translated passage and mark English wording only. Mathematical display conversions and actual TeX structural changes are propagated.

## D005 — Removing obsolete editorial notices
Where an upstream hunk deletes an obsolete editorial notice, also remove a translator sentence whose sole function is to qualify that exact obsolete notice; retaining such a dependent qualification would leave an orphan assertion. No independent prose is removed.

## D006 — Localized text inside mathematics
The supplied checker compares whole math strings, including translated \text arguments. Formula edits preserve those localized arguments; checker disagreements arising solely from localization are explained with the relevant old/new mathematical token evidence. A changed English word inside \text still requires language review.

## D007 — Already correct equivalent notation
Where an edition already repaired an index, witness, or equivalent formula using its own consistent convention, preserve the convention if it expresses the correction. Document the correspondence and any checker delta. Do not apply blind repeated-variable replacements.

## D008 — Record storage and source exclusions
Derived review packets and full reconstructed English snapshots remain in scratch. Checkpoints contain edited units, records and original programs only; they exclude unchanged supplied files and source copies. Exact source excerpts necessary for propagation evidence appear within the requested records.

## D009 — Historical notes and corrected comments
Translation-only historical notes quote old errors as evidence; changing a quoted old formula would falsify that note. The engine masks sourcecorrection notes and requires explicit review of formulas in editorial environments. In contrast, an English correction to a source comment is within the requested hunk scope and is applied or explicitly resolved. Comments cannot be silently ignored when deciding completion.

## D010 — Chronological review and complete overrides
A provisional final draft can conceal an erroneous automatic replacement. Manual review reconstructs the translation immediately before the current hunk. A complete manual decision supplies every required mathematical and prose change for that hunk and bypasses its automatic pass. All substitutions must match a unique exact old passage, or an already-present unique new passage.

## D011 — Equivalent finite bounds and encodings
A pre-existing stronger finite bound is retained if it proves the same claim and includes all newly required cases. Graph encodings with separate model and depth indices may be retained in place of a four-place tuple relation if their explicit extension clauses preserve the same fixed model pair. The propagation row identifies the correspondence and scope of review.

## D012 — Directly dependent translator qualifications
When the changed source repairs exactly the defect discussed in a translator qualification, update that qualification so the text no longer asserts that the repaired defect remains. Preserve independent qualifications and unrelated editorial content. This is the minimal dependent change required to propagate the corrected passage coherently.

## D013 — Source hashes and derived terminology
Source citations identify the exact bytes hashed. A raw PDF or HTML hash is distinguished from a hash of captured retrieval JSON; the latter is not represented as a scan hash. A newly formed phrase assembled from attested words is marked derived, not attested as a whole. The glossary governs newly introduced terminology. Existing chapter-specific wording is preserved where no English change calls for a new rendering, under the instruction that untouched native sentences stay word for word; this does not authorize a new term contrary to a settled glossary entry. If the glossary distinguishes contexts, record the applicable entry and the local usage that identifies that context.

## D014 — Incomplete checkpoint records
Scheduled checkpoints preserve all written deliverables and honest progress. Unreviewed hunks and unresolved checker reports remain explicitly pending; output drafts may include provisional protected-token edits. A checkpoint is never described as final and does not end work. Final packaging is blocked until worklist, propagation, checker explanations and statement-event coverage are complete.


## D015 — Preserve mixed line endings, 2026-11-29

The source audit found 829 requested units with mixed LF/CRLF endings. Per-code counts are in records/line_ending_audit.json. The previous serializer selected CRLF whenever a file contained any CRLF, changing untouched LF lines and sometimes creating outputs whose only differences were line endings. The new preserve_lines.serialize_preserving_endings uses SequenceMatcher on normalized line contents. Equal lines retain their exact original endings; equally sized replacement blocks inherit corresponding original endings. Other replacements use the first replaced line’s ending, and insertions use the preceding line’s ending, then the following line if unavailable; fallback ties prefer preceding, with original majority and LF on a majority tie. The original final-newline presence is retained. This changes serialization only; normalized reviewed prose and formulas are unchanged. Five focused mixed-ending/EOF examples passed. All serialized outputs are regenerated by chronological replay; the final preservation gate verifies every unchanged line and expected serialized byte. No source file is changed.



## D016 — Occurrence identity before exact substitution
An exact, unique old string can still belong to a different proof case when the intended passage was repaired earlier in the translation. The alternatives are to accept the unique token match or to inspect the corresponding labelled/tagged branch. We inspect the actual branch and its mathematical role, then either scope the anchor to that branch or record already so. This withdrew provisional Indonesian/Javanese C120 implication and truth-lemma-reference substitutions; the separate correct conditional and witness-existence citations remain. Full findings and the all-twelve-edition comparisons are in the root and edition review records.

## D017 — Missing sparse English snapshots
The supplied checker raises FileNotFoundError for some requested snapshot paths absent from the sparse attachment. We retain the actual exception instead of reporting OK. The alternative would be to stop or fabricate a successful check. We reconstruct the exact English state from the supplied chronological hunks, record its provenance and SHA-256, compare formulas, labels and references in the actual unit manually, and additionally run the unchanged checker functions on that recovered text. Every residual discrepancy has its own explanation; reconstructed source texts remain outside the ZIP.

## D018 — Bibliography filenames and scope
C147 applies only to the three editions with their own bibliography. Javanese calls its own file jv-open-logic.bib while the corresponding English file is open-logic.bib. We preserve the edition filename and map it to the English path for comparison; we do not create a new English bibliography in the other editions or rename the Javanese one. Each of the seven applicable hunks is recorded for each of French, Hindi and Javanese. The final review caught an omitted Hindi bibliography output despite complete decisions, so the final gate now reconstructs every requested unit, including absent outputs, and requires all changed results to be present. It also caught a Hindi first-occurrence year edit that changed the Tarski1981 citation key instead of the year field. The key is restored and the year field alone becomes 1986. The bibliography key-preservation check and exact field-scoped record prevent recurrence; French and Javanese counterparts were inspected and were already correct.

## D019 — Historical claims and source evidence
Where the corrected historical assertion itself is doubtful, the alternatives are to transfer it mechanically, preserve the baseline with a documented erratum, or verify a primary source. The C145 Gentzen May 5 date was rejected after source review; the added date is omitted under the baseline rule, while an edition's pre-existing verified May 7 date is retained. The Cantor 1884 hospitalization was checked against Dauben's archival account and Deiser's author-hosted chronology and accepted; the apparent 1899 alternative is not treated as a new English erratum. Source records distinguish raw-document hashes from retrieval-record hashes and identify the pages or dated chronology entries used.

## D020 — Statement events and limits of checking
The full statement-span pass includes all definitions, theorems, lemmas, propositions, corollaries, proofs and exercises intersected by each English hunk or native edit, including nested statements. Exact labels and scoped ordinal mappings identify the native statement; ambiguities require an authored resolution. A mapping or a checker count is not a proof review. Events inherit the actual affected-passage review and report targeted translation/proof checks or background carry-through. No independent re-proof or TeX compilation is claimed where it was not performed. The final archive is blocked by incomplete propagation, missing explanations, unresolved statement coverage or failed preservation.

## D021 — Final versions after withdrawing provisional edits
Some checkpoint output units cease to differ from the original after a wrong provisional edit is withdrawn. The requirements to keep the final current deliverables and to omit unchanged attached files are applied together: the final archive includes the current changed units and the complete withdrawal/review records, and omits an output unit that is now byte-identical to the supplied original. It does not reintroduce an obsolete erroneous version merely because that version appeared in a checkpoint. Earlier immutable checkpoints remain available separately.

## D022 — Exact exported status vocabulary
Eighteen authored French/Turkish/Chinese records use the shorthand strings alreadyso or Englishwordingonly. Their decisions and empty native edit sets are unambiguous, but the requested table permits only four exact status values. The exporter maps those two aliases to already so and English wording only, retains the original ledger spellings as history, and lists every normalization in records/status_normalization.json. No native text, semantic decision or statement-review scope changes. The final gate rejects any other unrecognized completed status.

## D023 — Required changed outputs that match a different supplied source
The all-source hash scan found two required outputs whose corrected bytes coincide with a different attached file: Javanese's changed own bibliography equals the supplied corrected English bibliography, and the Indonesian many-valued sequent-calculus chapter file, after its required C116 chapter-comment fix, equals the already-correct Javanese input. Root read the complete native changes in both cases. The alternatives are to omit a required changed native file, introduce an unauthorized cosmetic change merely to break the hash match, or retain the required changed edition artifact. We retain it: exclusion of unchanged source copies is applied relative to the artifact's own native input, while independent source copies remain excluded. Each output differs from its own immutable original and passes exact chronological replay. The two exact output/original hashes and matching source paths are recorded in records/changed_output_source_coincidences.json; the packaging guard recognizes only those specifically reviewed cases. No extra English or Javanese source file is added to the archive.


## Detailed case records

The decisions below are the current authored case narratives. The precise path, change id, evidence and changed native text for each application are recorded in PROPAGATION.tsv and the named manual_decisions.jsonl files. Earlier checkpoint notes retained in records are explicitly historical. This combined file is regenerated from the current narratives before packaging.

### Root edition cases and final cross-edition findings

Source record: `records/root/decisions.md`.


# Root edition decisions and resumption

Worker: GPT-6 Astra Pro, effort setting not exposed. Editions id, jv, pnb.

All upstream and correction hunks through C154 have explicit review, including the delegated tail and Javanese C147 bibliography. The separate audit of all 807 automatically resolved edition/hunk rows is complete. Authoritative edits and evidence are in the root, root_auto and root_tail manual_decisions.jsonl files; root_manual.py reconstructs each chronological pre-hunk translation and validates exact anchors before recording edits. The final diagnostic reviewers also inspect occurrence identity and record any withdrawn provisional replacement.

## Recent substantive choices

- C77–79 preserve existing correct derivations and fresh-name conventions. The tableaux inconsistency argument in id/pnb now uses Cut rather than deleting formulas unsafely; the already-valid Javanese proof is retained.
- C78 introduces an English grammatical regression in natural-deduction/soundness-identity.tex. All three native introductions remain grammatical with the pre-correction sense. The commit/hunk and corrected wording are in english_errata_new.tsv.
- C80 distinguishes the chapter’s QR presentation from the separate universal-closure/MP presentation. Derivability uses a finite premise witness. The id/jv MP proof keeps its two separate finite supports and their union. The Javanese assignment-relative soundness proof and its stronger valid general corollaries are retained (D007); id/pnb adopt the sentence proof with uniform free-variable replacement by fresh constants.
- C81 preserves each edition’s closed-term notation for quotient carriers. All editions now have the missing biconditional truth-lemma case and exercise tags. Existing detailed quotient proofs are retained where they already establish equivalence, congruence, coverage and atomic identity.
- C83 preserves valid extensionality proofs restricted to the actual terms in the formula; those terms and subterms suffice for the atomic induction case. The defined-truth nested tag in id was already balanced, with punctuation placed inside the outer true branch. The jv/pnb missing inner false branches are repaired.
- C83 uses published terminology witnesses for Indonesian Skolemisasi and Javanese skolemisasi. The latter web page is only a word-use witness: its defective mathematical example is not adopted. Punjabi سکولم کاری is expressly derived, not attested, from the edition’s name and productive process-noun construction. Source citations, exact retrieved-content hash and scope are embedded in TERMS_USED input rows; no fetched source text is included in deliverables.
- C83–84 newly inserted universal-closure phrases reuse the C80 documented terminology. Native words for tautology follow the edition. The Punjabi no-free-parameters qualification is updated because the correction expressly permits parameters; its independent general explanation after separation is preserved (D012).
- C85 retains the Javanese/Punjabi placement of the nonempty-sort and function-result-sort conditions later in the same unit, and adds the missing explicit Javanese constant-sort condition.

## Earlier remaining-work note, now superseded

The automatic occurrence audit, delegated C136–154 tail, Javanese own bibliography and terminology reconciliation are complete. Punjabi's final diagnostic and statement review is complete. The Indonesian and Javanese reviewers refresh their final evidence after the occurrence corrections described below. Completion of this edition group does not waive the separate all-twelve-edition final gates.


## C86–89 decisions

- C87 preserves each valid k convention and local derivations. The retained-principal and falsity axioms are checked explicitly. The new identity-axiom terminology in Punjabi is derived from its atomic formula and axiom vocabulary; it is distinguished from equality. Uniform closed tautology phrases are marked derived, not attested.
- C87 distinguishes fixed-assignment propositional truth from quantified validity and preserves the valid Javanese proof. Primitive nonconstant connectives have rule pairs; falsity remains an axiom. Height counts inference edges. Minimal calculi keep a nonempty succedent and use negation as implication to falsity.
- C88 preserves rank-wise cut counts under inversion, freshens copied eigenvariables before substitution/weakening, supplies companion-premise weakening, and counts only surviving old cuts. Topmost reductions use proper subformula instances; proof height can grow while cut rank decreases.
- C88 interpolation distinguishes specified ambient languages from occurring symbols, abstracts distinct fresh constants simultaneously without capture, and uses completeness in the whole common language. Ambient-language descriptions are explicitly derived, not externally attested. The Punjabi capture description follows PNB-T155. Midsequent identity sequents are subproofs, the zero-quantifier case is explicit, and order is nonincreasing rather than invariant.
- C89 covers all spans of grafting definitions, propositions and proofs. The Javanese fresh/disjoint label convention is a valid stronger convention and is retained, with internal copied-label freshness added. New discharge vocabulary follows PNB-T094/T695/T696 and JV-T652/T658.
- C89 preserves correct pre-substitution C trees and repairs only the substituted existential-elimination tree. Regularization first renames discharged labels and chooses the highest dirty eigenvariable inference.
- C89 defines G2i with shared-succedent disjunction-left, carries every grafted context, and preserves valid alternative bottom-conclusion constructions. Javanese uses an extra Cut against bottom-left and handles vacuous classical discharge by left weakening before the classical construction; both are valid equivalents under D007. Complete manual overrides suppress invalid broad-hunk automatic token alignment.
- Further English context errors noticed in G3c axiom characterization and the Gamma_2 conclusion in Robinson exposition are reported without unauthorized edits to untouched translated clauses.

## C90–91 decisions through the normalization unit

- C90 selects the maximal cut with earliest first occurrence in the prescribed postorder, all minor branches before the major branch. Indonesian postorder is attested in an opened PENS teaching PDF with exact raw SHA and pages; Javanese and Punjabi descriptive names are explicitly derived, not attested. Copied subproofs contain no maximal-cut start; boundary cases and lexicographic rank/length decrease are checked.
- C90 freshens the two copies of existential eigenparameters and discharged labels independently, preserving globally open assumptions. Grafting affects only designated open occurrences; vacuous discharge may discard an unused graft.
- C90 branch replacement assigns distinct labels to separate globally open occurrences, recomputes contexts, preserves discharged binders, and contracts extra unlabelled antecedent copies afterward. Local valid Javanese explanations are retained.
- C90 translates normal intuitionistic proofs directly and gives the classical result separately via classical cut elimination and cut-free structural simulations. The directly dependent Javanese note is updated under D012.
- C90 leaves the translated conclusion empty for falsity; right weakening is used only to supply a bottom active formula in the first premise of implication-left. Existing valid Javanese empty-conclusion examples and Delta_A/Delta_D notation are retained under D007. The subformula property includes open assumptions, quantified-matrix instances with existing free parameters unchanged, and falsity.
- Two further English context faults in normalization/translations.tex were verified independently: the main-branch sentence needs i<n, and the conjunction discussion has adjacent includes/contains predicates. They are recorded by the Indic worker and merged into the central errata. Untouched native clauses are not silently changed.
- C91 distinguishes principal beta reduction from full proof conversions. The full weak-normalization theorem is transported from earlier natural-deduction normalization; the old Javanese diagnosis of the now-replaced rank proof is removed as directly dependent (D012). Independent well-typed scope and weak/strong distinction notes remain.
- C91 includes redexes copied from substitution arguments, freshens the abstraction binder, and uses the opposite summand annotation. Newman's lemma separates a terminating one-step relation from its reflexive-transitive closure. Valid Indonesian/Javanese infinite-descent uniqueness proofs are retained, with beta relation qualification, instead of replacing them with equivalent induction prose.
- Glossary review of new C90 prose corrected Punjabi succedent to تالی, antecedent to مقدم, weakening to کمزور کرنا, contraction to سکیڑنا, intuitionistic to وجدانیت پسند, and Javanese weakening to pelemahan. These corrections affect only this run's added prose.


## C92–110 decisions and audit corrections

- C92–93 preserve existing saturation/partial-isomorphism conventions and explicitly round the arithmetic midpoint down. An apparent b_(r-1) base-step defect was traced in the occurrence audit to a provisional C21 edit, not the original text. Complete C21 overrides now preserve Indonesian n+1=2r+2 with b_r and Punjabi n=2r+1 with b_r. The incorrect original-defect attribution in C93 has been retracted.
- C94–96 preserve equivalent model encodings and finite-support arguments under D007. Punjabi’s graph-coded amalgam over a shared K is retained; Indonesian/Javanese use disjoint-signature tagged domains where the local text requires the correction. Directly dependent qualifications are updated under D012.
- C97–98 retain the exact proof-coding guards, formula markers, definedness conditions, fresh variables and arities. Terminology was normalized against the glossaries: Indonesian saling asing, Javanese kemunculan subsuku, and Indonesian nilai yang ditentukan for a specified default value.
- C99 distinguishes head position, function-valued Rice data, and fresh fixed-point binders. Own configuration terminology is reused. Only the obsolete Indonesian no-exercises notice is removed where the source removes it.
- C100 preserves Javanese composition’s valid extension to the union alphabet; Indonesian/Punjabi state the equal-alphabet condition. Disciplined machines preserve defined outputs and divergence, without claiming all halting inputs remain identical. The blank-marker uniqueness and zero-length copier case are checked.
- C101–102 preserve a physically unique numerical-output marker, validate the complete finite input prefix including terminal blank, keep the retained-symbol constraint, and handle empty-input base cases. The Javanese on-demand blank extension and nonstroke invalid-output convention are valid alternatives. Its extra D/E duplication is removed only where the source correction supplies the intended construction.
- C103 states consistency, effective axiomatization, and sufficient arithmetic for the incompleteness results, plus derivability conditions for the second theorem. It distinguishes Gödel’s original omega-consistency argument from Rosser independence. Effective-axiomatization vocabulary follows the edition’s local decidability convention.
- C104 supplies positive CRT modulus assumptions, preserves valid alternate totalizations at zero, and checks representability markers and bounded-quantifier induction with truth constants. Local expanded chain formulas and proofs are kept where already valid.
- C105 restricts complement arguments to sentence codes with noncodes handled explicitly. Edits to S(n) are anchored so D_S(n) numeral arguments are not silently altered. Local correct total reductions are retained.
- C106 treats inconsistent-theory Rosser disagreement as possible and coding-dependent, compares Gödel numbers rather than proof lengths, and uses the provable consistency biconditional derived through P1/P2 instead of syntactic identity.
- C107–109 distinguish complements from disjoint sets, include the empty/no-cardinality-condition cases, impose fresh relation variables and fresh signature-replacement variables, and require unique power-set coding. Local restricted-injectivity Inf formulas and equivalent aleph1 characterizations are retained. Misbalanced groups and residual equality/false membership clauses are repaired without rewriting the whole local argument.
- C110 proves total component closure first and completes strict partial closure only after an independent computability equivalence argument. The decoder remains inside the successful search branch. Unsuccessful searches are justified by the normalizing leftmost strategy, not by one arbitrary infinite reduction. Andrew D. Ker’s Theorem3.2.3, printedpp35–36, was opened; the Indic source record supplies its raw PDF SHA. The Javanese existing Barendregt–Barendsen witness was also opened and its printed page corrected from30 to29 (Theorem4.22). Source PDFs stay excluded. Closed representatives and fresh binders are explicit.
- C111’s alpha-substitution proof uses binding trees and inside-out freshening. The Javanese detailed de-Bruijn-distance tree proof is valid and retained. Newly coined binding-tree descriptions in Indonesian/Punjabi are expressly derived, not attested; the native search found no verified technical witness.

Historical checkpoint status: the tail, bibliography, occurrence audit, full checker review and statement events were still pending when this section was first written. Those tasks are tracked by the current edition review records and central final gates. D015 preserves original per-line mixed endings.


## C111–135 decisions

- C111–113 retain valid native binding-tree, alpha-renaming and numerical-representative conventions. Parallel reduction normalizes both substituted components; decoder search remains in the successful branch. Curry combinator, zero numeral, arities, and final displayed numeral tokens are scoped individually. The Punjabi Mult correction follows the earlier upstream Add-b change chronologically.
- C114–116 repair only malformed conditional tag branches and mathematical scope restrictions. Three-valued logics preserve an existing valid falsity-constant extension where the native valuation is already explicit. Proofs with empty contexts, finite premise witnesses and the 1920 historical date are handled individually.
- C117–120 distinguish tautological instances from literal tautologies, freshen first-order translation variables, and preserve valid default-world/empty-conjunction conventions. The canonical-model and maximal-consistency arguments retain each edition's valid alternate proofs. An unchanged English biconditional truth-lemma gap is recorded by the Indic worker; no untouched native proof is rewritten.
- C121 retains native equivalence-class and partition terminology. Correct quotient arrows, universal-model class restrictions and empty-input cases are individually scoped; identical-looking formula occurrences in different examples are not replaced together.
- C122 limits the chapter's primitive language explicitly, specifies finite closed tableaux and fair construction for arbitrary premise sets, and fixes the signed modal expansion clauses. Javanese already has a valid compactness proof through first-order translation; it is retained rather than replaced by the English canonical-branch proof.
- C123 includes explicit exchange steps at the exact sequent positions required by the rules. The counterexample is restricted to a propositional variable where cut-free failure needs it, while the proof with cut remains valid for arbitrary A.
- C124 names a finite epistemic group, distinguishes positive and negative introspection failures, and makes temporal truth relative to the same point/history pair. The corrected history convention and future operator are carried in scope.
- C125 corrects only the BHK output-of typo and consequent marker. The Punjabi earlier k_M form is outside the supplied change and is not silently repaired. C126 replaces the invalid ordinary-knowledge explanation with constructive verification clauses while retaining the independent valid Javanese persistence note (D012).
- C127 includes all positive earlier proof indices, treats the Lindenbaum empty-case bound correctly, and uses the intended local truth conditions. C128 interpretation preserves every prefix-extension pair in its domain. The generated-branch proof is justified by rules.tex's common initial-prefix convention, which guarantees intermediate prefixes; arbitrary independently prefixed assumptions are not the chapter's tableau setup. Javanese's stronger valid freshness/proof is retained.
- C129 distinguishes a hypothetical sufficient conspiracy scenario from a necessary condition and states the no-other-killer assumption explicitly. Stalnaker's selected closest world and Lewis's tied/no-closest-world cases are separated without historical assertions about the example.
- C130 preserves strike/light distinctions, qualifies existence of closest antecedent worlds, and restricts downward inheritance to antecedent-admitting spheres. A descending chain alone does not rule out a smallest admitting sphere: the intersection and falsity-at-center hypotheses are included. Indonesian consistently uses M_1 throughout the contraposition example, so the automatic isolated M_1→M declaration change is suppressed as a false match (D007). Strict-condition constancy is restricted to each S5 accessibility class.
- C131–133 repair driver hooks and comments, retain native grammatical sentences, and restrict Z-minus claims to constructions without additional axioms. Choice/right-inverse names follow the edition's section-specific vocabulary; unsupported parameter-convention references are removed without changing parameter permission.
- C134 replaces ill-defined f(alpha) equivalence steps by an existential initial segment and a preimage/uniqueness converse. Javanese already has a valid forward-only chain plus a complete separate converse, which is retained (D007). C135 distinguishes contrapositives from converses and first-order definability of the hierarchy relation from provable total existence of all stages.
- New Punjabi prose was reconciled to PNB-T072 for truth constants and PNB-T262 for strict partial operations. Only text introduced by this run changed during this terminology correction; pre-existing native phrasing remains untouched.

## Residual-check repairs, 2026-11-30 01:28–01:38 Europe/Berlin

The full, untruncated checker review exposed three Punjabi mathematical omissions that earlier `already so`/partial-application decisions had missed. Upstream isomorphism h1 still lacked the closing parenthesis of the outer `h` on the first function-evaluation line. Upstream primitive-recursive-functions h1 still called the last representing term `G_k` and the represented function `H` in the composition lemma, although the proof had the correct `G_{k-1}`. C120 modalities-ccs h3 had repaired the unboxed chain but missed boxed `B_n` because its line wrapped before the consequent. Each is now repaired in its original chronological hunk, with exact old/new text; Indonesian and Javanese counterparts were inspected and already correct. Scripts `root_checker_repairs.py` and the amended C120 writer document the fixes.

The structural review also caught a repeated-title placement error in C80 rules-and-proofs h2 in id/jv/pnb. The new finite-support convention was attached to the earlier definition of a derivation, whose native title also says derivability. The English adds it to the later definition containing `Gamma Proves A`. The recorded insertion is moved to that exact corresponding definition, with its wording unchanged. `root_checker_placement.py` and the amended C80 writer record the correction. Residual structure differences are therefore not accepted merely because the text exists somewhere in the unit.

A diagnostic mathematical-skeleton screen strips only localized text blocks to expose old formulas hidden in translated displays. It is not an acceptance procedure. The remaining candidates outside the still-pending C146 material are the separately stated empty sequence bound, the edition's valid back-and-forth parity convention, the expanded-language notation, the explicit Lindström graph-coding names, and the already-real-valued Cauchy-class comparison. Each has its own hunk/occurrence evidence in the final check records.

## Final decoder wording review (2026-11-30)
The C110 Indonesian computable-lambda roadmap originally rendered the successful-branch decoded value as an encoding result. The final native review caught that reversal. The authoritative C110 replacement and its generating script now say `nilai yang didekodekan $u(t)$`, consistently with the decoder terminology and the source’s successful computation branch. This is a correction within the same source-authorized new paragraph.

## Final occurrence-identity review (2026-11-30)

C120 complete-consistent-sets h1 exposed a unique-old-string trap. Indonesian and Javanese already had the corrected biconditional in `prvIff`; the shorter old formula occurred instead in the separate, correct conditional clause `prvIf`. Those provisional substitutions were withdrawn. Punjabi's intended biconditional clause did need correction; its anchor was expanded to the full `prvIff` branch. The actual clauses in all twelve editions were then checked. Uniqueness of a string is evidence for edit reproducibility, not evidence for the mathematical identity of the passage.

C120 truth-lemma h1 exposed the corresponding citation trap. Indonesian and Javanese already cited `lem:box-iff-diamond` in the forward diamond-case accessibility conversion. Their sole `prop:diamond` citation established successor existence in the reverse direction and had to remain. The provisional unscoped substitutions were withdrawn. Punjabi's anchor includes the end of the forward tagged clause and was correct. All twelve editions' actual forward conversion, reverse witness and reverse conversion were inspected; no other edition required a repair. The Javanese reviewer explicitly retracted the earlier acceptance of the reverse-reference substitution.

The Indonesian occurrence review also corrected the actual residual `fCenter` in conjunction-right prose, retaining proof-tree `fCenter`, and the final minor-premise `!B` marker in C90 reductions. These were omissions in complete overrides, now corrected at their original chronological hunk. Punjabi's 105 late short anchors were read in context; one new C122 consistency sentence used the wrong technical noun and now uses `بے تضاد` from PNB-T549. The separate truth-constant term remains unchanged. Exact findings, withdrawals and regenerated evidence are in the edition review records.

### Arabic, Classical Arabic and Pashto cases

Source record: `records/ar_ps/decisions.md`.


# Arabic/Pashto editorial decisions

## Preserve previously repaired formulas in a source-touched passage

- Case: upstream `content/lambda-calculus/lambda-definability/arithmetical-functions.tex`, hunk 1. Pashto already uses the eta-expanded exponentiation term `\lambd[be][\lambd[fx][e b f x]]`, which produces Church one at exponent zero. The source moves its unchanged short term `\lambd[be][e b]` into an editorial and adds a zero-exponent warning.
- Options: revert the existing repaired target formula, apply the warning to the repaired formula (which would be false), or retain the existing formula and identify the short source form as the warning's subject.
- Decision: preserve the repaired formula, move the touched passage into the editorial as upstream does, and explicitly identify the unexpanded source form in the added localized warning. Preserve the prior zero-case explanation.
- Reason: carries the added mathematical qualification without undoing a pre-existing correct formula that the English did not change. Apply the same rule whenever earlier target repairs make an unqualified new source warning misleading.

## Temporary upstream spelling regression

- Case: epistemic introduction upstream changes `Jaako` to `Jaakoo`; all three assigned texts already have `(Jaakko Hintikka)`.
- Options: regress to the intermediate misspelling and fix later, or preserve the final-correct target name.
- Decision: preserve and record `already so`, citing the actual target spelling. The eventual corrected English spelling is already present.
- Reason: a chronological source replay must not deliberately damage an already-correct translation between two changes whose net result it already embodies.

## English-only nonbreaking spaces in localized constructions

- Case: upstream sequent-soundness hunks modify English case-label ties and word-to-formula nonbreaking spaces, whereas Arabic/Pashto labels and word orders differ.
- Decision: preserve localized spacing when the target has no corresponding broken construction; carry every substantive formula, alias, and command correction independently. Record the language-specific typography component in each hunk's evidence.
- Reason: the prompt preserves the edition's own punctuation/layout and calls for equivalent corrections, not mechanical English word ordering.

## New names and biographical phrasing (upstream Church; correction 13)

The supplied glossaries and units did not decide the research-fellowship compound or Post's newly added name. I opened published terminology witnesses, recorded their citations, URLs, pages and fetched PDF SHA-256 values in `terms_used.tsv` and `term_source_metadata.json`, and did not retain their contents in the deliverable. Modern Arabic uses the attested `زمالة بحثية`; the classical register uses the analytic `زمالة للبحث` derived from the same attested lexical elements. Pashto `څېړنيز بورس` is explicitly marked derived, not attested as a compound, from separately attested research and academic-support words. Arabic `بوست` is attested in the opened journal; Pashto `پوسټ` is a regular transcription and is marked derived, not attested. Searches that failed to establish a term were not treated as attestations.

## Prior mathematically equivalent variable names and complete repairs

Where an attached edition already contains the whole correction with a different locally bound name (for example `z` for the nowhere-defined index in `k-1.tex`, where corrected English calls it `a`), retain that consistent local name. Renaming it does not carry a missing mathematical change and would disturb an existing repair. Evidence logs identify the equivalent condition, rather than counting mere token presence as proof of correction. The same policy preserves a balanced lambda term or a complete single-succedent rule already repaired before the intermediate English change.

## C16 Trakhtenbrot finite-model bound
The Arabic editions used max(k+1,len(w)); replace it by max(k,len(w))+1 as corrected English requires, ensuring slack after the input. Pashto already uses n greater than both k+1 and len(w) in prose and n=max(k+2,len(w)+1) in its expanded proof. Retain this stronger, sufficient prior repair: its proof explicitly keeps all head positions strictly below the final domain point. Replacing this bound would unnecessarily alter the valid accompanying proof. Both the model construction and its exercise already use T-prime and !E in all three editions.

## C38 fixed-point constructions
All three editions already start tau0(A) at the successor cardinal of card(A), a stronger sufficient bound than the new ordinal successor. Preserve the valid previous formula and its associated proof. For the zero-stage caveat, Arabic already maps alpha to W_(alpha+1), excluding W0 from the fixed-point claim; Pashto instead defines W0=tau(0), already a fixed point. Do not introduce a false W0=0 caveat into that repaired construction.

## C42 Arabic separation in finite axiomatizability
The Arabic editions' previous second proof used hierarchy stages as a workaround. The new correction explicitly uses transitive and potent sets; apply that predicate in the second proof's psi construction and both separation-schema assertions, identifying the two stage occurrences to replace. Preserve the separate first proof, whose M-relativization was already correct. Pashto already has the exact transitive-potent repair and explanatory proof.

## C60: RM3 matrix and earlier translated repairs

The corrected source now supplies the actual RM3 implication matrix and interprets falsity. The Arabic definitions had removed the uninterpreted falsity constant; the Pashto definition had correctly renamed the old all-Lukasiewicz matrix to Luk3-plus. Restored falsity in the Arabic RM3 language and restored RM3 naming in the Pashto definition and dependent exercise while inserting the new implication matrix. The valid Pashto note giving RM3(Undef,False)=False and all historical comments remain unchanged. These changes make the touched definition coherent with its new matrix.

## C64: Preserve the existing full filtration proofs

All three versions already repair the finite-model proof using all subformulas. Arabic uses Sigma and equivalence classes; Pashto uses S and truth types. Reviewed their complete induction arguments, exercises and finite bounds. Preserve their notation and prior proofs; mechanically replacing the old source letter P by Sigma would collapse two distinct sets in Arabic and is inappropriate.

## C77–C89: Preserve complete local proof repairs, add missing freshness and boundary conditions

Reviewed actual natural-deduction, tableau, completeness, sequent and cut-elimination arguments, not only formula tokens. The supplied Arabic texts often already contain correct single-succedent displays; Pashto has independent repairs that need separate justification. Preserve the C78 soundness-identity grammatical native introduction (the new English “with the derivation has” is defective). In C81 retain the Arabic closed-term notation Trm0 and valid n=0 proof, and the distinct Pashto n=1 proof. In C87 each assigned search algorithm defines k as the current maximum, so the next two indices are k+1 and k+2; this differs from editions where k is already the first fresh index.

C88 now states per-rank nonincrease, surviving cut copies, fresh substitution terms/eigenvariables, binary companion weakenings, and the interpolation language bounds. Existing Arabic full proof cases are preserved where already correct. C89 now applies capture-avoiding grafting, vacuous discharge and exact labelled-context replacement. In the Pashto N2i-to-G2i implication-elimination B=False case, retain its valid shortcut: use the translated minor proof with empty succedent, add the required left context, then right-weaken only if the requested conclusion is not False. This is equivalent to the corrected source construction and avoids damaging a prior complete repair.

## C90: first-occurrence selection and new postorder terminology

The normalization measure needs the first occurrence of the selected maximal cut, ordered by postorder with every minor subproof before the major subproof at eliminations. Selecting a rightmost endpoint alone does not justify duplication control. Updated the normalization theorem, permutation discussion, reduction duplication discussion and their local strategy recaps consistently. Internal copy freshening preserves open labels, while receiving discharge labels and eigenvariables avoid capturing inserted assumptions. Surviving cuts keep rank/length only away from grafting boundaries.

Arabic postorder uses ترتيب المرور اللاحق, with core المرور اللاحق attested beside Postorder Traversing in Samaher Al_Janabi, Data Structures: Notes for Lecture 9, Non Linear Data Structures (2017–2018), University of Babylon hosted PDF, page 8. Pashto uses an explicitly derived description that each conclusion is visited after its subproofs; no published Pashto postorder attestation was found. The web reader opened the university PDF; a separate local HTTP fetch returned 503, so no source-byte checksum is asserted.

C90 translations.tex is now reviewed: the fresh globally open occurrence labels resolve the old Pashto main-branch capture objections; the construction restores exact antecedents by contraction, keeps empty succedents, separates classical cut elimination from the direct intuitionistic construction, and states the qualified subformula bound. C91–154 and the subsequent automatic-hunk audit are still open.


### Superseded provisional indexing finding (22:25 UTC; corrected 23:36 UTC)
In both Arabic `model-theory/basics/partial-iso.tex`, the unchanged even back step sets `n=2r+1` and then selects `b_{r-1}`. At its first even step this can give a negative subscript. Pashto already has the coherent even-index convention. C93 h2 corrects only an English article and does not touch this claim. The supplied checker was inspected and rerun on current Arabic output; its math report lists 11 different strings (A, I, function-assignment spacing, tuples, k, p, x1/xk), and does not report n/r/b indexing. Decision: retain the untouched indexing claim under the explicit scope rule; record the finding rather than silently edit it.

### Through C100
All pending native prose through C100 has been personally reviewed and complete overrides written. The structural auto-edit audit and individual checker explanations are still outstanding. C96 preserves distinct local ambient structure names U/V in Arabic and K/K-star in Pashto, while adding tagged copies, renamed signatures and component reducts. C98 preserves the existing total sequence-bound definitions and the already separated Euclid cases x<2. C99 retains the grammatical Classical Arabic wording “fails to give the correct answer”, which already covers divergence. C100 qualifies discipline by common tape alphabets and numerical input scope. C101–154 remains open.


## Through C120 (checkpoint 3 preparation)
All pending native prose through C120 has been personally reviewed and exact decisions written. C121–154, the subsequent automatic-hunk audit, individual checker explanations and statement-event reconciliation remain open. The Arabic C104 congruence anchor was made unique by including the congruence phrase, after replay identified the ambiguity; the previous clean replay had zero remaining override errors.

C110 restricts the initial composition/recursion argument to total components and supplies a non-erasing minimization driver before deriving partial closure. Preserved the stronger existing Pashto computability proof while naming its r/u normal-form data. C111 preserves the existing complete substitution proofs: Arabic uses strong induction with its previously proved alpha-invariance lemma; Pashto gives strong induction plus binding-tree uniqueness. C112 adds the beta–eta overlap cases to the Arabic development proof and preserves the complete Pashto simultaneous main/auxiliary induction. The C110 stray English closing quote is logged in english_errata_new.tsv and is not copied into native text.

C115 retains the existing Arabic finite-premise qualification and the stronger valid Pashto finite-variable statements/counterexamples for Goedel and rational Lukasiewicz logics. C117 preserves already-correct iterated substitutions even when Pashto distributes substitution over the two sides of the implication. C118 retains the Arabic default k=2 finite-order compactness construction and arbitrary-domain interpretations of unused constants, both mathematically equivalent to the new English k=1/specific-value choice. All three existing normal-modal intersection proofs already prove the C119 closure and minimality claims.


### C121 replay frontier
C121 is also manually reviewed. Its filtration examples expand defined connectives before subformula closure, retain prior correct self-loops and commuting W intersections, restrict atomic agreement to the formula variables, and explicitly permit equality of the finest/coarsest constructions. C122–154 remains open.


## Checkpoint 3 frontier correction (22:57 UTC)
An explicit audit of pending IDs found an earlier unreconciled group: C98 arithmetization-syntax has 30 Arabic, 30 classical-Arabic and 26 Pashto residual hunks. The earlier shorthand “reviewed through C121” must therefore NOT be read as a contiguous completion claim. The contiguous residual-review frontier is C97; C98 primitive-recursive material and C99–121 are reviewed, but the listed C98 units remain open. Exact IDs are in unresolved_checkpoint3.json and the shared pending packets. Work is returning to those units now, before continuing the rest of C122–154. The latest replay has zero override errors, which does not imply that unresolved hunks are complete. The automatic-complete audit, individual checker explanations and final statement events also remain open.

## C98 gap closure and current frontier (23:05 UTC)

The C98 arithmetization-syntax gap recorded at checkpoint03 is now resolved by individual reviews of coding terms/formulas, substitution, axiomatic proof certificates, LK nodes and natural-deduction labels. Replay completed with zero override errors for all three editions. The contiguous residual-review frontier is now C121; C122 manual decisions are also written and await the next replay. This does not yet claim completion of the separate automatic-hunk audit or checker-fault/statement audit. The original checkpoint03 unresolved-ID snapshot remains as historical evidence.

Arabic keeps its explicitly defined SeqCode and coherent EndSeq naming in LK, its additional TreeCode guards, and its proven ordered-path/sequenceBound method for open assumptions. These are equivalent or stronger repairs already present. New Node tuple-shape tests and occurrence-based Labels checks are supplied where absent. Pashto retains its existing ordered-path bound and gains the missing sequence-code guard.

## C122–154 review completed (2026-11-29, before checkpoint04)

All correction hunks through C154 now have reviewed decisions or earlier mechanical results; full replay and earlier automatic-occurrence audit remain separate gates. C147 is the shared English bibliography: none of ar, ar-classical, ps has its own supplied bib/open-logic.bib to modify.

- C130 keeps the existing M_1 declarations and uses together; blindly changing only declarations to M would break the actual countermodel.
- C131 retains the Pashto cofinal-chain hypothesis and valid proof of the counterfactual sphere property.
- C134 retains the Pashto full ordinal-type inverse argument and supplies the missing Arabic argument without circularly assuming f(alpha) exists.
- C136 retains valid Arabic stage-based first proof and adds exact nonempty guards and consistency qualification; Pashto already has its valid consistency premise.
- C140 retains the Pashto bounded Hartogs recursion and already rotation-closed/congruence-invariant measure corollary. Arabic well-ordering proof already uses the pre-stopping restriction; only the stopping subset condition and restriction wording required repair.
- C145 adopts the valid Gentzen detention actor correction, omitting the newly erroneous May 5 date under the shared primary-source erratum.
- C146 supplies explicit Hilbert cell recursion and parameterization. Existing Arabic uniform-Cauchy/compactness proof and Pashto nested-interval surjectivity proof are retained. The Pashto binary interleaving proof already uses the correct missing 0.001010 value and canonical expansion convention.
- C148–153 formatting edits preserve repaired native mathematical variants, including SeqCode/EndSeq/Path and local world indices.

Outstanding: earlier automatic-complete local-occurrence audit, individual checker fault explanations, statement-span/check-event coverage, and terms reconciliation. No claim of full completion until these are done.

### C21 automatic occurrence correction (23:36 UTC)
The prior 22:25 Arabic indexing diagnosis was based on a provisional post-mechanical file, not the original. Chronological pre-hunk inspection shows the originals correctly use n=2r+1 and b_r. C21 would replace b_r by b_(r-1) under the different English convention n+1=2r, creating the apparent fault. The occurrence audit therefore suppresses C21 in both Arabic editions as already equivalent, and keeps its valid Pashto application. This retracts the claim that the Arabic originals had that defect; no unrelated mathematical edit is made.

## 2026-11-29 23:49:47 UTC — automatic occurrence audit completed

All 293 frozen automatic-queue hunks have now been inspected against the actual chronological native context and given complete overrides where they lacked one. This yields 1,565 complete, unique manual hunk records for each of ar, ar-classical, and ps. The complete audit is an occurrence and local-meaning review; it does not by itself discharge the separate per-unit checker and per-statement evidence gates.

Additional findings after the previous checkpoint include the already-correct C89 Arabic singleton-succedent case definition, the C89 Pashto prose dependent on a removed vacuous discharge marker, the already-expanded C98 classical-Arabic/Pashto primitive-recursion explanation, the meaningful C99 verbatim line join, the already-present C111 Pashto alpha-equivalence condition on the next line, and the C119 Arabic matched-parenthesis repair needed when adopting the source grouping. The concise shared pattern log is `automatic_audit_findings.tsv`; individual hunk records contain the native-context evidence and exact replacements. Where automatic protected-block replacements imported source spacing, explicit token replacements retain the native whitespace.

A fresh three-edition output replay is in progress. Remaining gates are the full individual checker-fault explanations, formal-statement coverage/event reconciliation, and terminology-report reconciliation. No final completion is asserted at this point.

## Own group completion — 2026-11-30 00:23 UTC

All 1,565 chronological hunks per Arabic, Classical Arabic, and Pashto edition have complete decisions, including the independent review of all 293 automatic-queue hunks. The late terminology reconciliation records 91 terms and 17 published-source metadata entries. Two glossary refinements (Arabic graph and Pashto codomain) were replayed, and all three editions now have current-hash full checker explanations and statement evidence. Web-opened Kabul/Nangarhar applied-mathematics pages could not be fetched as local bytes (HTTP 503); metadata explicitly leaves their hashes unavailable and identifies the opened evidence. No fabricated byte hash or source date is supplied. The remaining root automatic and Javanese assignments are separate unfinished work, not gaps in this three-edition review.

## Structural QA correction — C80 identical definition headings

The earlier explanation accepting the finite-support paragraph after the first derivation definition is superseded. Parent structural QA identified that two environments have the same derivability title, but the English hunk adds its convention to the later derivability definition. The three Arabic/Pashto overrides now target that later definition exactly; the localized paragraph is unchanged. Current checker and statement records are being regenerated against this placement correction.

The placement correction is now replayed and verified in all three outputs. The full checker no longer reports the misplaced structural sequence; all 1,020 current-hash unit records are refreshed. Formal span mapping now correctly selects only the later definition for this hunk, yielding 815 Arabic, 815 Classical Arabic and 817 Pashto statement events.
# Final C120 occurrence recheck

After another reviewer caught an unscoped conditional-to-biconditional replacement in the root edition group, the Arabic, Classical Arabic and Pashto C120 h1 records and original/live occurrences were independently inspected again. All three own records already have complete `already so` overrides with no replacements. The implication converse correctly retains `A lif B notin Gamma` (original ar line 112, ar-classical line 115, ps line 108), while the biconditional converse already uses `A liff B notin Gamma` (ar 130, ar-classical 133, ps 123). Their native proofs explicitly exclude both formulas being absent. These files remain unchanged and therefore do not belong under out/. No additional source or output modification was necessary.

The separate C120 truth-lemma reference was also rechecked after the Indonesian/Javanese occurrence error was identified. All three Arabic/Pashto editions already cite `lem:box-iff-diamond` for the forward duality conversion and `prop:diamond` for the reverse witness-existence step. Their complete no-replacement decisions preserve that distinction. The reverse reference occurs at original Arabic/Classical-Arabic line140 and Pashto line129; it must not be changed merely because the same old reference appears in the English forward branch. No own text repair was needed.

## Delegated follow-up status — 2026-11-30

The root automatic occurrence audit through C112 (807 edition hunks), Javanese final checker/statement review, Hindi automatic indices121–213 and Tamil automatic queue192 are now separately complete. Hindi late-anchor entries81–112 are closed after actual-output verification of the C146 convergence wording. A further Hindi mathematical-diagnostic audit is recorded under `records/hi_review/`; its findings and owner replays are separate from this already-complete Arabic/Pashto group. This status update changes no translation text or hash-bound own check record.
# Final source-record addendum — 30 November 2026

Earlier entries below accurately report failed raw PDF/HTML downloads and an uncaptured first Skolemization lookup. Those failures do not describe the final source evidence. Root freshly reopened the Arabic Skolemization publication, and the Indic reviewer freshly reopened the Babylon postorder lecture notes plus the Kabul and Nangarhar mathematics pages. The exact successful returned UTF-8 representations now have authentic SHA-256 values, with explicit scopes distinguishing them from raw PDF/HTML bytes and from the unavailable earlier capture. Current metadata is in term_source_metadata.json and records/terms_review/{arabic_skolem_retrieval,remaining_source_retrievals}.json; the final terminology supplements include the hashes and exact cited locations. Two unused failed lookup attempts remain recorded as failures. No source extraction is included in the deliverable and no native wording changes in this addendum.

### French, Turkish and Chinese cases

Source record: `records/fr_tr_zh/decisions.md`.


# French, Turkish, and Chinese synchronization decisions

This is a running record of the language-specific judgments behind the complete hunk decisions in `manual_decisions.jsonl`. The originals are read without modification. The shared synchronization engine reconstructs each output from its original and the chronological decisions. A decision marked complete describes the entire English hunk, including changed prose outside math; it does not assert that every theorem in the containing file has been independently reproved.

## Preserving prior repairs and equivalent local forms

The French edition contains many earlier mathematical repairs, usually with editorial footnotes. The Turkish and Chinese editions also contain substantive prior repairs. A formula or prose statement is recorded as already so only after comparison with the local passage. Historic quotations of the old error inside a local editorial footnote are retained. They are not operative mathematics and should not be changed by a global search-and-replace.

Consistent alternative indexing is retained. Examples include the Chinese term-formation clause indexed from 0 through k-1 (correction 12), the French search algorithm that defines k itself to be the first fresh index rather than the previous largest index (upstream proof-search/search-algorithm), and locally consistent g/h or n/k names in lambda-calculus arguments. These passages have the corrected arity or freshness property without adopting the English alphabetic choice. In the French search algorithm, the explicit grafting of an identity derivation already handles compound identity formulas, so the valid local formulation is retained.

The Turkish filtration theorem and proof consistently use a different ordering of the transitive, Euclidean, and symmetric clauses. The relevant properties were checked against their local clauses rather than reordered merely to match English.

## Transient upstream errors

Some upstream edits introduce a form subsequently repaired in the correction series. Where the edition already has the final-correct form, it is preserved. Examples include Hintikka's already-correct name Jaakko (rather than the upstream intermediate Jaakoo), the single-succedent G3i rule (rather than introducing an extraneous Delta), balanced brackets in the lambda minimization display, and an already supplied middle argument in the cardinal-equivalence macro. Each historical hunk is nevertheless accounted for, and the later correction is compared against the preserved local result.

## Lambda exponentiation

The French arithmetic section already uses the eta-expanded exponentiation term lambda b e. lambda f x. e b f x. Its existing derivation and the zero-exponent behavior are retained. The upstream caution about zero is localized to the short expression e b, not falsely asserted of the eta-expanded local definition. The new Mult-prime/Exp-prime proposition, label, proof by exercise, and linked exercise are restored. Turkish and Chinese receive the corrected base/exponent variable naming and the short-form caveat. The superseded isolated multiplication exercise is removed as required by the upstream change.

## Semantic scope and missing passages

The Turkish tableaux soundness introduction already refers to an appropriate semantic object, covering structures in first-order logic and valuations in propositional logic. This does not contain the old unconditional structure claim and is preserved (correction 9). French already has the conditional tags; Chinese receives them.

The French shortened tableaux introduction omitted the prfTab usage sentence entirely. The corrected sentence about tableaux as a proof system is restored at correction 9. Its surrounding local exposition is otherwise preserved.

The French proof of completeness of K already constructs the needed reduction from K_0 to K, including non-pair codes. Its exercise still requested the reversed direction, however, and is corrected separately (correction 13). This illustrates why a repaired proof does not imply that its entire hunk is already synchronized.

In correction 14, the French non-primitive-recursive-functions discussion already correctly permits effective enumerations without repetition. That statement and its existing citation are retained; the corrected general undecidability of equality between represented functions is made explicit before the existing zero-function example.

## Review scope and concrete checks

The hunk evidence records indicate the specific assertions compared: witness restrictions, bound and arity consistency, closed-term side conditions, signed-formula arguments, inference-rule premises and cited line numbers, and the direction of reductions or recurrences. These are targeted statement checks, not blanket claims of a full-file proof audit. Required anchors are exact and unique; the shared engine reports any chronological mismatch. Root-level compilation and global record validation are separate and should be reported from their actual logs.

## Terminology

Established local choices and glossary macros are used first. Routine prose is adapted minimally. New historical phrases needing an external attestation are recorded separately: fellowship/research fellowship in the Church biography and punched tape in the machine-history paragraph. Source lookup and hash records are maintained separately from mathematical proof checks. No external full-source copy is intended for the delivery archive.

## Further reviewed decisions (corrections 23–72)

- C23: French Lindström proof uses an expanded alternative family H_k(t,a,b). Read the affected local construction and fixed its U/V predicates rather than replacing it wholesale by the English J(m,n,a,b) presentation. Turkish and Chinese ternary J became four-place J with separate family/rank indices, including its later use.
- C36: French Löwenheim–Skolem property had an extra countability assumption on Gamma. Removed that restriction while keeping the required countable language. Its alternate E_U/E_V usage was already consistent.
- C38: Chinese starts its beth fixed-point sequence at the cardinal successor of |A| rather than the ordinal |A|+1. This reaches the same least beth fixed point: |A|+1 <= |A|^+ <= beth_(|A|+1). The existing stronger starting bound was retained.
- C39: French and Turkish define finfun(base, exponent) as finite-support functions from the exponent into the base. Their existing argument order and later exercise agree with that convention. Chinese uses domain-first notation and already has the corresponding reversed formula. No textual swap was imposed across incompatible local definitions.
- C55: French continuum-size characterization requires a bijection onto a Cont(Y) set, whereas the corrected English asks for an injection of the domain into Y. Since Y is a subset of the domain and has continuum size, the characterizations are equivalent. The correct French strengthened formulation was retained.
- C60: French previously repaired the misnamed old RM3 matrix by renaming it Lukasiewicz-plus and explaining the different conditional cells. With the new RM3 table, the definition and its exercise now use RM3; the editorial is recast as historical context rather than claiming the old tables remain. Existing citation retained; this run did not independently consult that cited paper. All three languages explicitly use the supplied RM3 conditional table and false constant.
- C63: French already supplies separate falsity elimination and a full dual existential case plus contraction in the presence of cuts. Those were read locally and preserved. Turkish and Chinese receive a separate rank-zero falsity paragraph, contraction qualification, and the missing dual existential case. These are targeted proof changes, not claims of whole-proof review.
- C65: French and Chinese reference the original doubler figure rep:fig:doubler, inside the corrected reference's rep:ex:doubler. Both labels and enclosing example were inspected. This more precise, correct figure reference was retained.
- C67: French previously required an equivalent finite-language representative E-prime, a weaker syntactic condition than literal membership of E in L(L-prime). The finite expansion clause, reduct display, and editorial now state membership of E itself.
- C69: French word coding already pairs each code with its length and treats the zero-length singleton separately from n>=1. This is equivalent to the corrected disjoint union with A^0={empty}; existing explanatory collision example retained.
- C72: French historical commented distributivity error is explicitly identified as a quotation of the erroneous source and retained; its active expansion is correct. Other unannotated inactive expansions were synchronized. French and Turkish already cover zero products in a separate clause, so their strict-sign remaining cases were preserved. Chinese mixed-sign cases gained the missing nonnegative boundary.

## Timing and method observations at first checkpoint

Each completed manual row records the affected original/current target passage, not merely the English diff. Shared packets make the ordinary symbol and grammar cases quick; altered local notation, expanded French proofs, two-part hunks, historical quoted errors, and translated prose require direct file reads and explicit decisions. Source-to-manual chronological anchor validation is used before replay; no source files are edited. Complete manual overrides suppress provisional engine edits for the same hunk. Checkpoint scope remains explicitly bounded by the highest reviewed sequence; later automatic provisional output is not represented as fully reviewed.

## Proof systems and model-theoretic refinements (corrections 73–88)

- C78: French already gave both orientations of identity substitution. Turkish and Chinese were completed. The malformed revised English introduction “with the derivation has” was not copied into grammatical native prose; root was notified to record the English wording issue.
- C79–81: French already contains branch-local eigenconstant renaming, assignment-relative axiomatic soundness, and a full compactness/term-model proof. The affected passages were read and retained. Turkish and Chinese received the missing fresh-constant and finite-support steps, while their valid union of two supports in modus ponens was retained. French's valid stronger all-assignment weak-completeness formulation was kept; the consistency corollary was separately restricted.
- C83: Skolem normal form and Skolemization as a transformation were distinguished. Established local French terms were retained. Turkish Skolemleştirme and Chinese 斯科伦化 were attested in opened publications; exact source descriptions and hashes are in term_sources.json. French's prior detailed fresh-language construction and its historical editorial explanation were preserved.
- C87: The French proof-search algorithm uses k for the first fresh index, whereas English uses k for the previous greatest index. The French completeness proof now explicitly repeats its own convention. Its B^k, C^(k+1), and B(c)^k formulas are retained: shifting these again would introduce collisions or skip the defined numbering. Turkish and Chinese use the English convention and already had the relevant k+1 formulas. This is an actual local indexing difference, not a blanket exception.
- C87: Tableaux conversion must expand generalized identity leaves as derived proofs; open-branch processing must retain expansion history. French already supplies substantial parts of both arguments. G1m/G3m/mG3m captions now specify nonempty succedents, defined negation, and the omitted primitive rules. The Turkish G3i disjunction-right rule is validly parametrized by i=1,2 and is retained instead of expanded into two displays.
- C87: In the G1c-to-G3c translation base case, Turkish and Chinese already correctly say that arbitrary identity sequents are not G3c axioms. Mechanically replacing G3c by G1c would reverse a true negative claim. That local formulation is preserved; the missing weakening simulations were added independently. The reverse translation now covers the retained-principal quantified cases by contraction.
- C88: Cut inversion preserves an upper bound on the count of cuts of each rank, not an equality. Quantifier-cut reduction requires fresh instance handling, renaming, and weakening the companion premise at binary rules. Existing French detailed cases were preserved where sufficient and extended where a condition was still absent.
- C88: The French intuitionistic fragment carried a caution about the retained-principal implication-left rule. The supplied derivation by weakening and contraction resolves that issue; the caution was updated into the derivation and its obsolete later reservation removed.
- C88: Beth definability requires distinct fresh constants, capture-free abstraction, the precise vocabulary bound, and combining both implications before universal closure. French and Chinese already had several of these repairs. Robinson's result needs completeness over the entire common language; the Turkish weaker-language statement was corrected.

At completion of C88, all upstream hunks and every correction hunk through C88 have a complete manual decision for each of fr/tr/zh (738 per code). Unique chronological replacement-anchor validation reports no errors or duplicate decisions. Later engine-only output remains provisional pending review; this count is not a claim about later corrections or whole-file verification.

## Corrections C89–C90 (review completed 2026-11-29 22:10 UTC)

C89: preserved the already corrected French grafting, quantified-rule and translation constructions, while adding fresh internal names in inserted proof copies. Turkish and Chinese now restrict grafting to designated open leaves, state the context replacement and capture conditions, include vacuous classical discharge and correctly handle bottom conclusions. Distinct local bottom conventions were retained: the Chinese Delta construction directly represents bottom by an empty succedent, while the French construction permits a cut with the bottom axiom. The exact G2i+Cut target and shared-succedent left-disjunction rule are explicit. All affected N1/N2 names and proof-height formulas were checked, including already repaired cases.

C90: synchronized the first-occurrence selection in normalization to minor-before-major postorder across the selection theorem, permutations and reductions. This rules out duplication of maximal cuts beginning inside a copied side proof even when they end outside it. The French previously repaired topmost/rightmost argument was replaced because it did not state this new uniform invariant. French schematic repeated-copy notation is retained with an explicit interpretation as independently freshened copies c1/c2,z1/z2; Chinese distinct c/d and z/z-prime drawings are retained and supplemented with freshening of all other internal names. Open assumption labels are preserved. Reduction grafting now distinguishes surviving cuts disjoint from grafting boundaries and allows assumptions to disappear under vacuous discharge. Singleton segments may cease to be cuts; rank/length statements are conditional as required. The natural-deduction/sequent translation now separates the classical cut-elimination route from the direct intuitionistic construction, uses maximal branches, freshens globally open occurrences before replacement, and contracts back to original classes. Existing correct empty-succedent constructions in French and Chinese were preserved; Turkish was unified under Delta where needed. The subformula statements explicitly include open assumptions, quantified-matrix instances with existing free parameters unchanged, and bottom. New postorder terminology was absent from the glossary and local units; the three opened academic sources and response hashes are recorded in term_sources.json.

Checkpoint method observation: sentence/paragraph anchoring plus exact chronological replay remains reliable for earlier local mathematical repairs; full-hunk automatic replacement would regress the French and Chinese bottom conventions. C90 was reviewed as 32 source hunks in each of three languages. Manual validation through C90 found zero duplicate decisions, zero ambiguous/missing replacement anchors, and zero omitted source hunks. This is coverage/anchor validation, not a replacement for the subsequent protected-edit/checker audit.

## C91–95 review, 2026-11-29

C91 distinguishes principal beta contraction from the full proof-conversion relation. All three editions now state weak normalization for the full propositional fragment by the earlier normalization theorem, beta-only confluence, and beta normal-form uniqueness up to bound renaming. French's prior separate strong-beta result and correct Newman proof were retained in their valid scope; its obsolete permutation-overlap paragraph was removed from the beta confluence proof. Turkish/Chinese received the precise substitution/freshness and residual-redex cases, preserving already-correct formula repairs. All three sequent diagrams now place the implication major premise first. “Codomain” follows Turkish değer kümesi and Chinese 陪域 in their supplied glossaries; no external term research was needed.

C93 distinguishes the expanded arithmetic model from its arithmetic-language reduct. French and Chinese already made this distinction; Turkish now does so explicitly. Turkish nonstandard-block qualification, distinct-block ordering condition, and closing hint parenthesis were missing and are now supplied. French already had the floor-of-average midpoint; Turkish/Chinese now state it. Free-variable coverage in the partial-isomorphism proof and rank-bounded theorem was already explicit in French and is now explicit in Turkish/Chinese. Chinese's descriptive dense-linear-orders section metadata is already correct and remains as published while its part/chapter is repaired.

C94 preserves equivalent prior repairs: French's word-length order interpretation; Turkish's empty-inequality convention k=-1, which yields the valid c=0 witness rather than the English c=1 witness. The general dense-block-order assertion is added before each edition's already-correct countable-model rational-order conclusion. The model-L example now explicitly interprets zero in all three.

C95 preserves French's rewritten interpolation construction, which already contains the closed-sentence hypotheses, correct witness-addition induction, expanded language, and constant interpretation. Turkish/Chinese receive the missing hypotheses and induction cases. All three separation introductions now state the common-language requirement twice, matching both changed English clauses. The Beth proof's predicate restriction is narrowed to P and P-prime where the translation still said every predicate.

Coverage after C95: 884 manually reviewed hunks per code, 2652 total. The validation replay reports no duplicate rows, missing hunks through C95, or nonunique/absent old anchors. The next review is C96. Batch comparison of each hunk across three languages remains faster than whole-language passes because French often supplies a prior mathematical repair that must be checked and retained, not overwritten. Large proof rewrites and source editorial notes are the principal time cost; the mechanical parser alone cannot certify these native-text equivalents.

## C96–100 review, 2026-11-29

C96: French uses a distinct, already repaired Lindström construction with length-indexed partial isomorphism families, and its second proof uses fixed-pair height-indexed relations H_k. Both full native constructions were read. Their valid height and atomic-preservation conditions are retained. All editions now make the disjoint renamed language copies and component reducts explicit; Turkish/Chinese also receive the missing fixed-pair, simultaneous-subsequence and atomic-preservation clauses. French already had the nonempty-domain constant argument and a direct recursive quantifier translation. New descriptive “tagged copies” wording in Turkish/Chinese is a transparent composition of existing local words; no exact published attestation was found, and terms_derived.json explicitly records that limitation.

C98: the primitive-recursive syntax/proof coding corrections required full native proof comparison. French already has several valid alternatives: B(x)/C(x) formation bounds, SeqCode, ShapeLK/ShapeND, a pigeonhole-based fresh-constant bound, and a sequenceBound(d+1,d+1) OpenAssum bound. These were retained with evidence. Turkish/Chinese receive missing sequence, formula, node-shape, nonempty, and closed-term guards where absent. AX quantifier rules range over formulas and require fresh constants absent from both formulas. The common Prf certificate now proves an assumption-free nested conditional; French's prior direct finite-support derivation test remains explicitly identified as a separate valid alternative. The ND global Labels test distinguishes inference occurrences and constrains discharge scope; AllIn is correctly described as entry membership, with path order imposed separately by Subderiv. Zero labels never discharge. An accidental Turkish dangling possessive introduced while rewriting the OpenAssum paragraph was caught in review and removed from the manual override before delivery.

C99: configuration records now include the head position. Existing partial equality, undefined-output reasoning and freshness repairs were retained where present. The quine is printed on one line to match the literal quoted body. The C.E. range proof drops the unnecessary pair-code condition and completes iftag's argument list in Turkish/Chinese. The Rice proof now names the function h_x separately from its defining value equation in all editions. The obsolete no-exercises editorial is removed where it remained.

C100: the disciplined-machine conversion now preserves outputs whenever the original has an output and preserves divergence; numerical copying states the n=0 empty-output case. Numerical-input restrictions appear in both the addition example and caption. The composition theorem requires equal tape alphabets only for its discipline conclusion; the French prior common-alphabet repair and valid alphabet-extension explanation are preserved while its computation conclusion is broadened. The left-end simulation explicitly requires a unique preserved marker, and its adjacent old caveat is made conditional on absence of that assumption. The partial-computation definition now includes halting without any numerical output. The history uses Berlin workshop for the 1941 Zuse machine.

Coverage after C100: 989 manually reviewed hunks per code, 2967 total. Chronological anchor validation reports zero errors, zero duplicates and no omitted hunks through C100. The full replay through C98 completed with zero override errors; later automatic classifications are still provisional until their native statements are reviewed.

## C101–107 review, 2026-11-29

C101: the verification proof now bounds the full initial input and every visited square, including initial square 1, and explicitly handles the empty input. Earlier correct French actual-transition and left-boundary repairs are retained. The universal machine states preservation of halting, including zero numerical output, and cleans its working area. French has a deliberate local output convention in machines-computations/configuration.tex, defn:run-output: C=C(0) concat O concat blank^j, so the arbitrary first cell is discarded even when its original marker has been overwritten. The universal-machine proof now explicitly follows that definition, discards arbitrary square 0, recognizes whether the remainder is a stroke block, cleans up to m strokes including m=0 in that case, and otherwise halts with the nonnumeric TMendtape sentinel in square 1. U preserves its own marker at square 0. Thus the partial numeric functions and the halting iff assertion agree under the edition's explicit convention, including overwritten-marker cases. Exact old/new paragraphs and the definition/theorem source units are recorded in the C101 universal-tm h5 manual decision; this is a justified D007 local convention, not an unexamined exception.

C103: all editions now state the modern incompleteness hypotheses in the historical overview and distinguish Gödel's omega-consistency route from Rosser's consistency route. The second theorem's derivability conditions and the soundness assumption needed for consistency-statement nonrefutability are explicit. Arithmetic, rather than all mathematics, is identified as Frege's stated target in both affected clauses. C102 is a native grammar equivalence already satisfied.

C104: French and Chinese already contain many correct numeral, representative-formula and beta-coding repairs. Turkish receives missing formulas and bounds. The computable-representability converse explicitly requires consistency, numeral distinction, and interpreted arithmetic. The French alternative signed-Delta0 induction and valid predecessor/successor arithmetic arguments were read and retained. Turkish and Chinese receive the missing connective normalization and induction-measure explanation.

C105: computable axiomatizability is described by positive recognition, with acceptance and possible divergence explicit, rather than a general decision claim. In Turkish the two metatheoretic S(n) occurrences in each relevant display are changed without touching the D_S subscripts. French's already-total reduction for sentence codes is retained; Turkish/Chinese explicitly adjoin nonsentence codes when passing to the complement in all natural numbers.

C106: all editions now distinguish the proved equivalence between the 0=1 and bottom formulations of consistency from syntactic identity, using P1/P2 and invoking that equivalence in the final proof. Rosser comparison uses smaller Gödel numbers, and possible disagreement in inconsistent theories is qualified by the proof coding. Löb's initial unprovability claim explicitly assumes consistency where previously omitted. C107 adds nonemptiness and repetition removal in the countability orbit argument and corrects complementarity wording; French already contains several of these mathematical repairs.

Coverage through C106 before C107: 1090 manually reviewed hunks per code, 3270 total; unique-anchor validation reports no errors, duplicate records, or omitted hunks. Detailed exact decisions remain the authoritative per-hunk record. Later automated output is provisional until reviewed.

## C108–110 review, 2026-11-29

C108: finite-model witnesses now cover a finite fragment with no cardinality sentence; the French k>=1 upper bound and Turkish explicit arbitrary-positive-index branch were already sufficient. The arithmetic-tail argument uses only the valid implication plus the tail itself as a witness. Variable replacement in pure second-order logic is capture free. C109 preserves equivalent earlier French/Chinese set-cardinality constructions: restricted injectivity, Count(X) with Y⊆X and equality, and nonenumerability plus the subset-equinumerosity condition for aleph1. French Count(X) had misordered final quantifier delimiters despite its correct intended formula; those delimiters are corrected. Exactly one code for each subset is explicit in the continuum explanation.

C110: ordinary lambda application can erase an undefined inner computation, so direct composition and primitive recursion are restricted to total component functions. All three editions now give the independent Kleene-form/search construction, keep the decoder inside the success branch, justify failed-search divergence using the leftmost-outermost normalization theorem, and only then conclude general strict partial closure. French had previously restricted the three lemma statements and supplied valid counterexamples; the statements are now broadened because the new argument proves the broader result, and the counterexamples remain. F-prime is distinguished from the parameter-absorbing iterator F. Existing freshness and unary-zero-function repairs are preserved where already correct. Chinese lambda-specific 范式/归一化 follows its supplied glossary, rather than the proof-theory 正规化 register. Computational strictness follows existing French stricte; Turkish sıkı and Chinese 严格 are attested by opened academic lecture sources recorded in term_sources.json. The leftmost/outermost wording composes the native terms already used in syntax/beta.tex and introduction/reduction.tex; French also already uses stratégie externe gauche in lambda-definability/partial-recursive-functions.tex.

Coverage through C110: 1133 manually reviewed hunks per code, 3399 total. Chronological replacement validation found zero missing or ambiguous anchors, no duplicate decisions, and no omitted hunks through C110. New-source records include response hashes; they attest terminology only and do not claim an independent reading of the Ker mathematical reference added by the supplied correction.

## C111–112 review, 2026-11-29

C111: the substitution-up-to-alpha theorem now has the binding-tree proof in Turkish/Chinese, including the converse characterization via innermost-first fresh renaming and the capture-free grafting argument. French already has a complete equivalent proof using distances to binders instead of pointers; the whole proof was read and retained. Scope, first-occurrence de Bruijn indexing, quotient-class substitution and eta's free-variable condition are explicit. Prior repaired substitution-variable formulas were retained; repeated equality signs and genuine remaining grouping errors were removed.

C112: the beta/eta one-step relation is explicitly the union of the compatible contraction relations, and context cases are included in the one-step-to-parallel proof. Complete development uses an eta-priority convention in French/Chinese and an explicit guard newly added in Turkish. The parallel beta/eta continuation proof now covers both overlaps by strong size induction in Turkish/Chinese. French already has a fuller valid strong-induction proof with an application auxiliary assertion, freshness, a capture-free substitution identity and both overlaps; it is retained and supplemented by the explicit development-reachability fact. Its earlier local FV-monotonicity proof was inspected. These are per-proof decisions, not blanket acceptance of all prior repairs.

Coverage through C112: 1182 complete manual decisions per code, 3546 total, with zero duplicate, absent-anchor or nonunique-anchor errors and no omitted hunks through C112. The batch replay is being refreshed for the third checkpoint. Method observation: the recent lambda units benefit from reviewing the whole affected native proof, since several French proofs had already repaired the mathematical issue through different but valid constructions; copying a changed English hunk mechanically would discard these arguments or regress their side conditions.

## C113 review, 2026-11-29

C113 distinguishes Church-numeral agreement from beta-equivalence of function representatives and defers fixed-point existence to the construction. The multiplication examples already correctly start from zero; Chinese's reversed iterating operand is valid and retained. The nested unfolding explanation no longer misidentifies the fixed-point expansion as self-application. The alternative combinator is correctly attributed to Curry. Fresh list/pair binders, numeric constant-zero counterexamples and multi-step reduction arrows were checked individually. French's alternative state-pair iteration proof already avoids the faulty unparenthesized abstraction expansion. Search is described as a one-step body that calls its parameter, with recursion supplied by the Turing fixed point.

Coverage through C113: 1202 complete manual decisions per code, 3606 total. Unique chronological anchor validation has zero errors, zero duplicate IDs and no omitted hunks through C113. The third checkpoint replay is running; subsequent automatic rows remain provisional until native-text review.

## C114–119 review, 2026-11-29

C114 repairs the propositional-list guards and conditional branch delimiters without changing valid native punctuation. C115 makes the constant-free matrix languages explicit: the earlier Chinese Łukasiewicz repair had extended the matrix by falsity instead; the new English chooses the sublanguage, so the corresponding constant and its added truth function are removed together in the same affected matrix. The French finite-premise converse proofs and infinite-premise counterexamples are retained. Modal inadequacy is restricted to truth-functional modal operators. C116 explicitly permits structural rules and requires empty nondesignated positions for theorem sequents.

C117 distinguishes the 1959 S5-extension result from the 1963 accessibility generalization, and restricts world-invariance to necessity statements. Substitution instances are simultaneous, and modal logics contain tautological instances using each edition's established terminology. C118 fixes assignment-dependent world notation, standard-translation freshness, fixed-frame expansions and the monadic second-order restriction. French's k>=2 compactness witness is a valid prior repair and is retained. C119 restricts the soundness claims to models globally satisfying all substitution instances, states the K/Dual normality hypothesis, and completes the least-normal-logic intersection argument. Earlier valid derivation grouping and replacement-direction repairs are retained; Turkish and Chinese remaining errors are corrected individually.

Coverage through C119: 1278 complete manual decisions per code, 3834 total; chronological anchor validation reports zero errors, zero duplicate IDs and no omitted applicable hunks through C119. C110's additional English unmatched quote is recorded separately in english_errata_new.tsv. Source/glossary consultation claims remain scoped to materials actually opened in this run.

## C120–129 review, 2026-11-29

C120 adds consistency hypotheses and at-most bounds where absent, while preserving French prior equivalents, and corrects the modal iff. C121 reviews the full filtration construction: effective finite-axiom bounds, relevant-variable equivalence, closure under subformulas, quotient accessibility, S5 enumeration and completeness. Native partition terminology is retained. The tree, Euclidean-closure and nonemptiness changes are applied locally.

C122 reviews all 32 hunks, including finite common-prefix closure, complete branches, first-order infinite compactness, tableau rules and primitive-language restrictions. French already has a valid full compactness argument; Turkish and Chinese receive the missing argument. The French more-rules tableau was a valid proof of a different axiom, Diamond A → Box Diamond A, so its statement and seven-node tableau are replaced together to prove the corrected Box A → Box Diamond A. Merely retaining a valid but different conclusion would not have satisfied the hunk. C123 adds the necessary exchange steps and restricts the non-cut claim to atomic cases.

C124 distinguishes the two introspection counterexamples and updates announcement knowledge. The no-repeated-state hypothesis is added to the intended history semantics. French has an independently specified occurrence-index semantics that correctly permits repetition: its full clauses and example were read, the main bridge is restricted to unrepeated histories, and its repeated-history example is explicitly outside that bridge. C125–126 preserve natural grammar and clarify BHK verification functions; the constructive verification stipulation is distinguished from ordinary epistemic knowledge.

C127 adds zero and positive-index boundary cases, sequence suffix bounds, the exact Lindenbaum at-most-one condition, and the full fairness explanation where missing. C128 reviews the intuitionistic extension and satisfaction arguments: the earlier French closure proof is complete, while Turkish/Chinese require the additional steps. C129 makes the conspiracy scenario only one possibility and the no-other-killer assumption explicit, and separates Stalnaker's selected world from Lewis's tied closest worlds and no-minimum cases.

## C130–139 review, 2026-11-29

C130 fixes the minimum A-admitting sphere scope and restricts the S5 comparison to class-constant sphere systems. French's prior cofinal-sphere counterexample is valid and retained; Chinese's coherent M1 notation is retained, while Turkish's incorrect u subscript is fixed. C131 changes the hook symbol. C132 corrects predicative arity metadata, the cited pages and chapter metadata where needed.

C133 makes the right-inverse/Choice example precise and scopes the weak Z system without extra axioms. It also reviews the Pairing convention, Separation reference and relevant comments. C134 repairs ordinal metadata and the order-type proof; French already has a complete valid forward/backward argument. C135 distinguishes definability from provable totality and corrects hierarchy references.

C136 has ten substantive hunks: the hierarchy/rank argument requires every set to occur at a stage; graph definability is distinguished from function existence; finite-axiomatizability consistency is made explicit; beta, X, Y and N nonemptiness hypotheses and both relevant conjuncts are checked. Chinese's earlier transitive power-closed convention is retained because its definition supplies the required closure. Reflection is qualified by the available theory. C137 repairs the opening math delimiter in the comment. C138 is a native grammatical equivalent. C139 checks the recursion and cardinality passages and supplies the correct rank-function bounds, empty case and counterexample.

## C140–144 review, 2026-11-29

C140 distinguishes the impossibility of assigning measures consistently to every Banach–Tarski piece from the stronger and generally unwarranted assertion that each piece is nonmeasurable. The Vitali proof's separate situation remains intact. French's prior choice-set intersection and explanatory historical note are valid and retained. The Tarski–Scott singleton-rank argument now uses rank alpha+1 and first membership in V_(alpha+2); French's stronger arbitrary-singleton formulation and explicit empty case are retained.

The Vitali quotation is attributed to Weston's circle-with-spokes example and page 2. Hausdorff's punctured-sphere decomposition is distinguished from the full-sphere Banach–Tarski conclusion. French's existing removal/absorption proof and Chinese's full orbit-closed exceptional set and free-action argument are preserved; Turkish receives the missing absorption argument. The measure domain and rotation invariance are scoped to the appropriate sigma-algebra. The whole well-ordering proof was read: French uses a bounded Hartogs recursion with a fresh marker and Replacement; Chinese uses a persistent stop condition and restricts at the first stop; both are valid alternatives. Turkish receives the missing termination and set-function restriction.

C141's English number agreement is already grammatical natively. C142 checks all 18 introductory-proof hunks: witness conclusions retain all other hypotheses, nonemptiness and union premises are correct, section locators and metadata are updated, and equivalent local grammar is preserved. C143 fixes the Chinese document-class path, restricts the finite-construction induction claim, and updates arity and formula metavariables. French's single-formula/variable-quantifier induction is equivalent and remains. Chinese's full seven-constructor formula-induction recipe is corrected, without changing an unrelated earlier natural-number induction. C144's literal b symbols, k index and square-bracket terminology were already correct; the Chinese zero-dice base is a valid prior convention and is retained.

## C145 history review and source-based English erratum, 2026-11-29

C145 has twenty hunks. Turing's machine description is electromechanical, the 1941 date is corrected where necessary, and the proposal/disclosure chronology is expressed explicitly. Tarski's collected-work scope is published papers and abstracts. Russell's continued peace activism replaces an overbroad lifelong-pacifist description. Zermelo's appointments, 1926 date and student-denunciation/withdrawal sequence are corrected; French's earlier dates are preserved where already right, and the 1905 professor description no longer silently implies the later full professorship. Cantor's 1884 date and the tentative criticism/depression connection are correctly qualified. Julia Robinson's mathematical academy section, Gödel's thesis/degree distinction and collected-work volume contents, and Rózsa Péter's first female mathematician distinction are checked individually.

**English C145, biographies/gentzen.tex h3 contains a new factual error.** It changes the arrest actor correctly to local authorities but adds the date 5 May 1945. The primary witness account cited by the French edition places Gentzen's arrest at noon on **7 May**. Přemysl Vihan, “Zpráva o posledních měsících a dnech Gerharda Gentzena prožitých v Praze,” Pokroky matematiky, fyziky a astronomie 38(1993), 291–296, printed p294 (PDF p4), quotes Krammer's letter with that date twice; printed p293 describes the 5 May lecture. Consulted PDF: https://www.dml.cz/manakin/bitstream/handle/10338.dmlcz/139113/PokrokyMFA_38-1993-5_5.pdf . SHA-256 a20a52d9f23040fcdac731b99b4aa98521df36a72654d925eae543b1b7a8bd96, 937287 bytes, hash of the complete downloaded PDF; cited scope is printed pp293–294.

Granular decision agreed with root: reject only the newly added wrong date. French retains its existing sourced 7 May date; Turkish and Chinese retain their baseline no-date scope. All three adopt the valid corrected local-authorities actor. Reverting the whole hunk would restore a known actor error, so it is not appropriate. Exact old/new native paragraphs and the English error are recorded in manual_decisions.jsonl and english_errata_new.tsv. Other workers were notified. Unchanged French assistant-year context and unrelated biographical discrepancies are not silently rewritten.

## C146–154 review, 2026-11-29

C146 reviews the complete historical mathematical arguments. The Cantor interleaving example explicitly uses binary expansions with the canonical-expansion convention. French's prior valid missing-image construction uses .000101... and a forbidden representation of one half; it remains, with positive digit indexing. Turkish and Chinese receive the full canonical expansion, injectivity and missing .001010... argument; the previously claimed .1010... gap is in fact f(1,0). Dedekind's 1887 proof and 1932 publication are distinguished.

The Hilbert-curve section now has the four explicit contractions, ordered closed cells, parameter intervals, cell-center values, parity-dependent outer endpoints, linear interpolation and convexity/boundary containment. French already has a complete uniform Cauchy estimate and a stronger nested-cell/nested-interval surjectivity proof; both were read and retained. Turkish and Chinese receive the full uniform-limit and compact-subsequence three-error surjectivity argument. Continuity at a point now has the correct x0/delta/three-epsilon proof and relative-endpoint scope. The difference quotient is distinguished from its derivative limit; Berkeley's citation is XIII→XV, while IX is unaffected. The graph's negative tick is repaired.

C147 changes only French bibliography fields covered by the seven English hunks. Stalnaker's entry type/booktitle spelling, Tarski's year/title, Ramsey's publication year and the interchanged Cohen/Gödel volume/page fields are corrected. Sundstrom/year and Cheng's guide spelling were already correct. Citation keys and unaffected bibliographic fields, including French's local Tarski publisher/address, are preserved. No Turkish or Chinese bibliography is requested or added.

C148–154 are individually reviewed presentation/wording changes. Required displays, multline breaks, the program font size, the two-row Hilbert maps and the text-mode FalseCl occurrence are applied while retaining valid native mathematical variants. In particular, French QR1 keeps its proved K(d,j) bound, French OpenAssum keeps its proved sequenceBound convention, and French already displayed several corrected formulas. Pure English hyphenation or nonbreaking-space changes leave native words and layout intact under D004.

**Coverage:** 1565 complete content decisions per edition, all upstream and corrections through C154, plus seven French bibliography decisions (4702 records total). Chronological unique-anchor validation reports zero errors and zero duplicate IDs. Its only “missing” rows are the seven C147 bibliography hunks for each of Turkish/Chinese, which are outside the requested bibliography scope. Full replay is in progress; checker occurrence explanations, complete multi-statement coverage and terminology provenance remain separate final verification tasks.

**Method observation:** expanded native proofs require full local comparison. Existing valid proofs can use different bounds, encodings, stopping conventions, symbols or semantic extensions; copying English formulas into the nearest matching token can introduce a false change. All content hunks in these editions now have complete explicit manual decisions, so no provisional automatic completion is relied on for final propagation.


## Final local verification and later audit, 2026-11-30

All three editions have completed chronological review through C154 and explicit automatic-occurrence review. Current changed outputs are232 French,405 Turkish and372 Chinese files (1009 total). The mixed-line-ending serializer preserves unchanged line endings and removes spurious whole-file ending changes. Original/source attachments remain untouched.

The complete checker expansion covers every reported occurrence: French1233 math signatures,34 structural reports,1082 Latin runs and3 retained checker exceptions; Turkish1566,16,922 and2; Chinese1480,14,24 and3. There are no brace faults or chronological replay mismatches. Exceptions are preserved as exceptions, with exact recovered English provenance and separate checker-function comparisons. The latest local gate reports1009 checked units and zero unresolved checks. Full statement-span coverage accounts for781 formal hunks in each edition (2343 total); four French mapping ambiguities were resolved individually and no unresolved statement hunks or codes remain. These events report targeted review, not independent re-proofs.

The Latin explanation classifier was corrected during the final audit: a colon does not make native prose a label. A label now requires an identifier-shaped token with no whitespace inside the balanced first argument of a known label-bearing TeX command. French/Turkish prose such as the Turkish filtration comparison is classified as native prose with exact context. All1009 explanation records were regenerated without changing translation bytes.

The C120 similar-clause hazard was independently checked in all three final editions: the implication converse under prvIf retains lif, and the biconditional converse under prvIff has liff. Exact tagged passages and hashes are in c120_tagged_clause_audit.json. French and Chinese already supply the missing not-both-absent argument; Turkish carries the unchanged inference gap that the central English refinement records. No global proof certification is implied.

Terminology records distinguish supplied glossary/local decisions,29 opened and hashed external terminology sources, and explicit derived phrases. The dedicated TeX-command transcription audit repaired29 replacement blocks in24 decisions across20 units before final replay; the current outputs and checker hashes reflect those repairs.

### Hindi, Gujarati and Tamil cases

Source record: `records/indic/decisions.md`.


# Hindi, Gujarati and Tamil editorial decisions

The detailed per-hunk evidence is in `records/indic/manual_decisions.jsonl`. This note records the recurring cases requiring editorial judgment, the alternatives considered, and the rule chosen. It does not certify unresolved final checker or statement-coverage gates.

## Chronology, occurrence identity and local repairs

The alternatives were to apply the final English token delta to an already edited draft, or reconstruct the translation immediately before each source hunk. We chose chronological reconstruction from immutable originals, upstream first and then C1–154 (D010). Complete manual overrides contain every required edit in a hunk and suppress its provisional mechanical pass. This prevents a final draft from concealing a wrong provisional occurrence. Every replacement must match uniquely, but uniqueness alone does not establish that it is the right mathematical occurrence (D016).

Where a translation already repaired the source, we retained its valid statement or proof rather than reintroducing an error and then repairing it again (D002/D007). A historical sourcecorrection or translator note may still quote the old erroneous formula; these quotations are evidence, not current assertions, and were retained (D009). Newly changed English comments were reviewed rather than automatically ignored. Ordinary English grammar or rewrapping changes were marked English wording only only after reading the actual native sentence. Actual display/environment changes and appropriate typography were carried through (D004).

Concrete occurrence checks include C80's finite-support convention, which belongs to the definition containing Gamma Proves A, not the earlier definition of a derivation even where their native headings coincide. The three Indic canonical insertions were corrected to that exact later definition before final replay. C120's biconditional converse was checked inside prvIff while the separate prvIf conditional remains lif. In the modal truth lemma, the forward Box-inverse/Diamond conversion cites lem:box-iff-diamond; reverse successor existence continues to cite prop:diamond. These checks explicitly inspected the tagged branches rather than counting references.

## Mathematically equivalent native alternatives

The options in each case were to reproduce the English symbols literally, or preserve an already valid local convention expressing the correction. We retained the latter only after checking its definitions and proof obligations, under D007/D011. Principal cases are as follows.

- C87 proof search: Tamil defines k as the first fresh index, whereas Hindi and Gujarati define it as the current maximum. Tamil's k and k+1 therefore correspond to English k+1 and k+2. Its fresh indices remain unchanged; all three receive the corrected eligible-occurrence fairness argument.
- C87 invertibility: Gujarati uses k premises and a height bound n in both premises and conclusion. Its arbitrary-height statement already expresses height-preserving invertibility, so swapping n/k to imitate English would damage a consistent convention.
- C89–91 normalization: valid Gujarati derivation variants, descending Newman induction, explicit normalized common descendants and local branch notation were preserved. Hindi and Tamil received the missing actual-descendant/freshness/full-conversion reasoning. Tamil historical displays of invalid old trees were not silently edited into apparently valid historical quotations.
- C98 coding: Gujarati's SeqCode/NodeCode gates, finite formation certificates and independent sequenceBound path bound remain when they prove the corrected claim. Later C149 splits the lines of the same local bound B(d); it does not substitute English's different valid path bound.
- C104 beta function: Gujarati totalizes remainder by rem(0,y)=y. This is computable, and the beta construction uses only positive divisors 1+(i+1)d1, so the zero-divisor convention has no effect on the touched theorem. English's alternative value 0 is not forced into this edition.
- C110 lambda computability: ordinary application can erase an undefined inner computation. Hindi/Tamil receive the conditional successful-branch decoder construction and the no-normal-form failure argument. Gujarati's already valid strict-search/total-preliminary construction and its explicit local S abbreviation remain. C151's formatting-only change does not replace its shorter, differently written Kleene normal-form expression by the new English expression.
- C118 finite chains: Gujarati starts at n>=2, interprets every language constant in the chosen finite domain, and uses a nonempty default k=2. This valid local version is retained. The English n=1 case is read with the standard empty-conjunction convention; no false claim is made that n=1 itself invalidates the construction.
- C124 temporal histories: Gujarati uses occurrence indices, allowing a world to recur on a history. That convention is consistent and is retained; the source repair does not authorize forbidding repeated worlds.
- C128 intuitionistic tableaux: the common initial-prefix setup in rules.tex justifies the generated-branch intermediate-prefix argument. Gujarati already imposes a stronger freshness condition excluding existing extensions of the new prefix and supplies a direct witness-extension proof. It is retained. A suspected broad-scope English error was withdrawn after checking the actual chapter setup.
- C140 well-ordering: Gujarati's direct Hartogs argument and restricted map g|alpha already establish termination and the desired bijection; only the changed stopping-index inclusion needed repair. Native endpoint padding and empty-set cases were checked in each edition separately.
- C146 Hilbert curve: Gujarati already has a complete independent construction using closed cells Q(n,k), assigned parameter intervals, entry/center/exit linear pieces, a uniform shrinking-diameter bound, nested intervals for surjectivity, and a sqrt(5) same-or-adjacent-cell continuity bound. This was read and checked in full. We retained it rather than replacing Q by C and imposing the English compact-subsequence proof. Hindi and Tamil receive the complete corrected four-map parameterization, uniform Cauchy limit, compact-subsequence surjectivity and epsilon/3 continuity proof, including domain endpoints. The original Pythagorean display and untouched Jordan/curve-definition paragraphs remain.

## Directly dependent translator qualifications

Leaving a qualification that specifically diagnoses a now-repaired defect would misdescribe the new text; deleting independent translator content would exceed scope. We therefore change only the directly dependent qualification, under D012, preserving unrelated notes. In C146 Tamil, TA-HIS-005 correctly explains why the old pointwise-limit and output-neighborhood argument was not a proof. The note's opening now explicitly identifies the pre-correction source. The substantive historical diagnosis remains, while the new proof is no longer falsely said to lack uniform convergence or surjectivity. TA-HIS-004's parameter-domain comment and TA-HIS-003's binary-versus-decimal comment remain historical evidence.

## Further English errors and unchanged-context scope

The options were to silently broaden translation edits to every nearby defect, or distinguish the supplied change from unchanged context. We chose targeted scope. Every verified further English issue is recorded with exact corrected-English location and correction; unrelated native sentences are preserved unless a supplied-checker fault authorizes repair. A known defect is not described as background without fault found.

The Indic errata record identifies two unchanged C90 normalization/translations.tex problems: an i<n qualification is required for the universal major-premise assertion, and a sentence has malformed includes/contains syntax. It also identifies the incomplete negative-biconditional argument in normal-modal-logic/completeness/complete-consistent-sets.tex: excluding both sides present does not exclude both absent. The C120 connective change itself remains valid. Gujarati's original inseparability discussion has five D_S(n) object-language arguments contrary to its own historical note; the supplied C105 hunk changes different arguments, so those original occurrences were recorded as a known context issue pending checker scope rather than silently edited.

Suspicions that did not survive verification are not logged as errata: rank-zero cuts in the normalization theorem are excluded because the relevant cuts meet genuine compound elimination-major premises; the eta introduction's concrete distinct variables f and x do not undermine its later explicitly qualified general rule; the n=1 chain uses an empty conjunction; and C128 is scoped by the common initial-prefix setup. Earlier isolated concerns were reconsidered against the complete source context.

## Historical corrections and source verification

C145 raised the distinction between Cantor's first depressive illness and first hospitalization. The options were to transfer 1884 mechanically, retain the native 1894/1899 dates, or verify the historical evidence. We opened Deiser's chronology, whose May 1884 entry explicitly records a stay in Halle, and Dauben's printed p.282, which calls 1899 the first year since 1884 with surviving hospitalization evidence. The evidence supports 1884, so all three editions receive it. The exact citation, URL, page/section, SHA-256 and hash scope are in `source_checks.jsonl`. Deiser's hash is of downloaded HTML; Dauben's is of the actual opened UTF-8 retrieval representation, not a claimed book/PDF hash. Raw downloaded/extracted source material is outside the deliverable.

The new Gentzen May 5 arrest date is incorrect according to the team's opened primary Krammer testimony in Vihan (1993), printed p.294, which says May 7 at noon; May 5 was the lecture date. Following D019 and the user's baseline rule, these editions retain their undated baseline at that place while adopting the valid local Czech authorities actor correction. We do not introduce a different date into previously undated passages. The primary source was opened by the French/Turkish/Chinese reviewer; this worker does not claim an independent opening. The central English erratum carries the exact source evidence.

Other supplied history corrections distinguish proposal from eventual engagement breakdown, paper/abstract publication, full professorship, Péter as the first female mathematician elected to the Hungarian Academy, and collected published versus unpublished works. Each affected native paragraph was read; correct prior local dates and qualified claims were retained.

## Terminology, source hashes and layout

Glossaries govern first, then actual own-unit usage. Terms introduced by the run are stored with each manual record and merged into TERMS_USED. Regular combinations whose components are established are marked derived, not attested as whole phrases; neither search snippets nor a cited work not opened are claimed as attestations (D013). This applies, for example, to weak/full/principal beta conversion compounds, strict partial operations, process-name Skolemization, and the new Hilbert parameterization/uniform-convergence descriptions.

The postorder investigation opened the CSTT English–Hindi Computer Science glossary at printed p.102 and the Ezhil Language Foundation Tamil binary-tree article's traversal list. Raw CSTT PDF attempts returned HTTP 503; the stored hash is explicitly for the retrieved representation actually opened, not for raw PDF bytes. Hindi पश्चक्रम and Tamil தன் பின் வரிசை follow those sources; Gujarati પશ્ચક્રમ is explicitly derived after the search failed to supply an opened native attestation. Metadata is in `postorder_source_fetch.json`. Ker's Lambda Calculus notes, Hilary Term 2009, Theorem 3.2.3, printed pp.35–36 (PDF pp.47–48), were independently opened for C110; the raw PDF hash and URL are in `ker_normalization_source.json`.

The mixed-ending audit found 373 requested Hindi units and 10 Gujarati units with both LF and CRLF. Whole-file newline normalization would violate preservation. The shared D015 serializer now preserves unchanged line endings and final-newline presence; normalized anchor matching does not authorize byte changes outside the reviewed spans. Only genuinely changed complete files belong in out. C147 applies only to Hindi's own bibliography here; Gujarati and Tamil use the English bibliography (D018). Citation keys stay unchanged even where the corrected year differs from the key.

The final supplied-checker and statement-coverage records are generated against current output hashes. Candidate span generation is evidence for locating statements, not a claim of independent reproof. The chronological sentence-by-sentence mathematical comparison is recorded as a targeted proof check of the affected translation; grammar-only background events do not claim a new proof. Any known unchanged-context defect is explicitly excluded from such a certification. No TeX compilation is claimed.

## Final diagnostic repairs and source refinements, 2026-11-30 01:38 UTC

The final diagnostic pass identified actual implementation mistakes. We repaired them instead of explaining them away. Five paragraph replacements had dropped an existing proof opening: C101 verification in all three editions and C122 modal-tableau completeness in Hindi and Tamil. Each opening was restored at its original place. The original broken output hashes, actual checker commands and structural faults remain in `checker_repairs.jsonl`, followed by the current repaired hash and successful structural result. Remaining mathematical signature differences are explained separately, not reported as checker OK.

Hindi's own bibliography initially had complete C147 decision rows without a materialized file, because the shared content replay does not write bibliography units. The explicit bibliography materializer now applies all seven reviewed entries to the immutable original, preserving line endings. A later actual-entry review found that a short year anchor changed the Tarski citation key instead of its year field. The final entry retains `Tarski1981` and changes only its year to 1986 and title to *Collected Papers*. The field-scoped replacement and its generator are corrected; the faulty and final hashes are preserved in `bibliography_repairs.jsonl`. The supplied checker still raises the genuine missing-English-snapshot exception for this bibliography; the parent has independently read all seven original/final entry pairs and records its recovered-English comparison. This exception is not labelled OK.

The secondary semantic audit found three further live errors in our authored output: Hindi C146 retained unbounded-growth wording where the corrected difference quotient converges; Hindi and Tamil C80 omitted the finite-premise witness sentence; and Hindi C98 inserted an extra opening square bracket before rule16 because a short prefix for rule1 also matched rule16. The exact new sentences and display are repaired, the generators are narrowed to the intended occurrence, and the actual final passages were read by both the owner and the independent reviewer. Gujarati already had the finite-premise clause, and the Gujarati/Tamil C98 displays were separately checked and did not have the bracket error. Hindi C143's directly dependent footnote now says the previous source version had the malformed token, preserving the rest of its historical diagnosis. `late_semantic_repairs.jsonl` retains the faulty hashes and current results.

Terminology received two source refinements. The opened CSTT *Fundamental Glossary of Mathematics (Computerised Database)* scan directly attests रैखिक अंतर्वेशन at printed p.73/PDF p.92; printed p.94/PDF p.113 supplies एकसमान अभिसरण within the compound “point of uniform convergence”; printed p.31/PDF p.50 supplies प्रतिवेश in a neighborhood compound. Longer new Hindi combinations remain explicitly derived where only components are attested. Tamil University's published *அறிவியல் களஞ்சியம்*, volume9, printed p.946 (scan966), gives சீரான குவிதல் for uniform convergence; the opened page's retrieved HTML hash is labelled as HTML, not as a PDF hash. Exact URLs, pages and scopes are in `hilbert_terminology_sources.json`. The new Tamil primitive modifier was also reconciled to the edition's established மூல usage in `pl:syn:fml`, rather than claiming an unattested original use of ஆதிநிலை. These source representations remain outside the deliverable.

Gujarati's three formal-span ambiguities were resolved individually: C20's omega-consistency definition is distinct from its following theorem despite an erroneous old English label, and C55's power-set proof maps to native proof2 because the edition adds an earlier diagonal proof. The corresponding proposition4 uses a valid Cont(Y)/exact-range formulation; unrelated later proofs were excluded. The statement records describe changed-passage comparison and explicitly exclude the known untouched C90 and C120 English context defects recorded centrally as EN-007/EN-008/EN-009. The fresh GU/TA records cover all applicable source hunks and are subject to any further concrete secondary-review finding before packaging.

### Automatic protected-hunk audit

Source record: `records/root_auto/decisions.md`.



## Unchanged filtration illustration

The defective no-accessibility/existential-box illustration in filtration introduction is identical at the pin, 2e19 and corrected English lines87–89. It is not changed by any supplied hunk. Preserve Punjabi there; retain the prior valid Indonesian/Javanese universal-accessibility repairs. The new source erratum is recorded separately; no out-of-scope native correction is claimed.

## Punjabi BHK fixed-parameter notation (2026-11-30)
The original intuitionistic-logic/introduction/bhk-interpretation.tex names the output of h_g(M) as k_M at its first prose occurrence but uses k_{g,M} consistently afterwards. The sole supplied upstream hunk changes the tagged injection payload M2 to M1 elsewhere. C125 changes the output wording and missing formula marker C, without changing this function name. Retain the original notation; do not attribute it to automatic propagation.

The final Gujarati secondary review raised the same naming variation. Root reread corrected English lines96–110: g is fixed while constructing h_g, so k_M can suppress that fixed parameter and the following definition k_{g,M}(N)=g(tuple{M,N}) makes the dependency explicit. No false mathematical assertion or missing source-authorized replacement was established. The earlier description as an inconsistency was stronger than the evidence; this is not an additional English erratum or a reason to alter untouched native notation.

## Completed automatic occurrence queue — 2026-11-30 00:27 UTC

All 332 distinct queue hunks (807 edition-hunk reviews) through C112 are now covered by complete exact-context decisions. Each entry was read against chronological pre-hunk native text, with special attention to prior repairs, local parity/index conventions, negated prose, historical correction notes, and dependent translated wording. The writer guards caught two ambiguous or overly broad anchors before their records were appended; narrowed anchors preserve non-target text. A final queue-to-manual reconciliation found no missing decisions. Final output replay/checker integration remains parent-owned.

### Hindi automatic-occurrence findings

Source record: `records/indic_hi_auto/occurrence_findings_121_213.md`.


# Hindi automatic occurrence audit, queue indices 121–213

Reviewer: `/root/edit_arabic_pashto`. All 93 assigned queue entries were read against the chronological native text and the applicable English delta. Exact edit anchors were checked in context, including repeated tree labels, branch direction, formula position, and local indexing conventions. The authoritative decisions are in `manual_decisions.jsonl`; the `indic_hi_auto_121_130.py` through `indic_hi_auto_201_213.py` scripts reproduce this assigned review.

## Corrections to the provisional automatic results

- **Indices 151 and 152; C77, first-order-logic/sequent-calculus/proving-things.tex, hunks 3 and 4.** The automatic engine reported already complete, but the third and fourth conditional-example trees still labelled an antecedent exchange as `RightR{Exchange}`. Earlier corrected `LeftR` occurrences were insufficient evidence for these later trees. Each affected full tree now has a scoped `LeftR` replacement. The fourth tree's genuine succedent exchange remains `RightR`.
- **Index 169; C87, proof-theory/proof-search/completeness.tex, hunk 2.** The mathematical arity correction was already present. A translator note still described the source defects as current. Its opening now dates them to the previous source version, under the agreed historical-note policy D012; quoted historical content is preserved.

## Context checks that mattered

- Hindi's proof-search algorithm defines `k` as the maximum existing index. The two C87 eigenvariable corrections therefore require `k+1`; an edition that defines `k` as the first unused index would require a different no-change decision.
- C88 topmost-cut hunk 8 changes the later conditional-reduction premise by weakening with B. The earlier original implication-left premise with the same subproof name remains unchanged.
- C89 implication-introduction and weakening changes were checked against their individual branches: a no-discharge introduction loses its discharge label; genuine discharge and right-weakening branches keep theirs.
- C90's normalization example uses `delta_1` for the independent proof of A and `delta_2` for the conditional-introduction branch. Only the selected independent premise label changes.

This record closes the assigned occurrence-review queue. It does not assert that final Hindi replay, checker residual explanations, or full statement coverage have passed; the parent reviewer owns those subsequent gates.

### Gujarati automatic-occurrence decisions

Source record: `records/indic_gu_auto/decisions.md`.


# Gujarati automatic protected-occurrence audit

The queue was frozen from every remaining Gujarati upstream/correction hunk through C140 without a complete manual row. It contained 157 hunks; later corrections already had explicit reviews from the Indic worker. Every queue entry was read in chronological English and actual Gujarati context. Where the initial locator excerpt missed the relevant clause, the complete native occurrence and surrounding proof were inspected separately.

All 157 now have authored complete manual decisions: 31 applied, 124 already so, and two English-wording-only. The records preserve exact old/new anchors for applied edits and individual evidence for unchanged passages. Historical `sourcecorrection` quotations are kept as history, never treated as live formulas requiring replacement.

## Preserved native variants and rejected automatic matches

1. **C2, relations-as-sets h1:** Gujarati explicitly defines `I=Id{Nat}` before using `L union I` and `G union I`. Those uses already denote the corrected relations. D007 preserves this declared local abbreviation; the three provisional replacements are omitted.
2. **C54, second-order compactness h1:** The original native clause permits a positive upper bound from full Gamma while excluding larger requirements from finite Gamma0, and OLSOL-012 states the default k=1 case. Changing its first membership to Gamma0 would temporarily introduce a false claim when no cardinality sentence occurs. D007 retains the valid prior passage. The later C108 correction explicitly states the maximum/default construction; the Indic owner rebased that row’s old anchor from Gamma0 to Gamma without changing its final replacement. Final chronological replay validates both.
3. **C87, sequent-calculus translations h1:** The intended sentence already identifies G1c as allowing arbitrary identity axioms. The automatic match instead selected the later statement that those sequents are provable in G3c. That occurrence is required by the translation theorem and is preserved. The entire native paragraph is already correct.

## Particularly similar occurrences checked

The two C49 negation rules were distinguished by their actual sequents: the first repaired LeftR was already present, while the later antecedent introduction still needed LeftR. Earlier legitimate RightR steps were retained. C88 midsequent h5 was checked at the transformed tree with pi2-prime; only its weakened right subproof becomes pi3-prime, leaving the original pi3 unaltered. C75’s inserted formation-sequence guard was checked against the Indic owner’s matching closing brace after the example.

## Preservation and verification

The trichotomy formula replacement preserves its existing single-line layout instead of importing source line wrapping. All other accepted protected edits were checked for the intended occurrence and context. The worker did not write translation outputs; the Indic owner was notified to replay with the shared per-line-ending serializer and then regenerate final checks and formal events.

A dry chronological application across all 1,481 applicable Gujarati content hunks reports no missing manual rows and no exact-anchor errors. This establishes complete executable decisions, not independent proof verification of every unchanged theorem. The all-unit checker and statement-event audit remain the Indic owner’s final stage.

No new native technical rendering was introduced by these 157 protected edits. Changed glossary tokens refer to the edition’s existing sentence/formula and denumerable entries; no external terminology source was needed.

## Method observation

Token alignment was useful for generating candidate edits, but uniqueness did not establish the intended clause. The G3c false match selected a unique occurrence in a nearby valid conclusion after the intended clause had already been repaired. Reading the full local argument prevented that regression. Prior explicit correction notes made many already-so judgments fast to verify, provided their obsolete quoted formulas were kept separate from the live statement. The queue count and statuses are measured; no artificial per-hunk timing or independent-reproof claim is added.

### Tamil automatic-occurrence findings

Source record: `records/indic_ta_auto/occurrence_findings.md`.


# Tamil automatic occurrence audit

Reviewer: `/root/edit_arabic_pashto`. Scope: all 192 remaining automatic-complete hunks frozen in `automatic_queue_through140.json`. Every entry was read against the actual chronological Tamil passage and its English delta. The authoritative decisions include specific evidence for no-change cases and exact native replacements for required edits. No source text was edited.

## Changes to provisional automatic decisions

- **Index 28, upstream cardinals/classing.tex h1:** the Tamil proof already gives the finite-successor closure argument. Its `finitecardisoequal` citation belongs to a separate comparison about distinguishing finite ordinals. Replacing that token would misdescribe the new reference. The corrected `defnomega` citation is inserted at the actual closure claim; the valid comparison is preserved.
- **Index 124, C73 infinite/dedekind-algebra.tex h3:** Tamil already states that the function's source and target are both A. The automatic added `f:A→A` annotation would repeat the existing explicit prose condition, so the hunk is recorded as already satisfied.
- **Indices 130–131, C77 first-order-logic/sequent-calculus/proving-things.tex h3–4:** the engine reported already complete although the third and fourth trees still labelled an antecedent swap `RightR{Exchange}`. Each is now corrected with a unique whole-tree anchor. The genuine succedent exchange near the top of the fourth tree remains `RightR`.
- **Index 166, C87 proof-theory/sequent-calculus/rules-proofs.tex h2:** the native permutation example is already `D,E⇒D` versus `E,D⇒D`. Both sides have the same succedent. The source's E-based correction must not change only one native succedent to E; the valid D-based example is preserved.
- **Index 167, C87 proof-theory/sequent-calculus/translations.tex h1:** the rewritten native base case correctly says a non-atomic identity need not be a G3c axiom but is G3c-provable. Every G3c occurrence in that paragraph is appropriate. The English change to a G1c mention is already represented by this valid distinction, so the automatic token replacement is suppressed.

## Occurrence distinctions explicitly checked

The Lindstrom subsequence correction changes the sequence member `M_n` and preserves the later union model M. The back-and-forth proof defines its even stage by `n+1=2r`, so its required range element is `b_{r-1}`. In the cut-reduction proof, several repeated `pi_2''` fragments occur in both the standalone reduction and a later combined-tree recap: h8 is anchored through the standalone tree's `DisplayProof`, preserving the later recap. Partial short anchors were rejected by the exact-match validator before any decision was written. The midsequent `pi_3'` correction likewise selects the transformed premise with the additional universal formula, preserving the original proof label.

Other no-change decisions retain explicit prior Tamil source repairs, including corrected arities, formula markers, proof-rule directions, quantifier parentheses, and already repaired derivation trees. Each decision cites the specific native mathematical relationship rather than treating the presence of a replacement token elsewhere as sufficient.

The assigned occurrence-review queue is complete. Final Tamil replay, checker residual explanations and statement coverage belong to the Indic reviewer and are subsequent gates; this record does not claim those gates have passed.

### Delegated correction tail

Source record: `records/root_tail/decisions.md`.


# Root-language tail review: C136–C154

All applicable tail hunks were read against chronological native text and recorded explicitly:334 complete rows, including327 content rows across Indonesian, Javanese and Punjabi and7 Javanese own-bibliography rows. All exact replacement anchors validated. Upstream/C1–135 review is attributed to the parent and root_auto reviewers; this worker owns the tail and the later Indonesian residual audit.

## Mathematical judgments

C136 adds nonempty reflection witnesses and minimal nonempty transitive models; Javanese retains its valid stronger transitive/potent formulation and explicit consistency scope. C139 gives correct rank bounds for function spaces and handles empty domain/codomain separately. C140 distinguishes nonmeasurability of at least one Banach–Tarski piece from the stronger Vitali situation, scopes measures to the chosen sigma-algebra, fixes singleton rank versus first hierarchy membership, distinguishes the punctured sphere from the full-sphere absorption argument, and preserves valid native well-ordering stop conventions. C142 keeps witness conclusions dependent on every remaining hypothesis; repeated clause and section-title references were checked locally. C143 limits finite-construction induction to the relevant syntactic formation system, preserving valid arity/variable conventions.

C146 establishes a canonical binary-expansion convention including the endpoint1, positive digit indices, injectivity and a genuine missing interleaved value. The previously alleged .101010… gap is f(1,0). Javanese already had a valid different missing-image proof and retains it. The Hilbert construction now specifies four affine maps, ordered closed cells and parameter intervals, centers, parity-dependent endpoints and reflection, linear interpolation, boundary containment by convexity, a uniform Cauchy estimate and completeness, and a compact-subsequence surjectivity argument. Indonesian retains its previously valid epsilon/3 continuity proof, now supported by the uniform estimate and with relative endpoint neighborhoods explicit. Javanese dependent warnings are updated only where the new proof resolves their stated concern.

C148–154 are individually checked display/wording changes. The QR1 quantifier layout retains every bound and conjunct; Javanese keeps its equivalent conjunct order. Existing local Deriv and OpenAssum layouts/proofs are preserved where already correct. The new Hilbert maps are in a two-row align display. Javanese has no matching inline Kleene equation or no-discharge if-clause in its equivalent proof variants, so those presentation-only source changes require no unrelated edit.

## Historical and bibliographic judgments

The valid C145 Gentzen arrest-actor correction is applied, but the newly inserted5May1945 date is rejected. Baseline no-date scope is retained in these three editions. The opened primary witness account is Přemysl Vihan, “Zpráva o posledních měsících a dnech Gerharda Gentzena prožitých v Praze,” Pokroky matematiky,fyziky a astronomie38(1993),291–296; printed pp293–294 distinguish the5May lecture from the7May noon arrest. URL:https://www.dml.cz/manakin/bitstream/handle/10338.dmlcz/139113/PokrokyMFA_38-1993-5_5.pdf . Complete downloaded PDF SHA-256:a20a52d9f23040fcdac731b99b4aa98521df36a72654d925eae543b1b7a8bd96;937287bytes. Javanese’s existing cautious qualifications about the later imprisonment context are retained. Cantor’s Javanese May1884 depressive-episode wording and separate later clinic stays are preserved. The later central primary-source check supports1884 hospitalization in the English correction; that verification belongs to the Indic reviewer, not this worker’s earlier source consultation.

Javanese C147 uses its own bib/jv-open-logic.bib path. Cohen/Gödel fields were already correct; the other requested entry fields were repaired, preserving citation keys and unrelated entries. bibliography_paths.py maps the English source path to the native output path for the shared checker and scope gates; no source bibliography was copied wholesale into another edition.

## Audit and provenance

Source files were never edited. Output replay uses the shared per-line-ending serializer. Two quote-delimiter transcription defects in the new C142 section-title references and three C146 word-choice typos were corrected before final replay. Tail terminology has20 explicit records with glossary/local precedence, exact primary-source metadata for Indonesian terms and transparent derived status for unverified compounds. Numeric binary expansion in Punjabi uses پھیلاؤ, distinguished from language/model expansion ودھایا روپ.

The Indonesian final audit is recorded separately in records/id_review. Its actual occurrence pass found a missed prose Sequent macro, a missed !B marker and a C120 wrong-similar-clause replacement, all reported to the parent for correction in the original authoritative rows. These discoveries show why global signature counts do not suffice to establish correct local application.

### Javanese diagnostic review

Source record: `records/jv_review/decisions.md`.


# Javanese residual and statement review

This supplementary review follows the complete chronological hunk reviews by the assigned team reviewers. It audits the actual final occurrences and maps their affected formal statements; it does not claim an independent re-proof of every theorem.

## Final checker review

The supplied checker was refreshed against all 259 changed Javanese units, including the edition's own bibliography. The full extractor reconstructs the English snapshots missing from the sparse attachments and preserves the original command's exception. The two exceptions concern the missing English pin bibliography and the missing corrected `filtrations-def.tex`; neither is labeled an ordinary OK result. Each has its traceback-bound explanation, reconstruction provenance, and manual formula/label/reference comparison record.

All 1,108 remaining literal math-signature discrepancies, 28 structural discrepancy reports, and 1,154 Latin detector runs have individual final-hash-bound records. The initial full math scan was followed by separate scans of retained old signatures and absent newly added English signatures, then focused readings of native variants. After the final replay, 15 changed or new math signatures and 79 new Latin runs were read with their surrounding passages. The final differential review found no further authorized omission.

The native Cantor plane proof keeps its valid one-sixth non-surjectivity example and its `align*` display. Its canonical binary convention already allows `0.101010…` as `f(1,0)`; the final passage now says so explicitly and bounds digit indices by `n≥1`. The extra display is the existing correct counterexample, not an unremoved erroneous English display. The Hilbert curve paragraphs now carry the explicit cell parametrization, uniform estimate, compactness argument and endpoint continuity proof. The second-incompleteness derivation retains its already correct provable biconditional and localizes only the requested justification wrapping. These cases have specific explanatory notes in the serializer rather than count-only acceptance.

All 16 retained colon-containing identifier occurrences are genuine no-space labels in TeX reference/conditional command contexts. Colon-containing Javanese sentences, including the Hilbert preimage sentence, remain classified as native prose. The detector splits accented letters and removes math, explaining many short fragments without implying untranslated English.

## Formal statements

The final candidate sequence contains all 1,541 applicable content hunks and identifies 771 formal hunks, with no incomplete manual review, blocked chronology, edit error or ambiguous mapping. The authored coverage audit preserves all English-before/after spans and selects all corresponding final native statement IDs. The 284 hunks requiring ordinal correspondence retain their stable environment order; their mapping list was reviewed, including the corrected C80 finite-support paragraph in the third, derivability definition. The remaining mappings use labels or exact statement bodies. The resulting 807 events retain the actual hunk review evidence and explicitly describe a targeted translation comparison rather than an independent re-proof.

The final exact-hash checker and statement gates both report zero unresolved items. Central English refutation/refinement events are owned by the root reviewer and are not duplicated here.

## Supplementary terminology

Seven C145–146 terms absent as complete entries from the supplied glossary are recorded in `terms_used.tsv`. The edition's existing `parameterisasi` is reused. The opened Javanese `Statistika` page supplies the complete phrase `matématika terapan`. The interpolation and polygonal web witnesses are identified as limited localized lexical evidence, not as native specialist validation. The International Science Council page explicitly discloses automatic translation, so `jabatan profèsor penuh` remains marked derived rather than independently attested. `konveks` and the new uniform-convergence compound are likewise marked derived, with the borrowing/compound derivation and failed bounded attestation search disclosed. The source metadata distinguishes raw-page hashes from the one captured opened-page-response hash necessitated by a direct HTTP 403. No fetched source copy or extraction is included in the deliverable.

The historical concern about Cantor's 1884 hospitalization was referred to the Indic primary-source reviewer. That reviewer confirmed the date from Dauben chapter 12, page 282 and Deiser's May 1884 chronology; the root reviewer accepted the evidence and closed the hold. The shared primary-source metadata is maintained by that reviewer, and no Javanese correction was reversed.

## Late C120 occurrence correction

After the initial final gate, the Indonesian checker reviewer found that an unscoped C120 replacement in the root group had changed the implication converse instead of the already correct biconditional converse. The root reviewer changed the Javanese row to `already so` and replayed it. This worker independently read the original implication and biconditional cases and their both-absent contradiction, then refreshed all checker and statement records. The file now matches its unchanged source and is correctly omitted from out/. Current totals above reflect that correction. An additional focused audit of 29 short protected/formula-starting anchors in C113–154 initially accepted the truth-lemma reference incorrectly; the subsequent correction is documented below. Its selection and individual contexts are recorded in `late_short_anchor_audit.json`.

## Second C120 reference distinction and retraction

The Indonesian reviewer subsequently identified another incorrect root-group replacement in `truth-lemma.tex`. The Javanese forward `prvBox` conversion already cites `lem:box-iff-diamond`. The sole remaining `prop:diamond` reference occurs in the reverse direction, where it provides the existence of a complete consistent witness world; replacing it by the equivalence lemma is invalid. This worker’s first focused short-anchor audit wrongly accepted that occurrence, and that acceptance is explicitly retracted in the per-anchor record. The root reviewer withdrew the Javanese replacement and replayed the edition. Arabic, Classical Arabic and Pashto already have no-change overrides at this hunk and retain the correct distinction. All checker hashes, occurrence explanations and statement evidence were then refreshed. The final 259 changed units (including bibliography), 771 formal hunks and 807 statement events pass the scoped exact-hash gates with zero unresolved items; the output-byte preservation gate likewise passes. The withdrawn truth-lemma edit leaves that input unit unchanged, so it is omitted from out/.

### Punjabi diagnostic review

Source record: `records/pnb_review/final_review.md`.


# Punjabi final diagnostic review

The final replay contains all 1,565 applicable content hunks, with no exact-edit errors. The supplied checker was executed on all 435 changed content units. The expanded review has 635 distinct literal mathematical signatures, nine structural reports, 26 new Latin detector runs, no brace faults, and four explicitly recorded checker exceptions. Each diagnostic has its exact current output hash, occurrence counts, locations, chronological origins and an individual explanation.

The earlier full residual review detected and repaired the missing outer parenthesis in the isomorphism display, the stale composition-lemma index/function name, and the stale boxed-conjunction endpoint in modal completeness. The finite-support paragraph in the natural-deduction rules unit was moved to the actual derivability definition rather than the earlier, similarly titled derivation definition. These corrections are in the final replay.

After the final C136–154 replay, the remaining newly affected signatures were read against their English counterparts:

- Public-announcement semantics has the same formula and updated world marker; the retained native sentence-ending period accounts for the comma/period literal difference.
- The second-incompleteness derivation has the same ten mathematical steps and G2 labels; its line-broken explanations are Punjabi text arguments. The conjunction, internal provability expressions and final consistency implication match.
- The q-is-ce display incorporates the previously reviewed computation-predicate correction before its final reflow; the removed old existential signature is not a missing new formula.
- The string-concatenation example changes the remaining bare `b` to the upright object-language letter in the second decomposition; both alternative concatenations are preserved.
- The well-ordering construction uses containment as the stop condition. The localized stop/otherwise text is the sole additional literal difference in that aligned display.
- The finite-axiomatizability argument includes nonemptiness for both outer and inner transitive models, and carries the same relativized and unrelativized formulas through its proof. The final reflow retains the Punjabi descriptive rendering of potency.
- The inductive-construction example repairs the corrupted formula metavariable in both argument and result, while retaining the native math-delimiter spacing.

All 26 Latin runs were inspected in their original TeX contexts: identifiers and tag lists are checked as complete, whitespace-free command arguments, the document-class filename is retained as code, and the two English terminology bridges are part of the edition’s existing bilingual explanatory convention beside complete Punjabi prose. The four missing-snapshot checker exceptions retain the actual tracebacks and specific manual formula/label/reference comparisons against the reconstructed chronological English text.

The formal-span review covers all 781 touched formal hunks with 817 events. No statement-mapping ambiguity remains. These events record targeted translation checks or background carry-through; they do not claim an independent re-proof of every theorem.

A further occurrence review read all 105 selected short protected-token anchors in C113–154 in their chronological native contexts. The conditional/biconditional clauses in C120 were checked separately, and the truth-lemma reference was checked by its mathematical role: the forward accessibility conversion uses `lem:box-iff-diamond`, while the reverse witness-existence assertion retains `prop:diamond`. Punjabi's scoped replacement addresses the forward clause correctly. This distinction also exposed and prompted withdrawal of wrong-occurrence replacements in the Indonesian and Javanese editions.

That review found one terminology error in the new C122 arbitrary-premise completeness paragraph. The consistency claim now uses the glossary's `بے تضاد` (PNB-T549), in agreement with the edition's canonical-model terminology. The superficially similar `مستقل` is retained where it correctly denotes a truth constant. The corrected authoritative hunk has been replayed and the diagnostic and statement records refreshed.

### Indonesian diagnostic review

Source record: `records/id_review/decisions.md`.


# Indonesian final residual and occurrence audit

The root, root_auto and root_tail records provide the complete chronological hunk review. This later audit inspected the expanded checker diagnostics and formal statement mapping, then read the actual remaining old-signature occurrences and short protected anchors. It does not claim an independent re-proof of every theorem.

## Concrete findings and closure

The 68 retained-old-signature cases were read in their actual native context. Three real defects were found: an upstream conjunction-right prose premise still used the proof-tree-only `fCenter` command; a C90 minor-premise formula lacked its `!B` marker; and a C120 biconditional edit had hit the similar conditional clause. The authoritative root decisions repaired the first two and withdrew the third. Final clauses and hashes are retained with each finding in `retained_old_signature_audit.json`.

The further C113–154 audit read all 51 short protected/formula-starting replacement anchors together with their chronological source and native paragraphs. It found one additional wrong occurrence in C120 `truth-lemma.tex`: the forward accessibility-conversion reference was already correct, while the proposed replacement changed the separate reverse existence citation. Root withdrew this edit. The actual final text now retains `lem:box-iff-diamond` for each conversion and `prop:diamond` for existence. All 51 individual judgments, including the historical faulty anchor and final verification, are in `late_short_anchor_audit.json`.

## Final evidence

The stable replay contains 391 changed content units. All 1,565 applicable content hunks have complete authoritative manual rows. The full checker expansion has 1,161 literal math-signature discrepancies, 15 structural reports, 1,807 new ASCII/Latin detector runs, no brace faults and no replay mismatches. Each diagnostic occurrence has its exact context and source-hunk evidence. Four original checker exceptions arise from absent sparse English snapshots; their original traceback is preserved and the comparison is rerun with exact chronological reconstruction. These exceptions are not represented as OK commands.

The 818 authored statement events cover all 781 formal hunks, with no unresolved formal-span mapping. Final `audit_gates.py id` reports 391 checked units, zero unresolved checks, 781 formal hunks and zero unresolved statement hunks/codes.

The original incomplete not-both-absent argument in C120 is covered by the central English refinement record; retaining the native corresponding passage is not a certification of that unproved inference. The independent corrected-English refinement events belong to the central English review, avoiding duplicate or global theorem refutations.

## Method observation

The initial signature expansion efficiently isolated residual formulas, but exact token counts alone could not detect two wrong-clause edits. Reading the tagged conditional/biconditional cases and the forward/reverse truth-lemma references was decisive. Anchor uniqueness establishes executability, not semantic alignment. The short-anchor audit records that distinction explicitly; a complete hunk review remains the authoritative unit of work.

### Hindi diagnostic review

Source record: `records/hi_review/final_review.md`.


# Hindi final diagnostic and occurrence review

Reviewed on 30 November 2026 by GPT-6 Astra Pro; effort setting not exposed. This is the current review after the final C80, C98 and C143 repairs, not the earlier provisional acceptance.

## Scope and result

All 1,565 applicable content hunks have complete chronological authored decisions, with upstream changes first and C1–154 next. Hindi's own bibliography has all seven C147 decisions and its complete changed file is present. The output contains 480 changed content units and one changed bibliography, 481 files in total. Replaying all 541 requested Hindi content/bibliography paths produces exactly those 481 changed files, with no omitted changed unit, unchanged output copy, replay error or line-ending preservation fault.

The unchanged supplied checker has been executed on the current output hashes. There are no unresolved checker or statement-coverage gates. The expanded residual diagnostics contain 471 mathematical signatures, one structural report and seven Latin runs, each with its own explanation and actual occurrence/origin evidence. All brace checks pass. Eight requested checker invocations raise missing-English-snapshot exceptions; their actual tracebacks are retained, their comparison states are reconstructed from the supplied chronology with recorded hashes, and each exceptional unit has a specific manual formula/label/reference comparison in its explanation. These exceptions are not reported as successful checker runs.

The sole residual structural report concerns propositional soundness: the original Hindi already has the full reference to the second semantic-facts item, so English's new shortened reference does not require a duplicate command. The seven Latin runs are the inspected class filename, label/reference arguments and tag lists; their exact contexts are recorded. They are not untranslated replacement sentences.

## Occurrence and mathematical review

The primary review read the corresponding affected native passages for every chronological hunk, including the separate automatic-occurrence audit. Root subsequently read late short-anchor entries 1–80, and the Arabic/Pashto reviewer read entries 81–112. The latter detected C146's retained growth-without-bound wording in the newly corrected difference-quotient sentence. It now states convergence to the desired gradient, and the actual replayed sentence was reread.

A secondary mathematical review read 140 individually documented rows from the earlier 474-signature snapshot: all 50 unchanged retained signatures, 55 new English mathematical signatures lacking an exact native match, and 35 new native mathematical signatures absent literally from English. It found the omitted C80 finite-premise-witness sentence, the duplicated C98 opening square bracket before rule 16, and the C143 translator note that still described the repaired source in the present tense. All three were repaired in their original authored decisions, replayed and personally reread. Tamil shared the C80 omission and received the same source-authorized sentence. Root checked the C80 clause and C98 display grouping across all twelve editions and recorded those 24 comparisons separately.

This secondary review did not reread every mathematical signature or independently prove every theorem. The remaining signatures rely on the primary chronological passage reviews and their individual expanded explanations. A zero-result old-skeleton screen is only a diagnostic aid, not proof of semantic completeness.

## Actual repairs retained in the history

The final reviews repaired two antecedent Exchange Right labels to Exchange Left while preserving actual succedent-exchange cases; restored missing proof-opening commands in the C101 and C122 replacements; completed the C146 endpoint paragraph and removed its obsolete leftover alignment; dated directly dependent old-source notes in C75, C87 and C143; corrected the C146 convergence wording; inserted the missing C80 finite-premise clause; and removed the extra C98 square bracket. The C120 conditional/biconditional and accessibility-conversion/successor-existence branches were inspected in their actual roles. The Hindi anchors address their intended branches and preserve the separate correct occurrences.

Hindi's bibliography was initially absent despite complete decisions, and a provisional first-occurrence year edit changed a citation key. The final file is materialized and preserves all 141 original citation keys. In particular, Tarski1981 remains the key while the year field becomes 1986 and the title becomes Collected Papers. The other six corrected entries were read against their complete source hunks. The final bibliography SHA-256 is d7ed91cc757b5fa14c513f778ab728d346599d09768ede24a0336a0295935baf. Raw earlier diagnostics and broken-version hashes remain in the Indic repair-history records.

## Statements, source defects and limits

The full formal-span audit covers 782 affected formal hunks with 817 authored events, no ambiguous mappings and no replay errors. Events describe targeted comparison of the changed native statement and source, or background carry-through where appropriate. They do not claim a global independent re-proof or a TeX compilation. The central CHECK_EVENTS export additionally links relevant known English defects and refinements, including the C90 local main-branch quantifier and the C120 omitted both-absent argument, so these surrounding source defects are not silently certified by a native-passage check.

The glossary/source provenance audit is recorded separately under records/terms_review. Native line endings, including mixed LF/CRLF files, follow D015. Current exact-hash evidence is in check_explanations.jsonl, check_occurrence_details.jsonl, statement_coverage_audit.json and records/gate_runs/hi. The short-anchor and secondary mathematical dossiers preserve their initial snapshot identities and actual repaired-output verification.

### Terminology provenance decisions

Source record: `records/terms_review/decisions.md`.


# Final terminology provenance audit

The review covers 488 contributing terminology rows: the 486-row inventory originally supplied by the language workers and two Tamil primitive-connective records added while closing the findings. The source ledgers remain intact. `supplements.json` contains 303 unique keys, each identified by edition code, change ID and the original English term. These keys supplement 317 contributing rows; semantically identical duplicates share one supplement. `normalized_english` supplies a shorter export label only where a bare manual record mistakenly included an entire explanatory sentence in its English-term field.

## Scope and evidence

Every contributing row was read for its English label, selected rendering and source/derivation. Path-only native references were resolved against the actual `olfileid` declaration in the supplied native unit, and the relevant lexical passages or component usages were inspected. The supplements reference 255 distinct original native units. Original-file hashes and available lexical excerpts accompany the resolved identifiers. A component occurrence is not promoted into attestation of a newly coined compound. For example, the edition's word for “parameter” supports the stated derivation of “parameterization”; it does not establish an earlier occurrence of the entire new word.

The review preserves the language workers' previously opened external citations and their precisely stated hash scopes. It does not claim a fresh independent consultation of every cited publication. One missing capture required a fresh consultation: root successfully reopened the Al-Quds Open University Arabic textbook scan through its full-title search-result URL and recorded the author/course front matter and the normal-form algorithm on printed pages 104–105. `arabic_skolem_retrieval.json` identifies the successful returned representation, its date, scope and authentic SHA-256. All four Arabic Skolemization aliases incorporate that new digest. No hash was assigned to the unavailable older capture or to the failed direct-URL request. The result nouns نتيجة and حاصل remain explicitly derived grammatical adaptations of the attested process term.

## Repairs and clarifications

- Nine bare Arabic/Pashto manual term labels were expanded from the corresponding edition's existing `terms_used.tsv` entries. Three Indic postorder records used `translation` instead of the exporter's `rendering` field; their supplements make the selected renderings available explicitly. Five short French/Turkish/Chinese source aliases, and duplicate TSV aliases, were expanded to full citations.
- Local citations now include actual native unit IDs. IDs were not inferred from directory names: for example, Turkish `syntax/beta.tex` declares `lam:int:bet`, and some editions' `machines-computations/configuration.tex` declare `cmp:tur:con`. Ambiguous short filenames were resolved using the cited passage and chapter. Three root universal-closure derivations named a nonexistent `axiomatic-derivations/provability.tex`; their citation is corrected to `axiomatic-deduction/provability.tex`.
- French eigenvariable-condition metadata now names the complete condition, supported by original `fol:ntd:prq`, instead of listing only “eigenvariable.” The final sequent-calculus clause uses the ordinary plural form of that established expression.
- The Chinese compactness source note previously asserted an additional native topological-semantics witness. That unit has no compactness occurrence. The unsupported extra claim is removed; the supplied Chinese glossary entry for 紧致性 remains the lexical authority. The changed analytic sentence states the convergent-subsequence property it uses.
- Gujarati `lam:int:min` already contains the normal-order instruction. The newly added strict adjective કડક was not in that original passage, so its evaluation sense is recorded as a derivation from the glossary's strict adjective and the explicit operational clauses. The metadata rendering now lists the actual strict-composition, strict-recursion and strict-minimization forms used in the new paragraph.
- Tamil metadata claimed that ஆதிநிலை was an existing syntax term, but the supplied original syntax units use மூல or முதன்மை for primitive syntax. The issue was reported to the Indic owner, who replaced the three newly authored C121/C122 occurrences with the established மூல forms and added the two primitive-connective records. The biconditional compound continues to use TA-T080. Unaffected original prose was not changed by this review.
- TA-T279 concerns principal formulas and premises, not the lexical components of identity reflexivity/substitution; the irrelevant reference was removed from that term's source description. Shared Indic Curry and relative-consistency descriptions were refined to cite each edition's own glossary, without presenting another language's entry as native attestation.

## Validation

The export supplements have no duplicate keys. Applying them to the current contributing rows leaves no empty code, English term, rendering or source/derivation field. Native source hashes and literal cited unit IDs were checked against the original files. `reviewed_rows.json`, `current_key_validation.json`, `native_citation_validation.json`, `citation_resolutions.json` and `input_files_sha256.json` retain the review inventory and the concrete checks. The central builder retains original metadata alongside these supplements.

The helper writes metadata only. It does not replay translations, alter original files or change another worker's decision ledger. The Tamil owner is responsible for replay and final output-hash validation of the accepted wording correction.
# Final source-capture reconciliation — 30 November 2026

The completed metadata-field audit did not itself establish that every used publication had a recorded hash. Root's final source inventory review found three used university sources whose earlier raw-byte fetches failed: the Babylon postorder lecture notes and the Kabul/Nangarhar Pashto mathematics department pages. The Indic reviewer freshly opened all three primary sources and read the precise cited passages. The exact successful UTF-8 retrieval representations were saved outside the deliverable and hashed; failed responses were never substituted for source content. The three corresponding term rows now include those digests and explicitly identify their representation scope. Earlier raw-fetch failures remain historical evidence. Together with root's fresh Arabic Skolemization consultation, every used source in the Arabic/Pashto source inventory now has an authentic scoped hash; two unused failed lookup attempts remain failed attempts.

The final terminology export retains 488 contributing records. There are 306 unique supplement keys covering 339 contributing rows. Repeated manual/TSV contributors are retained with their original metadata; the zero-duplicate-key check concerns the supplement dictionary. Nineteen earlier boolean flags were reconciled after matching TSV aliases were added. The three C146 Hindi/Tamil source updates were also refreshed from their current canonical metadata, including Tamil சீரான குவிதல். These record corrections do not change native text.
