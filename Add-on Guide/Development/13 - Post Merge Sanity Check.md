# Post Merge Sanity Check

**Read `References/Pass Preamble.md` first; it governs everything below.** Pass Name: `the Post Merge Sanity Check`. Write scope: **closing the release's Fixed issues on GitHub, and nothing else**, unless the release is broken (below).

Run once step 12's PR is merged into `main`. It confirms the release landed. **The expected result is nothing found.** Anything it does find means an earlier step failed; it is never a list of new work for the maintainer.

**Identity.** `Development/12 - Create Release Notes & PR.md` → Identity binds this pass: `gh api user --jq .login`, run bare, must print `Gogo1951` before any GitHub write.

## Workflow — three phases (0–2), all required

0. **Identity check** above, plus permissions per the preamble.
1. **Check these four things, and only these.** `git fetch -q origin --tags` first (`upstream` for someone else's add-on, per step 12 → Always Start From the Latest `main`).
    - **The release PR merged.** The one the maintainer names, else the newest merged `release/…` PR (`gh pr list --repo {Owner}/{Repo} --state merged --limit 5 --json number,title,headRefName,mergedAt,mergeCommit`). Not merged yet: say so in one line and stop.
    - **Its checks passed** (`gh pr checks {PR} --repo {Owner}/{Repo}`).
    - **The tag and version match.** When it is tagged (`git tag --contains {merge commit}`), the tag and the release notes carry this release's version, and the tag's run passed (`gh run list --repo {Owner}/{Repo} --workflow "Package and release"`). Not tagged yet is normal: tagging is the maintainer's.
    - **The Fixed issues closed.** `gh pr view {PR} --repo {Owner}/{Repo} --json closingIssuesReferences`, then `gh issue view {N} --json state` for each. Close any still open with `gh issue close {N} --repo {Owner}/{Repo} --comment "Fixed in #{PR}."`; that is this step's job, not a finding. On someone else's repo, closing is the owner's.

   **Look at nothing else.** Don't read the cycle's sessions, the code or the READMEs, and don't bring up leftovers, suggestions, wording, pictures or testing. Step 12 settled those before the PR opened.
2. **Report**, a few lines, then the Guide Feedback box and the card for `Development/14 - Reset for CurseForge.md` (Pass Preamble → Next Pass).
    - **Nothing found:** `🟢 Nothing Found.`, then one line with the PR link and whether it is tagged.
    - **The release is broken** (a check or the release run failed, or the tag or version is wrong): `🔴 {What is broken}, which step {N} should have caught.`, one line each. Then one question card: fix it now, or leave it. A yes gets the smallest change that fixes that one thing, in one PR by step 12's rules, naming the one thing to retest when it changes a file the game loads. Guide Feedback says how step {N} catches it next time.

If the maintainer asks for a change in this session, make exactly that one and nothing beside it.
