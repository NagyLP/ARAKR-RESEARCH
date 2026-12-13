#!/usr/bin/env python3
"""Fail closed on PR metadata and Git history that violate ARAKR discipline."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from typing import Sequence

ALLOWED_BRANCH_PREFIXES = (
    "research/", "docs/", "fix/", "governance/", "ci/",
    "build/", "test/", "audit/", "archive/",
)
TITLE_PATTERN = re.compile(
    r"^(Research|Docs|Fix|Governance|CI|Build|Test|Audit|Archive): .{8,}$"
)
REQUIRED_HEADINGS = (
    "## Purpose and scope",
    "## Evidence and classification",
    "## Validation",
    "## Merge readiness",
)
REQUIRED_FIELDS = (
    "**Source commit:**",
    "**Implementation commit:**",
    "**GitHub Actions run(s):**",
    "**Artifact/log paths and SHA-256:**",
)


def validate_pr_context(
    *,
    title: str,
    body: str,
    base_ref: str,
    head_ref: str,
    merge_commits: Sequence[str],
    current_base_is_ancestor: bool,
) -> list[str]:
    """Return all policy violations; an empty list means the metadata passes."""
    errors: list[str] = []
    if base_ref != "master":
        errors.append(f"base must be 'master', got {base_ref!r}")
    if not any(head_ref.startswith(prefix) for prefix in ALLOWED_BRANCH_PREFIXES):
        errors.append("head branch must use an approved prefix: " + ", ".join(ALLOWED_BRANCH_PREFIXES))
    if head_ref == "master":
        errors.append("PR head cannot be the integration branch")
    if not TITLE_PATTERN.fullmatch(title.strip()):
        errors.append("title must use 'Research|Docs|Fix|Governance|CI|Build|Test|Audit|Archive: <specific title>'")
    for heading in REQUIRED_HEADINGS:
        if heading.casefold() not in body.casefold():
            errors.append(f"missing required PR section: {heading}")
    for field in REQUIRED_FIELDS:
        if field.casefold() not in body.casefold():
            errors.append(f"missing traceability field: {field}")
    if re.search(r"(?im)^\s*[-*]\s+\[ \]", body):
        errors.append("PR checklist contains unchecked items")
    if re.search(r"\b(TODO|TBD|FILL IN|PLACEHOLDER)\b", body, re.IGNORECASE):
        errors.append("PR body contains an unresolved placeholder")
    if merge_commits:
        errors.append(
            f"PR branch contains {len(merge_commits)} merge commit(s); rebuild/rebase the work branch without merging sibling branches"
        )
    if not current_base_is_ancestor:
        errors.append("PR head is not based on the current master tip; refresh the unmerged work branch")
    return errors


def run_git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title", required=True)
    parser.add_argument("--body", required=True)
    parser.add_argument("--base-ref", required=True)
    parser.add_argument("--head-ref", required=True)
    parser.add_argument("--base-sha", required=True)
    parser.add_argument("--head-sha", required=True)
    args = parser.parse_args(argv)

    base_sha = args.base_sha.strip()
    head_sha = args.head_sha.strip()
    if not re.fullmatch(r"[0-9a-fA-F]{40}", base_sha) or not re.fullmatch(r"[0-9a-fA-F]{40}", head_sha):
        print("DISCIPLINE_ERROR: base/head must be full 40-character commit SHAs", file=sys.stderr)
        return 2

    merge_result = run_git("rev-list", "--merges", f"{base_sha}..{head_sha}")
    if merge_result.returncode != 0:
        print("DISCIPLINE_ERROR: cannot inspect PR merge graph: " + merge_result.stderr.strip(), file=sys.stderr)
        return 2
    ancestor_result = run_git("merge-base", "--is-ancestor", base_sha, head_sha)
    if ancestor_result.returncode not in (0, 1):
        print("DISCIPLINE_ERROR: cannot establish current-base ancestry: " + ancestor_result.stderr.strip(), file=sys.stderr)
        return 2

    errors = validate_pr_context(
        title=args.title,
        body=args.body,
        base_ref=args.base_ref,
        head_ref=args.head_ref,
        merge_commits=merge_result.stdout.splitlines(),
        current_base_is_ancestor=(ancestor_result.returncode == 0),
    )
    if errors:
        for error in errors:
            print("DISCIPLINE_FAIL: " + error)
        return 1
    print("DISCIPLINE_PASS: metadata, current-base ancestry and linear PR history validated")
    print(f"BASE_SHA={base_sha}")
    print(f"HEAD_SHA={head_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
