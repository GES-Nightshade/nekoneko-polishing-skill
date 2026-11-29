#!/usr/bin/env python3
"""Read-only terminology and style audit for TCM guideline manuscripts."""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W_NS}


def read_docx(path: Path) -> str:
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
    paragraphs: list[str] = []
    for paragraph in root.findall(".//w:body//w:p", NS):
        text = "".join(node.text or "" for node in paragraph.findall(".//w:t", NS))
        if text.strip():
            paragraphs.append(text.strip())
    return "\n".join(paragraphs)


def read_source(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".docx":
        return read_docx(path)
    if suffix in {".md", ".txt", ".tex"}:
        return path.read_text(encoding="utf-8")
    raise ValueError(f"Unsupported file type: {path.suffix}. Use .docx, .md, .txt, or .tex.")


def narrative_text(text: str) -> str:
    text = re.sub(r"(?m)^#{1,6}\s*", "", text)
    text = re.sub(r"(?m)^\s*\[[A-Za-z0-9]+\]\s*", "", text)
    match = re.search(r"(?im)^\s*(references|bibliography)\s*$", text)
    if match:
        text = text[: match.start()]
    text = re.sub(r"<</?TABLE>>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def add(
    findings: list[dict[str, object]],
    severity: str,
    code: str,
    message: str,
    matches: list[str] | None = None,
) -> None:
    if matches is not None and not matches:
        return
    item: dict[str, object] = {
        "severity": severity,
        "code": code,
        "message": message,
    }
    if matches:
        item["matches"] = matches[:20]
        item["match_count"] = len(matches)
    findings.append(item)


def audit(text: str) -> tuple[list[dict[str, object]], dict[str, int]]:
    body = narrative_text(text)
    findings: list[dict[str, object]] = []
    voice_body = re.sub(r"\bI-CVIs?\b", "", body)

    long_sentences = []
    for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", body):
        words = re.findall(r"[A-Za-z][A-Za-z'’\-]*", sentence)
        if len(words) > 30:
            long_sentences.append(re.sub(r"\s+", " ", sentence).strip()[:240])
    add(
        findings,
        "warning",
        "long-sentence",
        "Sentences above 30 words should be checked for more than one proposition.",
        long_sentences,
    )

    straight_apostrophes = re.findall(r"\b[A-Za-z]+'[A-Za-z]*(?=\s|$)", body)
    if straight_apostrophes:
        add(
            findings,
            "info",
            "apostrophe-variety",
            "Straight apostrophes coexist with typographic prose; apply the journal's preferred apostrophe.",
            straight_apostrophes,
        )

    double_spaces = re.findall(r"[^\n]{0,25}  +[^\n]{0,25}", text)
    add(
        findings,
        "warning",
        "double-space",
        "Double spaces are present and may survive into submission.",
        double_spaces,
    )

    digit_hyphen_digit = re.findall(r"\b\d+(?:\.\d+)?-\d+(?:\.\d+)?\b", body)
    add(
        findings,
        "warning",
        "range-hyphen",
        "Digit-hyphen-digit forms are present; use en dashes for ranges unless the target journal specifies otherwise.",
        digit_hyphen_digit,
    )

    negative_hyphen = re.findall(r"(?<!\w)-(?=\d)", body)
    if negative_hyphen:
        add(
            findings,
            "warning",
            "minus-sign",
            "A hyphen may be used as a minus sign; use a true minus sign for negative values.",
            negative_hyphen,
        )

    missing_spaces = re.findall(
        r"\b(?:TCM|GES|practical|clinical|the|and|of|to|was|were|is|are|had|has|this|that)[A-Z][a-z]{2,}\b",
        body,
    )
    add(
        findings,
        "warning",
        "possible-missing-space",
        "Possible missing words or run-boundary spaces were detected.",
        missing_spaces,
    )

    placeholders = re.findall(
        r"(?i)\[(?:to be inserted|author|date|name|postcode|email|url)[^\]]*\]|\bTODO\b|\bTBD\b|should appear here",
        body,
    )
    add(
        findings,
        "error",
        "placeholder",
        "Unresolved placeholders remain.",
        placeholders,
    )

    item_27 = len(re.findall(r"\b27[- ]item\b", body, re.I))
    item_28 = len(re.findall(r"\b28[- ]item\b", body, re.I))
    if item_27 and item_28:
        add(
            findings,
            "error",
            "item-count-conflict",
            "The text contains both 27-item and 28-item descriptions; resolve against the final instrument.",
        )

    criterion = re.findall(r"\bcriterion validity\b", body, re.I)
    convergence = re.findall(r"\bconvergent validity\b", body, re.I)
    if criterion:
        note = "Verify that the comparator is a criterion standard."
        if convergence:
            note += " The text also uses convergent validity; these claims must not be mixed."
        add(findings, "warning", "criterion-validity", note, criterion)

    quality_domain = re.findall(
        r"(?i)\bquality\s+(?:domain|evaluation)\b|\bquality\s*\(items?\s*6\s*[–-]\s*15\)",
        body,
    )
    if quality_domain:
        add(
            findings,
            "warning",
            "domain-name-drift",
            "The defined domain is likely scientificity, not quality. Rename only domain labels, not the general concept of quality.",
            quality_domain,
        )

    tcm_formula_variants = re.findall(
        r"(?i)\b(?:principle|principles),?\s+method,?\s+formula,?\s+and\s+(?:medication|medicine|medicines)\b",
        body,
    )
    if tcm_formula_variants:
        add(
            findings,
            "info",
            "tcm-formula-phrase",
            "Check the 理法方药 phrase against the ledger; the preferred form is ‘treatment principles, methods, formulae, and medicines’ unless the author requires an approved variant.",
            tcm_formula_variants,
        )

    if re.search(r"(?i)\bspearman(?:'s|’s)?\s*(?:rho|ρ)\b", body) and re.search(
        r"(?i)\binterchangeab", body
    ) is None:
        add(
            findings,
            "info",
            "correlation-interpretation",
            "Spearman correlation is present without an explicit interchangeability boundary; check whether the interpretation claims agreement or equivalence.",
        )

    singular_i = re.findall(r"(?<![\w-])I(?![\w-])|(?<![\w-])My(?![\w-])|(?<![\w-])my(?![\w-])", voice_body)
    if singular_i:
        add(
            findings,
            "warning",
            "first-person-singular",
            "First-person singular is unusual in a multiauthor biomedical manuscript; verify whether an author statement is intended.",
            singular_i,
        )

    author_centred_findings = re.findall(
        r"(?i)\bwe\s+(?:found|observed|believe|think|demonstrated|showed)\b|\bour\s+(?:data|results|findings|study)\b",
        voice_body,
    )
    if author_centred_findings:
        add(
            findings,
            "info",
            "author-centred-finding",
            "Check whether the result, data, or interpretation should be the grammatical subject instead of the authors.",
            author_centred_findings,
        )

    british_american = {
        "analyse/analyze": (r"\banalys(?:e|ed|ing)\b", r"\banalyz(?:e|ed|ing)\b"),
        "recognise/recognize": (r"\brecognis(?:e|ed|ing)\b", r"\brecogniz(?:e|ed|ing)\b"),
        "standardise/standardize": (r"\bstandardis(?:e|ed|ing|ation)\b", r"\bstandardiz(?:e|ed|ing|ation)\b"),
        "minimise/minimize": (r"\bminimis(?:e|ed|ing)\b", r"\bminimiz(?:e|ed|ing)\b"),
        "organise/organize": (r"\borganis(?:e|ed|ing|ation)\b", r"\borganiz(?:e|ed|ing|ation)\b"),
        "programme/program": (r"\bprogramme\b", r"\bprogram\b"),
        "centre/center": (r"\bcentre\b", r"\bcenter\b"),
        "generalisable/generalizable": (r"\bgeneralisable\b", r"\bgeneralizable\b"),
    }
    for label, (british, american) in british_american.items():
        n_british = len(re.findall(british, body, re.I))
        n_american = len(re.findall(american, body, re.I))
        if n_british and n_american:
            add(
                findings,
                "warning",
                "spelling-drift",
                f"Mixed spelling detected for {label}.",
            )

    key_terms = {
        "GES for TCM": len(re.findall(r"GES for TCM", body)),
        "TCM": len(re.findall(r"\bTCM\b", body)),
        "scientificity": len(re.findall(r"\bscientificity\b", body, re.I)),
        "convergent validity": len(re.findall(r"\bconvergent validity\b", body, re.I)),
        "criterion validity": len(re.findall(r"\bcriterion validity\b", body, re.I)),
        "appraiser(s)": len(re.findall(r"\bappraisers?\b", body, re.I)),
        "rater(s)": len(re.findall(r"\braters?\b", body, re.I)),
        "mean rating(s)": len(re.findall(r"\bmean rating", body, re.I)),
        "average of four raters": len(re.findall(r"\baverage of four raters?\b", body, re.I)),
        "first person": len(
            re.findall(r"\b(?:we|our|us)\b", voice_body, re.I)
        )
        + len(re.findall(r"(?<![\w-])I(?![\w-])|(?<![\w-])my(?![\w-])", voice_body, re.I)),
        "we as subject": len(re.findall(r"(?i)(?:^|[.!?]\s+)we\s+", voice_body)),
        "this study": len(re.findall(r"(?i)\bthis (?:study|analysis)\b", voice_body)),
        "passive clauses": len(
            re.findall(
                r"(?i)\b(?:(?:was|were|is|are|be|been|being)\s+(?:\w+ly\s+)?"
                r"(?:\w+(?:ed|en)|built|made|found|shown|known|given|taken|used|done)|"
                r"(?:has|have|had)\s+been\s+\w+(?:ed|en))\b",
                voice_body,
            )
        ),
        "words": len(re.findall(r"[A-Za-z][A-Za-z'’\-]*", body)),
    }
    return findings, key_terms


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    parser.add_argument(
        "--fail-on-error",
        action="store_true",
        help="Return exit code 1 when an error-level finding is present.",
    )
    args = parser.parse_args()

    try:
        text = read_source(args.path)
    except (OSError, ValueError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(f"audit failed: {exc}", file=sys.stderr)
        return 2

    findings, terms = audit(text)
    has_error = any(item["severity"] == "error" for item in findings)

    if args.json:
        print(json.dumps({"file": str(args.path), "findings": findings, "counts": terms}, indent=2))
    else:
        print(f"File: {args.path}")
        print(
            f"Words: {terms['words']} | TCM: {terms['TCM']} | "
            f"scientificity: {terms['scientificity']} | appraisers: {terms['appraiser(s)']} | "
            f"raters: {terms['rater(s)']}"
        )
        print(
            f"Voice: first person={terms['first person']} | we as subject={terms['we as subject']} | "
            f"this study={terms['this study']} | passive clauses~{terms['passive clauses']}"
        )
        if not findings:
            print("No mechanical findings.")
        for item in findings:
            suffix = f" ({item['match_count']} matches)" if "match_count" in item else ""
            print(f"[{str(item['severity']).upper()}] {item['code']}: {item['message']}{suffix}")

    return 1 if args.fail_on_error and has_error else 0


if __name__ == "__main__":
    raise SystemExit(main())
