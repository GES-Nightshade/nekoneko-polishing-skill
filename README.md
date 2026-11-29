# Nekoneko Polishing Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**TCM guideline ZH-EN polishing skill.**

A Codex skill for translating and polishing TCM guideline-appraisal and instrument-development manuscripts. It controls domain terminology, calibrates validity and reliability claims, and checks journal-facing English style without changing source data or citations.

## What it covers

- Chinese-to-English translation and rough-English polishing for TCM guideline and psychometric-instrument papers
- Structured abstracts, Introductions, Methods, Results, Discussions, Conclusions, table notes, and figure legends
- Controlled terminology for domains such as scientificity, applicability, implementability, AHP, entropy weighting, ICC, I-CVI, and S-CVI
- Claim calibration for reliability, convergent validity, convergence versus interchangeability, and external validation
- Voice and information focus: when to use **we**, a procedure, data, or a finding as the grammatical subject
- Local DOCX, Markdown, TXT, and TeX auditing for terminology drift, spelling, ranges, placeholders, long sentences, and voice patterns

The skill does not invent data, references, mechanisms, or validation claims. It leaves unresolved factual and statistical problems as explicit queries.

## Repository layout

```text
skills/
└── nekoneko-polishing-skill/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    ├── references/
    │   ├── ges-corpus-evolution.md
    │   └── terminology-and-style.md
    └── scripts/
        └── audit_style.py
```

## Install

### Manual installation

Copy the folder `skills/nekoneko-polishing-skill` into the Codex global skills directory:

- Windows: `%USERPROFILE%\.codex\skills\`
- macOS/Linux: `~/.codex/skills/`

The final path should be:

```text
<CODEX_HOME>/skills/nekoneko-polishing-skill/SKILL.md
```

Start a new Codex session after installing.

### Installer

With Codex's `skill-installer` helper available:

```bash
python install-skill-from-github.py \
  --repo <owner>/nekoneko-polishing-skill \
  --path skills/nekoneko-polishing-skill
```

Replace `<owner>` with the GitHub account or organization that publishes this repository.

## Use

Invoke the skill explicitly:

```text
$nekoneko-polishing-skill
```

Then provide:

1. the source manuscript or section;
2. the target journal and required spelling variety;
3. whether to preserve formatting and tracked changes;
4. whether the task is translation, polish, restructuring, or a full revision.

Example:

```text
Use $nekoneko-polishing-skill to translate and polish the Abstract and Discussion
for a British-English journal submission. Preserve all numbers and citations.
```

## Audit a manuscript

Python 3.10 or newer is required for the bundled audit script. It uses only the standard library and does not modify the source file.

```bash
python skills/nekoneko-polishing-skill/scripts/audit_style.py manuscript.docx
python skills/nekoneko-polishing-skill/scripts/audit_style.py manuscript.md --json
```

The script supports `.docx`, `.md`, `.txt`, and `.tex`.

## Privacy

The audit runs locally. Codex model access and file-upload behavior still depend on the environment in which the skill is used. Do not submit confidential manuscripts, patient data, or peer-review material to a service that is not authorized to receive it.

## Scope and limitations

This is a writing and terminology skill, not a substitute for statistical review, a target-journal guideline audit, or author verification. Journal-specific rules supersede the defaults when they conflict.

## License

MIT. See [LICENSE](LICENSE).
