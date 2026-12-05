# GitHub Ruleset Profile R1

**Repository:** `NagyLP/ARAKR-RESEARCH`  
**Target:** `master` (GitHub default-branch selector: `~DEFAULT_BRANCH`)  
**Ruleset:** `Elsőtiszt` — ID `28832691`  
**Snapshot:** 2026-12-05, Europe/Budapest

## 1. Observed configuration

The repository API read-back reports:

- Ruleset exists and `enforcement=active`.
- Target is the default branch (`~DEFAULT_BRANCH`); this correctly resolves to `master`.
- Current API read-back: `rules=[{"type":"non_fast_forward"},{"type":"deletion"}]`. Force pushes and branch deletion are blocked; PR, required status-check, conversation-resolution and approval rules are not enabled in the Ruleset.
- One bypass actor is present: type `Integration`, actor ID `1144995`, `bypass_mode=always`.
- Actor ID `1144995` is the **ChatGPT Codex Connector** GitHub App. This identity is confirmed by the project's MASTER-R1 Library handover, which records the same app name, slug, and numeric app ID.
- Repository-level `allow_auto_merge=true` is separate from the ruleset's protections. Auto-merge availability does not mean that required checks or PR rules are configured.

The active Ruleset currently blocks non-fast-forward updates (force pushes) and branch deletion, but is not yet a complete protected-branch policy. Only rules explicitly present in the Ruleset are enforced.

## 2. Recommended baseline

For this single-owner research repository, the recommended starting configuration is:

| Rule | Setting | Reason |
|---|---|---|
| Require a pull request before merging | ON | Preserve the branch / PR audit trail; no direct master edits |
| Required approvals | 0 temporarily | A solo repository owner cannot independently approve their own PR. Raise to 1 after adding a second trusted collaborator with write access |
| Dismiss stale approvals | ON when approval count is raised | A fresh diff must receive a fresh review |
| Require conversation resolution | ON | Keep review discussions closed before merge |
| Require status checks to pass | ON | Block merges with failing or missing CI checks |
| Require branches to be up to date | ON (strict) | Re-run validation against current master before merge; more CI runs may result |
| Restrict deletions | ON | Prevent accidental deletion of master |
| Block force pushes | ON | Preserve immutable research history |
| Restrict allowed merge methods | Merge commit only | Preserve branch provenance in the repository graph |

Keep **Require linear history OFF**, because it conflicts with the project's merge-commit preference.

Do not enable signed-commit enforcement until the repository's commit-signing policy is configured and all intended contributors can satisfy it. Do not enable deployment or code-scanning requirements until those integrations actually exist.

## 3. Bypass policy

The current bypass entry is an Integration with `always` mode. This can bypass the ruleset instead of merely participating in the normal PR/check process.

**Recommended: remove the ChatGPT Codex Connector from the bypass list.** The current `always` mode permits this integration to bypass the Ruleset, including the intended PR/status-check gates. The PR-only mode is narrower only in requiring a pull request: GitHub's documentation says that such an actor may still bypass branch protections and merge that PR. It is therefore not an acceptable substitute for required CI/review enforcement. The connector should create and merge PRs only when all normal rules are met. If the connector cannot merge after bypass removal, the repository owner can perform the final merge manually in the GitHub UI after checks pass.

The owner should retain normal repository administration access. The goal is not to lock the owner out; it is to prevent routine automation from silently bypassing review and CI rules.

## 4. CI status names

The workflows are being renamed to make every check selectable without ambiguous duplicate job names.

Expected PR check names after the naming PR has run:

- `python-tests-pull_request`
- `python-reference`
- `bitcoin-core-cpp`
- `sha02-core-cblockheader-integration`
- `sha02-192-round-trace`
- `sha02-192-round-cpp-crosscheck`
- `full-header-cblockheader-integration`

Select these exact names in the Ruleset only after they appear in the GitHub UI's recent status-check suggestions for a pull request targeting master. Expected source: GitHub Actions, where the UI offers a source selector.

The `python-tests-push` check is the post-push branch run and should not substitute for the PR check in the merge gate.

## 5. Merge method and workflow

1. Feature branch.
2. Pull request to master.
3. Required GitHub Actions checks complete successfully.
4. Human review according to the approval policy.
5. Merge commit.
6. Post-merge master CI.

Auto-merge may be considered after the required rules are verified on a test PR. It must not be enabled as a substitute for configuring the rules.

## 6. Verification checklist

After adding the remaining rules, read the Ruleset back through GitHub and confirm:

- `enforcement=active`;
- `conditions.ref_name.include` contains `~DEFAULT_BRANCH`;
- the `rules` array contains the intended rule types;
- bypass actors are empty or explicitly approved;
- a test PR to master is blocked when one required check fails;
- a test PR cannot merge without its required PR/review conditions;
- a successful test PR can merge using a merge commit.

Do not infer that a protection works merely because the ruleset is named, saved, or active.


## 7. Auto-merge clarification — repository feature vs per-PR state

Repository `allow_auto_merge=true` means the feature is available. It does not automatically enable Auto-merge on every pull request.

Per-PR Auto-merge must be enabled on an individual PR while it has outstanding merge requirements. If the PR is already in a clean/mergeable status, GitHub may reject the enable call with `Pull request is in clean status`; at that point the PR can be merged directly by an authorized actor.

On PR #32, the connected integration attempted per-PR Auto-merge after all required CI jobs were already green. GitHub returned `Pull request is in clean status`. The PR was then merged explicitly using a merge commit after verifying all seven checks. This is not evidence that Auto-merge is unavailable; it reflects the clean status and the current Ruleset's absence of required checks.

**Safety boundary:** do not rely on Auto-merge as a CI gate until the Ruleset requires a PR and the exact GitHub Actions status contexts. The current Ruleset still has no required-check rule and retains an unconditional Codex Connector bypass.


## 7. Auto-merge clarification — repository feature vs per-PR state

Repository \`allow_auto_merge=true\` means the feature is available. It does not automatically enable Auto-merge on every pull request.

Per-PR Auto-merge must be enabled on an individual PR while it has outstanding merge requirements. If the PR is already in a clean/mergeable status, GitHub may reject the enable call with \`Pull request is in clean status\`; at that point the PR can be merged directly by an authorized actor.

On PR #32, the connected integration attempted per-PR Auto-merge after all required CI jobs were already green. GitHub returned \`Pull request is in clean status\`. The PR was then merged explicitly using a merge commit after verifying all seven checks. This is not evidence that Auto-merge is unavailable; it reflects the clean status and the current Ruleset's absence of required checks.

**Safety boundary:** do not rely on Auto-merge as a CI gate until the Ruleset requires a PR and the exact GitHub Actions status contexts. The current Ruleset still has no required-check rule and retains an unconditional Codex Connector bypass.
