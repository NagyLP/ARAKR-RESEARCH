# GitHub Pull, Review and Merge Automation

**Repository:** `NagyLP/ARAKR-RESEARCH`  
**Default branch:** `master`  
**Policy owner:** Kapitány  
**Execution role:** Elsőtiszt

## 1. What the connected GitHub integration can do

The connected GitHub integration can read repository files and commits, create branches, create/update pull requests, enable GitHub native auto-merge where repository policy permits, and merge pull requests using GitHub's merge API.

It does not provide a local working-tree checkout. A previous local `git ls-remote` attempt from the assistant's execution container failed because DNS resolution was unavailable. Therefore the assistant must not claim to have run a native local `git pull` unless a future command actually succeeds.

The Kapitány can pull locally; subsequent GitHub API reads will observe the resulting remote commits and refs.

## 2. Required GitHub settings for safe unattended auto-merge

Before enabling unattended auto-merge:

1. Open **Settings → General → Pull Requests**.
2. Enable **Allow auto-merge**.
3. Open **Settings → Rules → Rulesets** (or Branch protection rules).
4. Create a rule targeting `master`.
5. Require pull requests for changes to `master`; prohibit force pushes and deletion of `master`.
6. Require the relevant GitHub Actions status checks. Select the actual job names emitted by the active workflows, including `sha02-192-round-cpp-crosscheck` when SHA-02 trace code changes.
7. For research changes that require independent scientific review, require a human review or a separate reviewer decision. CI success is not independent verification.

**Current connector boundary (live audit, 2026-12-05):** the connected GitHub integration can read repository Rulesets, including their rule arrays and bypass actors. It does not expose a Ruleset create/update/delete action. The branch-protection read endpoint returned 403 under the current integration permissions. Configure or correct live rules through GitHub's web UI, then read the Ruleset back and verify the actual rule array.

## 3. Per-PR automatic merge sequence

Once the repository rules above are active:

1. Create a dedicated branch from the latest observed `master`.
2. Commit changes to that branch only.
3. Open a PR targeting `master`.
4. Ensure the PR is not draft and inspect the complete diff.
5. Enable native GitHub auto-merge with method `merge`.
6. GitHub merges only when its configured requirements are satisfied.
7. Read back the PR state and merge commit SHA; update the project log.

If required checks or reviews are not configured, auto-merge may be eligible immediately. Do not enable it until the Kapitány has confirmed the repository rules are active.

## 4. Merge method policy

| Method | Effect | ARAKR default |
|---|---|---|
| Merge commit (`merge`) | Preserves branch commits and creates an explicit integration commit | **Preferred** for research branches |
| Squash (`squash`) | Collapses a branch into one commit | Only for trivial, self-contained changes |
| Rebase (`rebase`) | Replays commits linearly and rewrites commit identities | Avoid for shared multi-agent branches |

There is no combined GitHub PR method named “Merge & Rebase”. Merge and rebase are distinct strategies.

## 5. Local Git commands for the Kapitány

Synchronize a local master safely:

```bash
git switch master
git fetch origin
git pull --ff-only origin master
```

Update an unpublished, single-owner feature branch:

```bash
git fetch origin
git rebase origin/master
```

For a branch shared with other contributors or agents, do not rebase published commits. Prefer creating a fresh branch from current master or merging master into the work branch under a documented policy.

## 6. GitHub CLI alternative

With GitHub CLI authenticated and repository policy configured:

```bash
gh pr merge <PR_NUMBER> --auto --merge
```

This requests GitHub native auto-merge using a merge commit. To merge immediately rather than wait for checks:

```bash
gh pr merge <PR_NUMBER> --merge
```

Do not use the immediate command when required CI/review gates are expected.

## 7. Multi-agent branch discipline

- Keep one issue, one owner/agent, one branch, and one PR per work packet.
- Do not let two agents edit the same branch concurrently.
- Give independent reviewers read-only source access and require separate review artifacts.
- Use merge commits to preserve provenance of each agent contribution.
- Treat Copilot profile files as templates only. A session is active only after an assignment/session, agent-created branch, commit, comment, or PR is observable.
- The current GitHub connector cannot launch or assign Copilot custom-agent sessions directly; the Kapitány must select Copilot and the desired profile in the issue Assignees UI.
- Never grant an agent permission to unlock SHA-03, start ARAKR training, create further agents, or accept final architecture.

## 8. Current automation evidence

- GitHub Actions workflows exist for Python research tests and SHA-02 native/reference checks.
- Latest observed push run after PR #20: [#47563949726](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47563949726), run number 152, SUCCESS (`python-tests`). The subsequent PR #21 validation run [#47564120245](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47564120245) passed all five SHA-02 jobs, including the C++ cross-check.
- The SHA-02 C++ 192-round cross-check job is confirmed SUCCESS in runs #47564120245 and #47564294529. Run #47564294529 also passed the full SHA-02 suite on the updated PR head.
- Native auto-merge and `master` branch protection are NOT confirmed configured.
- Until branch protection is confirmed, the Elsőtiszt will run CI, inspect its results, and merge explicitly after checks pass, rather than enabling potentially immediate auto-merge.


## Latest PR #21 validation

- SHA-02 workflow #47564294529: all five jobs SUCCESS, including the 192-round Python/C++ cross-check.
- Python research suite #47564294561: SUCCESS.
- Full CBlockHeader integration #47564294535: SUCCESS.
- PR #22 merged concurrently; PR #21 is three commits behind latest master, with no overlapping changed file paths observed.


## 2026-12-05 — PR #21 merge outcome

PR #21 was merged using a merge commit after the relevant PR-head validation passed. The repository-level auto-merge and `master` branch-protection settings are still unconfirmed. This manual merge is not evidence that unattended auto-merge has been configured.


## 2026-12-05 — Live `Elsőtiszt` Ruleset read-back after PR #37

- Repository-level `allow_auto_merge=true`; merge-commit, rebase and squash methods are enabled.
- Ruleset ID `28832691`, name `Elsőtiszt`, `enforcement=active`, target `~DEFAULT_BRANCH`.
- Actual live rules: `non_fast_forward` and `deletion` only. There is no PR-required rule, required status-check rule, required approval, or conversation-resolution requirement.
- Bypass actor: Integration ID `1144995` (ChatGPT Codex Connector), `bypass_mode=always`. The current user's `current_user_can_bypass` field reads `never`.
- Repository-level Auto-merge availability does not enable Auto-merge for each PR. Auto-merge must be enabled per PR while merge requirements remain outstanding.
- **Operational decision:** do not rely on unattended Auto-merge as a validation gate under this Ruleset. First enable a PR-required rule and the exact GitHub Actions PR status contexts listed in the Ruleset profile; remove or explicitly redesign the unconditional integration bypass; then verify the enforcement using a test PR.
- PR #37 was merged explicitly using a merge commit after Python, SHA-02 (5/5), and full-header PR workflows succeeded.
