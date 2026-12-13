"""Regression tests for the mandatory GitHub PR discipline gate."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / ".github" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from check_research_discipline import validate_pr_context


VALID_BODY = """## Purpose and scope
One bounded governance change.

## Evidence and classification
- **Source commit:** c376b6f327420306e6da6c3c1db6851db32f7eeb
- **Implementation commit:** NOT_APPLICABLE — documentation and CI policy only.
- **GitHub Actions run(s):** this PR's checks, to be linked in the merge record.
- **Artifact/log paths and SHA-256:** source references and test output retained.

## Validation
Unittest regression tests and workflow check.

## Merge readiness
- [x] Current master base.
"""


class ResearchDisciplineGateTests(unittest.TestCase):
    def validate(self, **overrides):
        data = {
            "title": "Governance: enforce linear PR and evidence discipline",
            "body": VALID_BODY,
            "base_ref": "master",
            "head_ref": "governance/research-discipline-r1",
            "merge_commits": [],
            "current_base_is_ancestor": True,
        }
        data.update(overrides)
        return validate_pr_context(**data)

    def test_accepts_complete_linear_current_base_pr(self):
        self.assertEqual(self.validate(), [])

    def test_rejects_non_master_target(self):
        self.assertTrue(any("base must" in e for e in self.validate(base_ref="main")))

    def test_rejects_unapproved_branch_prefix(self):
        self.assertTrue(any("approved prefix" in e for e in self.validate(head_ref="feature/loose")))

    def test_rejects_nonconventional_title(self):
        self.assertTrue(any("title must" in e for e in self.validate(title="update stuff")))

    def test_rejects_missing_required_section(self):
        body = VALID_BODY.replace("## Evidence and classification", "## Evidence")
        self.assertTrue(any("missing required PR section" in e for e in self.validate(body=body)))

    def test_rejects_missing_traceability_field(self):
        body = VALID_BODY.replace("- **Artifact/log paths and SHA-256:** source references and test output retained.\n", "")
        self.assertTrue(any("missing traceability field" in e for e in self.validate(body=body)))

    def test_rejects_unchecked_checklist_items(self):
        body = VALID_BODY.replace("- [x] Current master base.", "- [ ] Current master base.")
        self.assertTrue(any("unchecked items" in e for e in self.validate(body=body)))

    def test_rejects_unresolved_placeholder(self):
        body = VALID_BODY + "\nTODO: fill this in"
        self.assertTrue(any("unresolved placeholder" in e for e in self.validate(body=body)))

    def test_rejects_merge_commit_history(self):
        self.assertTrue(any("merge commit" in e for e in self.validate(merge_commits=["abc123"])))

    def test_rejects_stale_base(self):
        self.assertTrue(any("current master tip" in e for e in self.validate(current_base_is_ancestor=False)))
