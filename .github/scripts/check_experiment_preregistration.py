#!/usr/bin/env python3
"""Fail closed when new research artifacts lack a complete preregistration/evidence graph."""

from __future__ import annotations

import argparse
import csv
import io
import re
import subprocess
import sys
from typing import Iterable

EXCLUDED_VALIDATION_FILES = {
    "05_VALIDATION/README.md",
    "05_VALIDATION/test_research_discipline.py",
    "05_VALIDATION/test_experiment_preregistration_gate.py",
}

REQUIRED_HEADINGS = (
    "## Identity and classification",
    "## Research question and model lineage",
    "## Data provenance and separation",
    "## Initial and post-refinement test plan",
    "## Acceptance, rejection and stop conditions",
    "## Reproducibility and environment",
    "## Evidence graph and archive plan",
)

REQUIRED_LABELS = (
    "Experiment ID",
    "Experiment class",
    "Research cycle stage",
    "Research question / falsifiable claim",
    "Hypothesis and version",
    "Parent model ID",
    "Model/specification ID and version",
    "Equations, variables, units and conventions",
    "Assumptions, domain and exclusions",
    "Data source and provenance",
    "Development/refinement data IDs and SHA-256",
    "Validation data IDs and SHA-256",
    "Post-refinement holdout/external data IDs and SHA-256",
    "Data overlap/leakage statement",
    "NOT_APPLICABLE rationale for data split, if relevant",
    "Initial tests, including differential/reference tests where applicable",
    "Post-refinement tests on fresh/holdout data or justified substitute",
    "Regression, boundary and invalid-input tests",
    "Acceptance criteria",
    "Rejection criteria",
    "Stop conditions and technical-failure classification",
    "Exact command/procedure",
    "Random seed(s) or deterministic-input declaration",
    "Runtime environment and hardware",
    "Dependencies and exact versions",
    "Evidence graph node IDs",
    "Expected outputs and oracle",
    "Output/log/artifact paths",
    "Artifact SHA-256 after execution or NOT_RECORDED before execution",
    "Owner and authorization / phase-lock check",
)

PLACEHOLDER = re.compile(r"\b(TODO|TBD|TO_BE_FILLED|FILL_IN|PLACEHOLDER)\b|\[(?:fill|enter|insert)[^\]]*\]", re.I)


def is_experiment_change(path: str) -> bool:
    """Identify changes that alter a scientific model, input, implementation or experiment."""
    normalized = path.replace("\\", "/")
    if normalized in EXCLUDED_VALIDATION_FILES:
        return False
    prefixes = ("01_GI_MATHEMATICS/", "02_CRYPTOGRAPHY/", "03_DATA/", "04_IMPLEMENTATIONS/")
    if normalized.startswith(prefixes):
        return True
    if not normalized.startswith("05_VALIDATION/"):
        return False
    name = normalized.rsplit("/", 1)[-1]
    if name == "README.md":
        return False
    if name.startswith("test_"):
        return True
    markers = ("PREREGISTRATION", "EXECUTION_REPORT", "RESULTS", "PROTOCOL", "TRACE_REPORT")
    return any(marker in name.upper() for marker in markers)


def _field_value(document: str, label: str) -> str | None:
    """Read one labelled value without allowing whitespace to cross a line boundary."""
    bold = re.compile(
        rf"(?im)^[ \t]*(?:[-*][ \t]*)?\*\*{re.escape(label)}:\*\*[ \t]*(.*?)[ \t]*$"
    )
    match = bold.search(document)
    if match:
        return match.group(1).strip()
    plain = re.compile(
        rf"(?im)^[ \t]*(?:[-*][ \t]*)?{re.escape(label)}:[ \t]*(.*?)[ \t]*$"
    )
    match = plain.search(document)
    return match.group(1).strip() if match else None
def validate_preregistration_document(document: str) -> list[str]:
    errors: list[str] = []
    for heading in REQUIRED_HEADINGS:
        if heading.casefold() not in document.casefold():
            errors.append(f"preregistration missing heading: {heading}")
    values: dict[str, str] = {}
    for label in REQUIRED_LABELS:
        value = _field_value(document, label)
        if value is None or not value:
            errors.append(f"preregistration missing completed field: {label}")
        else:
            values[label] = value
            if PLACEHOLDER.search(value):
                errors.append(f"preregistration contains placeholder in field: {label}")
    if values.get("Experiment class", "").split()[0:1] not in (["CONFIRMATORY"], ["EXPLORATORY"]):
        errors.append("Experiment class must be CONFIRMATORY or EXPLORATORY")
    if values.get("Experiment ID") and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{3,100}", values["Experiment ID"]):
        errors.append("Experiment ID must be a stable ID of 4-101 permitted characters")
    if values.get("Parent model ID", "").upper() in ("NONE", "NOT_APPLICABLE", "NOT APPLICABLE", ""):
        errors.append("Parent model ID must be explicit; use ROOT / INITIAL_MODEL for a first model")
    split_text = " ".join(values.get(label, "") for label in (
        "Development/refinement data IDs and SHA-256",
        "Validation data IDs and SHA-256",
        "Post-refinement holdout/external data IDs and SHA-256",
        "Data overlap/leakage statement",
        "NOT_APPLICABLE rationale for data split, if relevant",
    )).casefold()
    if "not_applicable" not in split_text and "not applicable" not in split_text:
        # A data-driven experiment may instead declare concrete split identifiers.
        if not all(values.get(label) for label in (
            "Development/refinement data IDs and SHA-256",
            "Validation data IDs and SHA-256",
            "Post-refinement holdout/external data IDs and SHA-256",
        )):
            errors.append("data split must be complete or explicitly NOT_APPLICABLE with a reason")
    return errors


def parse_graph_nodes(csv_text: str) -> tuple[set[str], list[str]]:
    errors: list[str] = []
    try:
        reader = csv.DictReader(io.StringIO(csv_text))
        if not reader.fieldnames or "node_id" not in reader.fieldnames:
            return set(), ["evidence graph nodes CSV missing node_id column"]
        ids: set[str] = set()
        for row_number, row in enumerate(reader, start=2):
            node_id = (row.get("node_id") or "").strip()
            if not node_id:
                errors.append(f"evidence graph row {row_number} has empty node_id")
            elif node_id in ids:
                errors.append(f"duplicate evidence graph node_id: {node_id}")
            else:
                ids.add(node_id)
        return ids, errors
    except csv.Error as exc:
        return set(), [f"invalid evidence graph nodes CSV: {exc}"]


def validate_graph_edges(nodes_csv: str, edges_csv: str) -> list[str]:
    node_ids, errors = parse_graph_nodes(nodes_csv)
    try:
        reader = csv.DictReader(io.StringIO(edges_csv))
        required = {"from_node_id", "relation", "to_node_id"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            return errors + ["evidence graph edges CSV missing required columns"]
        for row_number, row in enumerate(reader, start=2):
            source = (row.get("from_node_id") or "").strip()
            target = (row.get("to_node_id") or "").strip()
            if source not in node_ids:
                errors.append(f"edge row {row_number} references unknown source node: {source}")
            if target not in node_ids:
                errors.append(f"edge row {row_number} references unknown target node: {target}")
    except csv.Error as exc:
        errors.append(f"invalid evidence graph edges CSV: {exc}")
    return errors



NEGATIVE_RESULTS_REQUIRED_COLUMNS = (
    "record_id", "research_line", "hypothesis_id", "hypothesis_version",
    "primary_result_type", "disposition", "status", "preregistered_claim",
    "acceptance_criterion", "rejection_criterion", "assumptions_and_scope",
    "source_commit", "implementation_commit", "observed_result",
    "artifact_paths", "limitations", "next_action", "created_utc",
)
ALLOWED_DISPOSITIONS = {"SCIENTIFIC_RESULT", "TECHNICAL_FAILURE", "INCONCLUSIVE", "NOT_A_RESULT"}
ALLOWED_NEGATIVE_TYPES = {f"NR-{number:02d}" for number in range(1, 8)} | {"INCONCLUSIVE_SOLVER_QUERY"}


def validate_negative_results_register(csv_text: str) -> list[str]:
    """Validate canonical negative-result CSV shape and non-ambiguous classification."""
    errors: list[str] = []
    try:
        reader = csv.DictReader(io.StringIO(csv_text))
        columns = reader.fieldnames or []
        missing = [column for column in NEGATIVE_RESULTS_REQUIRED_COLUMNS if column not in columns]
        if missing:
            return ["negative-results register missing required columns: " + ", ".join(missing)]
        seen: set[str] = set()
        for row_number, row in enumerate(reader, start=2):
            record_id = (row.get("record_id") or "").strip()
            if not record_id:
                errors.append(f"negative-results row {row_number} has empty record_id")
            elif record_id in seen:
                errors.append(f"duplicate negative-results record_id: {record_id}")
            else:
                seen.add(record_id)
            if None in row:
                errors.append(f"negative-results row {row_number} has more fields than the header")
            if any(value is None for value in row.values()):
                errors.append(f"negative-results row {row_number} has fewer fields than the header")
            disposition = (row.get("disposition") or "").strip()
            result_type = (row.get("primary_result_type") or "").strip()
            if disposition not in ALLOWED_DISPOSITIONS:
                errors.append(f"negative-results row {row_number} has invalid disposition: {disposition}")
            if result_type and result_type not in ALLOWED_NEGATIVE_TYPES:
                errors.append(f"negative-results row {row_number} has invalid primary_result_type: {result_type}")
            if disposition == "SCIENTIFIC_RESULT" and result_type not in {f"NR-{n:02d}" for n in range(1, 8)}:
                errors.append(f"negative-results row {row_number}: SCIENTIFIC_RESULT requires NR-01..NR-07 primary type")
            if result_type == "INCONCLUSIVE_SOLVER_QUERY" and disposition != "INCONCLUSIVE":
                errors.append(f"negative-results row {row_number}: INCONCLUSIVE_SOLVER_QUERY requires INCONCLUSIVE disposition")
            if disposition in {"TECHNICAL_FAILURE", "NOT_A_RESULT"} and result_type.startswith("NR-"):
                errors.append(f"negative-results row {row_number}: technical/non-result disposition cannot carry a scientific NR type")
            for column in NEGATIVE_RESULTS_REQUIRED_COLUMNS:
                if column == "primary_result_type":
                    continue  # blank is valid for TECHNICAL_FAILURE / NOT_A_RESULT records
                if not (row.get(column) or "").strip():
                    errors.append(f"negative-results row {row_number} has empty required field: {column}")
    except csv.Error as exc:
        errors.append(f"invalid negative-results register CSV: {exc}")
    return errors


def validate_preregistration_context(
    *,
    changed_paths: Iterable[str],
    pr_body: str,
    prereg_document: str | None,
    graph_nodes_csv: str,
) -> list[str]:
    changed = [path for path in changed_paths if is_experiment_change(path)]
    if not changed:
        return []
    errors: list[str] = []
    fields = {
        "class": r"(?im)^\s*\*\*Experiment class:\*\*\s*(CONFIRMATORY|EXPLORATORY)\s*$",
        "id": r"(?im)^\s*\*\*Preregistration ID:\*\*\s*([A-Za-z0-9][A-Za-z0-9._-]{3,100})\s*$",
        "file": r"(?im)^\s*\*\*Preregistration file:\*\*\s*(05_VALIDATION/[A-Za-z0-9._/-]+)\s*$",
        "nodes": r"(?im)^\s*\*\*Evidence graph node IDs:\*\*\s*([A-Za-z0-9._,-]+)\s*$",
    }
    found = {name: re.search(pattern, pr_body) for name, pattern in fields.items()}
    for name in fields:
        if not found[name]:
            errors.append(f"research PR body missing or invalid required field: {name}")
    if errors:
        return errors
    experiment_class = found["class"].group(1)
    prereg_id = found["id"].group(1)
    prereg_path = found["file"].group(1)
    node_ids = {item.strip() for item in found["nodes"].group(1).split(",") if item.strip()}
    if not node_ids:
        errors.append("at least one evidence graph node ID is required")
    if prereg_document is None:
        errors.append(f"cannot read preregistration file from PR head: {prereg_path}")
        return errors
    values = {label: _field_value(prereg_document, label) for label in REQUIRED_LABELS}
    errors.extend(validate_preregistration_document(prereg_document))
    if values.get("Experiment ID") != prereg_id:
        errors.append("PR preregistration ID does not match the document Experiment ID")
    if values.get("Experiment class", "").split()[0:1] != [experiment_class]:
        errors.append("PR experiment class does not match the preregistration document")
    graph_ids, graph_errors = parse_graph_nodes(graph_nodes_csv)
    errors.extend(graph_errors)
    for node_id in sorted(node_ids - graph_ids):
        errors.append(f"PR references evidence graph node absent from EVIDENCE_NODES.csv: {node_id}")
    doc_nodes = values.get("Evidence graph node IDs") or ""
    if not node_ids.issubset({item.strip() for item in re.split(r"[,; ]+", doc_nodes) if item.strip()}):
        errors.append("PR evidence graph node IDs are not all declared in preregistration document")
    return errors


def run_git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args], check=False, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )


def git_show(commit: str, path: str) -> str | None:
    result = run_git("show", f"{commit}:{path}")
    return result.stdout if result.returncode == 0 else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-sha", required=True)
    parser.add_argument("--head-sha", required=True)
    parser.add_argument("--body", required=True)
    args = parser.parse_args(argv)

    diff = run_git("diff", "--name-only", f"{args.base_sha}...{args.head_sha}")
    if diff.returncode != 0:
        print("PREREG_GATE_ERROR: unable to inspect changed paths: " + diff.stderr.strip(), file=sys.stderr)
        return 2
    changed_paths = [line.strip() for line in diff.stdout.splitlines() if line.strip()]

    nodes_csv = git_show(args.head_sha, "11_EVIDENCE_GRAPH/EVIDENCE_NODES.csv")
    edges_csv = git_show(args.head_sha, "11_EVIDENCE_GRAPH/EVIDENCE_EDGES.csv")
    if nodes_csv is None or edges_csv is None:
        print("PREREG_GATE_FAIL: central evidence graph files are missing from PR head")
        return 1
    graph_errors = validate_graph_edges(nodes_csv, edges_csv)
    if graph_errors:
        for error in graph_errors:
            print("PREREG_GATE_FAIL: " + error)
        return 1
    negative_csv = git_show(args.head_sha, "10_RESEARCH_NEGATIVES/NEGATIVE_RESULTS_REGISTER.csv")
    if negative_csv is None:
        print("PREREG_GATE_FAIL: canonical negative-results register is missing from PR head")
        return 1
    negative_errors = validate_negative_results_register(negative_csv)
    if negative_errors:
        for error in negative_errors:
            print("PREREG_GATE_FAIL: " + error)
        return 1

    experiment_paths = [path for path in changed_paths if is_experiment_change(path)]
    prereg_document = None
    if experiment_paths:
        match = re.search(
            r"(?im)^\s*\*\*Preregistration file:\*\*\s*(05_VALIDATION/[A-Za-z0-9._/-]+)\s*$",
            args.body,
        )
        if match:
            prereg_document = git_show(args.head_sha, match.group(1))
    errors = validate_preregistration_context(
        changed_paths=changed_paths,
        pr_body=args.body,
        prereg_document=prereg_document,
        graph_nodes_csv=nodes_csv,
    )
    if errors:
        for error in errors:
            print("PREREG_GATE_FAIL: " + error)
        return 1
    print("PREREG_GATE_PASS: evidence graph integrity validated")
    if experiment_paths:
        print("PREREG_GATE_PASS: preregistration and evidence-node references validated")
    else:
        print("PREREG_GATE_NA: PR does not change a research experiment/model/data/test artifact")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
