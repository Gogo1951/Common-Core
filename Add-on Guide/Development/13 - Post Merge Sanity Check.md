# Post Merge Sanity Check

**Read `References/Pass Preamble.md` first; it governs everything below.** Pass Name: `the Post Merge Sanity Check`. Write scope: **GitHub issues only**: it closes the release's Fixed issues, and files what the maintainer picks for the next cycle. Code changes only when the maintainer picks a fix (below).

Run once step 12's PR is merged into `main`. It is the cycle's test: it checks that the release landed and that the cycle left nothing open. **The expected result is little or nothing**, because the steps before it closed what they opened. Anything it finds is an earlier step's miss, so it is reported in full with the prompt that fixes it, never played down, left out or counted away. **This step finds less only when the step that missed gets fixed in the guide, never by looking at less or reporting less.**

**Identity.** `Development/12 - Create Release Notes & PR.md` → Identity binds this pass: `gh api user --jq .login`, run bare, must print `Gogo1951` before any GitHub write.

## Workflow — three phases (0–2), all required

0. **Identity check** above, plus permissions per the preamble.
1. **Check.** `git fetch -q origin --tags` first (`upstream` for someone else's add-on, per step 12 → Always Start From the Latest `main`).
    - **The release PR merged.** The one the maintainer names, else the newest merged `release/…` PR (`gh pr list --repo {Owner}/{Repo} --state merged --limit 5 --json number,title,headRefName,mergedAt,mergeCommit`). Not merged yet: say so in one line and stop.
    - **Its checks passed** (`gh pr checks {PR} --repo {Owner}/{Repo}`).
    - **The tag and version match.** When it is tagged (`git tag --contains {merge commit}`), the tag and the release notes carry this release's version, and the tag's run passed (`gh run list --repo {Owner}/{Repo} --workflow "Package and release"`). Not tagged yet is normal: tagging is the maintainer's.
    - **The Fixed issues closed.** `gh pr view {PR} --repo {Owner}/{Repo} --json closingIssuesReferences`, then `gh issue view {N} --json state` for each. Close any still open with `gh issue close {N} --repo {Owner}/{Repo} --comment "Fixed in #{PR}."`; that is this step's job, not a finding. On someone else's repo, closing is the owner's.
    - **The cycle's work all shipped.** `git status --short` shows no work left out of the release. Changes under `Includes/Libraries/` don't count: step 1 refreshes those, and step 12 never commits them.
    - **Nothing is left open.** Run step 12's leftover look again (`Development/12 - Create Release Notes & PR.md` → phase 1), by the same meaning of a leftover, over the cycle's sessions counted from the release before this one. What the maintainer answered in step 12 is settled.

   **It checks the cycle against its own record.** It starts no new review of the code, the copy or the READMEs, and it proposes no new idea. Whatever the checks show as wrong or still open, it reports, whichever check turned it up and however small: whether a finding matters is the maintainer's call, never this step's.
2. **Report**, then the Guide Feedback box and the card for `Development/14 - Reset for CurseForge.md` (Pass Preamble → Next Pass).
    - **Nothing found:** `🟢 Nothing Found.`, then one line with the PR link and whether it is tagged.
    - **Something found:** `🔴 {N} Found After the Merge.`, then each finding as its own issue with the prompt that fixes it, and the Batch prompt after the last (Pass Preamble → Report format, Batch apply). The sentence above each prompt says what is wrong and which step should have caught it. Only what the checks show: a guess is not a finding. Then one question card for all of it: `Next cycle` files one GitHub issue each (step 12 → Rules) and changes nothing, and `Fix now` runs the prompts by the Batch rules and ships them in one PR by step 12's rules. Say on `Fix now` that it means testing again when a prompt changes a file the game loads. Recommend `Fix now` when the release is broken (a check or the release run failed, or the tag or version is wrong), else `Next cycle`. Guide Feedback then carries the misses as one item: each step that missed something, what it missed, and the change that makes it catch it next time.

If the maintainer asks for a change in this session, make exactly that one and nothing beside it.
