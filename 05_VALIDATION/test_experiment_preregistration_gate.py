"""Tests for fail-closed experiment preregistration and evidence-graph validation."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parents[1] / ".github" / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from check_experiment_preregistration import (
    is_experiment_change,
    validate_graph_edges,
    validate_negative_results_register,
    validate_preregistration_context,
    validate_preregistration_document,
)

DOC = """# Preregistration
## Identity and classification
**Experiment ID:** ARAKR-TEST-001
**Experiment class:** CONFIRMATORY
**Research cycle stage:** initial test and post-refinement test
## Research question and model lineage
**Research question / falsifiable claim:** Test a bounded claim.
**Hypothesis and version:** H-1 / v1
**Parent model ID:** ROOT
**Model/specification ID and version:** MODEL-1 / v1
**Equations, variables, units and conventions:** Declared in spec-1.
**Assumptions, domain and exclusions:** Finite declared domain.
## Data provenance and separation
**Data source and provenance:** Synthetic deterministic inputs.
**Development/refinement data IDs and SHA-256:** NOT_APPLICABLE — exact symbolic finite domain.
**Validation data IDs and SHA-256:** NOT_APPLICABLE — exact symbolic finite domain.
**Post-refinement holdout/external data IDs and SHA-256:** NOT_APPLICABLE — exact symbolic finite domain.
**Data overlap/leakage statement:** NOT_APPLICABLE — no empirical dataset.
**NOT_APPLICABLE rationale for data split, if relevant:** Exact symbolic finite domain; independent oracle is the substitute.
## Initial and post-refinement test plan
**Initial tests, including differential/reference tests where applicable:** Differential oracle and boundary checks.
**Post-refinement tests on fresh/holdout data or justified substitute:** Independent implementation and exact-domain comparison.
**Regression, boundary and invalid-input tests:** Boundary and invalid-input suite.
## Acceptance, rejection and stop conditions
**Acceptance criteria:** All declared checks agree.
**Rejection criteria:** Any counterexample within declared domain.
**Stop conditions and technical-failure classification:** Stop on encoding mismatch; classify implementation defects as TECHNICAL_FAILURE.
## Reproducibility and environment
**Exact command/procedure:** python test.py
**Random seed(s) or deterministic-input declaration:** Deterministic; no random seed.
**Runtime environment and hardware:** CPython 3.13, Ubuntu.
**Dependencies and exact versions:** Python standard library.
**Expected outputs and oracle:** Exact equality.
## Evidence graph and archive plan
**Evidence graph node IDs:** CLAIM-TEST,MODEL-TEST
**Output/log/artifact paths:** 05_VALIDATION/test.py
**Artifact SHA-256 after execution or NOT_RECORDED before execution:** NOT_RECORDED — preregistration only.
**Owner and authorization / phase-lock check:** Kapitány-approved scope; no locked phase.
"""

class ExperimentPreregistrationGateTests(unittest.TestCase):
    def test_scientific_paths_are_gated(self):
        self.assertTrue(is_experiment_change("04_IMPLEMENTATIONS/Python/model.py"))
        self.assertTrue(is_experiment_change("05_VALIDATION/test_model.py"))
        self.assertTrue(is_experiment_change("02_CRYPTOGRAPHY/SHA256d/CLAIMS.csv"))

    def test_governance_and_index_files_are_not_experiment_changes(self):
        self.assertFalse(is_experiment_change("05_VALIDATION/README.md"))
        self.assertFalse(is_experiment_change("05_VALIDATION/test_research_discipline.py"))
        self.assertFalse(is_experiment_change(".github/scripts/check_experiment_preregistration.py"))

    def test_complete_preregistration_document_passes(self):
        self.assertEqual(validate_preregistration_document(DOC), [])

    def test_missing_holdout_or_justification_fails(self):
        bad = DOC.replace(
            "**NOT_APPLICABLE rationale for data split, if relevant:** Exact symbolic finite domain; independent oracle is the substitute.",
            "**NOT_APPLICABLE rationale for data split, if relevant:** "
        )
        self.assertTrue(any("completed field" in error for error in validate_preregistration_document(bad)))

    def test_placeholder_fails(self):
        bad = DOC.replace("All declared checks agree.", "TODO")
        self.assertTrue(any("placeholder" in error for error in validate_preregistration_document(bad)))

    def test_pr_body_and_graph_references_pass(self):
        body = """**Experiment class:** CONFIRMATORY
**Preregistration ID:** ARAKR-TEST-001
**Preregistration file:** 05_VALIDATION/TEST_PREREGISTRATION_R1.md
**Evidence graph node IDs:** CLAIM-TEST,MODEL-TEST
"""
        nodes = """node_id,node_type,title,canonical_path_or_url,commit_sha,run_id,artifact_sha256,status,scope,notes
CLAIM-TEST,CLAIM,test,README.md,NOT_RECORDED,NOT_RECORDED,NOT_RECORDED,PLANNED,scope,notes
MODEL-TEST,MODEL,test,README.md,NOT_RECORDED,NOT_RECORDED,NOT_RECORDED,PLANNED,scope,notes
"""
        errors = validate_preregistration_context(
            changed_paths=["04_IMPLEMENTATIONS/Python/model.py"],
            pr_body=body,
            prereg_document=DOC,
            graph_nodes_csv=nodes,
        )
        self.assertEqual(errors, [])

    def test_experiment_change_without_preregistration_fails(self):
        errors = validate_preregistration_context(
            changed_paths=["04_IMPLEMENTATIONS/Python/model.py"],
            pr_body="",
            prereg_document=None,
            graph_nodes_csv="node_id\n",
        )
        self.assertTrue(any("missing or invalid required field" in error for error in errors))

    def test_graph_edges_require_existing_nodes(self):
        nodes = "node_id\nA\n"
        edges = "from_node_id,relation,to_node_id\nA,TESTS,B\n"
        self.assertTrue(any("unknown target node" in error for error in validate_graph_edges(nodes, edges)))


NEGATIVE_HEADER = (
    "record_id,research_line,hypothesis_id,hypothesis_version,primary_result_type,"
    "secondary_result_types,disposition,status,preregistered_claim,acceptance_criterion,"
    "rejection_criterion,assumptions_and_scope,parameter_domain,initial_conditions,"
    "source_commit,implementation_commit,run_id,command,environment,dependencies,"
    "expected_result,observed_result,artifact_paths,artifact_sha256,log_path,"
    "reproduction_status,reviewer,independence_statement,review_decision,limitations,"
    "next_action,created_utc"
)
VALID_NEGATIVE_ROW = (
    "R-001,CL-007,H-1,v1,NR-01,,SCIENTIFIC_RESULT,REVIEW_PENDING,"
    "A falsifiable claim,Distinct witness,No witness is inconclusive,Fixed scope,"
    "Finite domain,Fixed initial state,NOT_RECORDED,NOT_RECORDED,NOT_RECORDED,"
    "NOT_RECORDED,NOT_RECORDED,NOT_RECORDED,Expected witness,Observed witness,"
    "report.md,NOT_RECORDED,NOT_RECORDED,NOT_PERFORMED,NOT_PERFORMED,"
    "Independent review pending,PENDING,Limited claim,Review next,2026-12-13"
)


class NegativeResultsRegisterGateTests(unittest.TestCase):
    def test_valid_scientific_nr01_record_passes(self):
        csv_text = NEGATIVE_HEADER + "\n" + VALID_NEGATIVE_ROW + "\n"
        self.assertEqual(validate_negative_results_register(csv_text), [])

    def test_duplicate_record_ids_fail(self):
        csv_text = NEGATIVE_HEADER + "\n" + VALID_NEGATIVE_ROW + "\n" + VALID_NEGATIVE_ROW + "\n"
        self.assertTrue(any("duplicate negative-results record_id" in error
                            for error in validate_negative_results_register(csv_text)))

    def test_scientific_result_requires_nr_code(self):
        bad = VALID_NEGATIVE_ROW.replace("NR-01", "INCONCLUSIVE_SOLVER_QUERY")
        csv_text = NEGATIVE_HEADER + "\n" + bad + "\n"
        self.assertTrue(any("SCIENTIFIC_RESULT requires NR-01..NR-07" in error
                            for error in validate_negative_results_register(csv_text)))

    def test_inconclusive_query_requires_inconclusive_disposition(self):
        bad = VALID_NEGATIVE_ROW.replace("NR-01", "INCONCLUSIVE_SOLVER_QUERY").replace(
            "SCIENTIFIC_RESULT", "TECHNICAL_FAILURE"
        )
        csv_text = NEGATIVE_HEADER + "\n" + bad + "\n"
        self.assertTrue(any("requires INCONCLUSIVE disposition" in error
                            for error in validate_negative_results_register(csv_text)))

    def test_technical_failure_may_leave_nr_type_blank(self):
        row = VALID_NEGATIVE_ROW.replace("NR-01", "").replace(
            "SCIENTIFIC_RESULT", "TECHNICAL_FAILURE"
        )
        csv_text = NEGATIVE_HEADER + "\n" + row + "\n"
        self.assertEqual(validate_negative_results_register(csv_text), [])


if __name__ == "__main__":
    unittest.main()
