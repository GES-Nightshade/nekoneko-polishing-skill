---
name: nekoneko-polishing-skill
description: Translate or polish TCM guideline-appraisal and instrument-development manuscripts from Chinese or rough English into journal-ready English with controlled terminology, calibrated claims, and consistent style. Use for abstracts, full manuscripts, revisions, and Chinese-to-English drafts in this domain; not for literary translation or unrelated clinical papers. Triggers include 中医指南评价、量表论文、中译英、英文润色、和术语统一.
metadata:
  short-description: Nekoneko TCM guideline translation and polish
---

# TCM Guideline ZH–EN Translation and Polish

Produce publication-ready English without changing the scientific meaning, data, or citation intent. The default deliverable is the revised text plus concise revision notes and explicit content queries. Preserve tracked changes, comments, numbering, equations, tables, and journal markup when the user requests an in-place revision.

## Scope

Use this skill for manuscripts about:

- development, weighting, and psychometric evaluation of a TCM guideline appraisal instrument;
- TCM clinical practice guideline quality, applicability, implementability, and guideline development;
- Chinese-to-English translation of abstracts, full manuscripts, reviewer responses, cover letters, table notes, and figure legends in this domain;
- English polishing that requires domain-specific terminology or claim calibration.

Do not use it to invent a scientific argument, data, references, or substantial interpretive content. Do not treat a polished style as permission to strengthen a validity claim, remove a limitation, or change a statistical definition.

## First contact

1. Identify the source language, target journal, target section, required spelling variety, and whether to preserve or replace formatting.
2. Build a terminology ledger before editing. Read [references/terminology-and-style.md](references/terminology-and-style.md) and extract the terms actually used in the source.
3. Extract a locked-facts table for item counts, domains, weights, sample sizes, time intervals, effect estimates, confidence intervals, software, and citation numbers.
4. Run the deterministic audit described below. Treat its findings as review prompts, not automatic corrections.

Read [references/ges-corpus-evolution.md](references/ges-corpus-evolution.md) when the user asks for the rationale behind this house style, when revising an earlier GES for TCM manuscript, or when a proposed edit would change the paper's conceptual framing. It is not needed for every short translation.

## Revision order

Apply the following order. Do not sentence-polish a section whose factual or argumentative job is wrong.

1. **Lock content.** Verify that counts, formulas, domain names, weights, statistical notation, and citation placement agree across abstract, text, tables, and figures. Flag unresolved contradictions instead of choosing a number.
2. **Translate concepts.** Recover the proposition sequence, logical connectors, actor, and evidence strength from Chinese. Translate meaning at clause-group level rather than substituting words clause by clause.
3. **Repair section logic.** Use the section architecture below.
4. **Enforce terminology.** Use one canonical term for one concept throughout. Do not introduce elegant synonyms for technical names.
5. **Polish sentences.** Prefer 15–25 words, split sentences above 30 words, and remove redundancy. Use active voice where the actor matters and passive voice where the procedure or measurement is the topic.
6. **Check mechanics.** Apply one spelling variety, en dashes for ranges, a true minus sign for negative values, consistent abbreviation definitions, and consistent statistical formatting.

## Voice and information focus

Choose the grammatical subject from the sentence's information role, not from a passive-voice quota.

- In Methods and Results, let the procedure, instrument, weights, scores, sample, model, or outcome carry the topic when it is the given information: “The instrument was applied to 49 guidelines”; “Weights were derived from AHP and entropy values”.
- Retain **we** when it identifies the authors' concrete action, responsibility, or choice: “We conducted a scoping review”; “We systematically searched seven databases”; “We developed a web-based scoring tool”.
- Prefer **we** or an explicit responsible actor to an agentless passive that hides who made a judgement. If agency matters, “The panel decided” is stronger than “It was decided”.
- Avoid first-person singular in a multiauthor research manuscript. Use **we**, an explicit actor, or an agentless construction when the actor is irrelevant.
- In Results and Discussion, do not make the authors the grammatical subject of the finding: change “We found that scores ranged…” to “Scores ranged…”, and “We believe the correlation means…” to “The correlation supports…”.
- Use **this study** or **this analysis** for the whole work, and **the findings/results** for the evidence. Do not alternate among “we found”, “our data show”, “this paper proves”, and “the research believes”.
- Do not overpassivize. Agentless passives are useful when the procedure is the topic, but they become evasive when they obscure responsibility or produce long noun strings.

## Section architecture

### Structured abstract

- **Background:** establish the domain problem, name the specific gap, then state the aim in the same paragraph. Do not open with a generic encyclopaedic definition of guidelines.
- **Methods:** report the design, item-development sequence, weighting methods, sample, and measurement properties. Keep only details needed to understand the result.
- **Results:** report the final structure, key weights, score distribution, and primary reliability/validity estimates. Prefer exact estimates over evaluative adjectives.
- **Conclusions:** state the contribution, intended use, and one boundary or next validation step. Do not introduce a new claim.

### Introduction

Build a five-move argument: clinical relevance; the growth of TCM guidelines and uneven quality; why appraisal matters; what existing instruments do and do not capture; the present instrument, design logic, and aim. Cite each external factual or interpretive claim. A three-limitation paragraph commonly works well when the three limitations correspond to the design choices of the new instrument.

### Methods

Use chronological procedural prose: study design, item development, weighting, scoring, guideline sample, psychometric evaluation, statistical analysis, software, and ethics. Use past tense for completed procedures. State the statistical model, agreement definition, and unit of analysis explicitly. Keep each equation close to its variable definitions.

### Results

Report development, weighting, score distribution, and measurement properties in the reader's causal order. Pair each numerical finding with only the interpretation it can support. When distributional assumptions differ across domains, report means and SDs for normal variables and medians with IQRs for non-normal variables; do not force all domains into one summary form.

### Discussion

Use this sequence unless the target journal requires another:

1. main findings;
2. comparison with existing instruments;
3. interpretation of distinctive findings and weighting choices;
4. boundary of the validity evidence;
5. limitations;
6. implications and practical use.

For a convergence study, explicitly distinguish correlation from interchangeability. A strong correlation supports convergent validity and shared construct coverage; it does not show that two instruments can be used interchangeably.

### Conclusion

Restate the final instrument and principal evidence in two short paragraphs at most. Add a limitation or an explicit validation need when the evidence comes from one issuer, country, year, or user panel. Avoid “first”, “best”, “comprehensive”, or “validated” unless the manuscript supplies the comparison or validation required by that word.

## Domain-specific guardrails

- Use **scientificity** for the domain covering methodological and reporting rigour. Do not rename the domain **quality** merely because “quality” is common in the surrounding prose.
- Use **convergent validity** when AGREE II is an external comparator rather than a definitive truth standard. Use **criterion validity** only when the study and target journal justify a criterion standard.
- Use **correlation** for Spearman's rho; use **agreement** only for ICC, limits of agreement, and related analyses.
- Use **appraisal instrument** for the tool and **appraisal** for the process. Keep a formal instrument name exact.
- Translate 理法方药 as **treatment principles, methods, formulae, and medicines** in British English, or use the target journal's approved equivalent consistently.
- Translate 辨证论治 as **treatment based on syndrome differentiation**, not “dialectical treatment”.
- Do not describe entropy weights as clinical importance. They reflect variation and information utility in the observed guideline sample.
- Do not call weights, scores, or measurement results “validated” when the study only evaluated them in one sample.
- Preserve **ICC(A,1)**, **ICC(2,k)**, **I-CVI**, **S-CVI/Ave**, **S-CVI/UA**, **MDC95**, and related notation exactly. If a model label conflicts with the analysis description, flag it for the author.

## Style target

The target style is evidence-dense, restrained British academic English:

- Start paragraphs with the scientific point, not with a ceremonial phrase.
- Let data, procedures, and constructs be sentence subjects when they are the information being developed; reserve **we** for author actions and responsibility.
- Prefer concrete verbs: *developed, derived, applied, assessed, estimated, compared, identified, observed, supports, suggests*.
- Calibrate verbs to evidence: `showed` for directly measured findings, `supports` for validity evidence, `may support` for intended use, and `suggests` for interpretation.
- Use `First/Second/Third` for genuinely parallel limitations or advantages; do not use them to disguise a missing logical link.
- Keep numerical density in Results and interpretive prose in Discussion.
- Use serial commas consistently. Do not use em dashes as general prose punctuation unless the target journal or author requires them.
- Prefer British spelling for Chinese Medicine and similarly styled journals: *analyse, standardise, recognise, minimise, programme, organisation, centre, judgement, formulae, generalisable*. Switch the entire manuscript to US spelling only for a journal that requires it.
- Avoid Chinese-influenced collocations such as “carry out an evaluation”, “has the advantage of”, “research shows” without a citation, or a chain of short comma-linked propositions with no explicit relation.

## Deterministic audit

Run:

```bash
python scripts/audit_style.py path/to/manuscript.docx
python scripts/audit_style.py path/to/manuscript.md --json
```

The script reads `.docx`, `.md`, `.txt`, and `.tex`, reports terminology collisions, spelling drift, range/minus formatting, obvious missing spaces, long sentences, placeholder text, and possible claim/validity issues. It never edits the source.

After the script, inspect every reported context manually. Raw counts can over-report legitimate distinctions, such as “quality” as a general concept versus “scientificity” as the domain name.

## Deliverable

Unless the user requests another format:

1. Provide the polished or translated text in the requested form.
2. Provide 3–6 revision notes explaining consequential changes.
3. Provide a compact terminology decision table for any new or changed terms.
4. List unresolved factual, statistical, citation, or journal-format queries separately.

Never conceal an unresolved scientific problem behind smoother prose.
