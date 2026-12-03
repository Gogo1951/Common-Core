# Post Merge Sanity Check

**Read `References/Pass Preamble.md` first; it governs everything below.** Pass Name: `the Post Merge Sanity Check`. Write scope: **GitHub issues only** — closing the release's Fixed issues and creating the issues you approve. No code, no file edits, no commits, no push, no PR, ever.

Run once step 12's PR is merged into `main`: clean up, document, close out for the day. It closes the release's Fixed issues, writes down what's still open as issues for the next cycle, and hands over the Guide Feedback block. Nothing it finds is fixed here: whatever it finds is an issue for the next cycle.

**Identity.** `12 - Create Release Notes & PR.md` → Identity binds this pass: `gh auth status`, run bare, must show `Gogo1951` before any GitHub write, and its PII sweep covers every issue title, body, label and comment this pass writes. Nothing from a session transcript is quoted into an issue: issues are written fresh, in plain words.

## Workflow — four phases (0–3), all required

0. **Identity check** above, plus permissions per the preamble.
1. **Confirm the merge.** `git fetch -q origin --tags` (`upstream` for someone else's add-on, per step 12 → Always Start From the Latest `main`). Find the release PR: the one the maintainer names, else the newest merged `release/…` PR (`gh pr list --repo {Owner}/{Repo} --state merged --limit 5 --json number,title,headRefName,mergedAt,mergeCommit`). Not merged yet: stop and say so in one line. Untagged (`git tag --contains {merge commit}`) is a one-line reminder: tagging stays manual.
2. **Gather what's still open.**
    - **Fixed issues.** `gh pr view {PR} --repo {Owner}/{Repo} --json closingIssuesReferences`, then `gh issue view {N} --json state` for each. Close any still open with `gh issue close {N} --repo {Owner}/{Repo} --comment "Fixed in #{PR}."`. On someone else's repo, closing is the owner's: report any still open instead.
    - **The cycle's sessions.** This pass's one sanctioned read outside the launch folder: the Claude Code transcripts for this folder, in `~/.claude/projects/`, under the folder named for the launch folder's path with every character other than a letter or digit turned into `-`. Read only the `.jsonl` files changed since the last release tag's date (`git log -1 --format=%cI {previous tag}`). Read them in place (jq, grep); never copy them or their text out of that folder. If there are none, say so in one line and work from this session's checks alone.
    - **From those, collect:** fix or feature prompts the maintainer answered `None for now` or left unpicked (never one they turned down); defects or questions a pass raised and the cycle never settled; anything a pass said it couldn't check or finish; and every Guide Feedback section and every kit-change block (Pass Preamble → Kits and the guide change only in Common-Core).
    - **Leave out** any issue already open (`gh issue list --repo {Owner}/{Repo} --state open --limit 100 --json number,title,body`; judge by what it reports, not its title), and every guide or kit item Common-Core `main` already reflects (fetch the file it names and check).
3. **Report, ask once, then create.** The report (below), ending with one question per Style Guide → ASKING THE MAINTAINER, the same three options as Pass Preamble → Batch apply, worded for issues: `Create all (Recommended)` / `Pick which ones` / `None for now`. Then create the chosen issues with `gh issue create --repo {Owner}/{Repo} --title "…" --body "…" --label "…"` as bare calls, one quoted argument each, never through `$(...)` or a heredoc. Every issue carries one Area, one Priority and one Type label from Common-Core's `scripts/sync-labels.sh`; items are `Priority: 2 Normal`. Reply with each issue's link in one line. On someone else's repo, never create issues: give each as a title and body to file by hand.

## Report format

1. **Release**, one line: the PR link, plus the tag reminder if untagged.
2. **Fixed issues**, one line each with its final state, or `No linked issues.`
3. **Proposed issues**, numbered `Issue N`: the title, one plain sentence saying what the next cycle should do, and its three labels. Left out when there are none, and so is the question.
4. **Guide & Kit Changes**, the full list (below), when there is any.
5. The question, last.

## Guide & Kit Changes

**This gathers the cycle's Guide Feedback and kit-change blocks into one list.** Style Guide → GUIDE FEEDBACK binds every item, its bar included; the two-item cap counts only items step 13 adds itself, since each carried-in pass already met its own. Triage's four never-items apply too (no dates, no add-on's current state, no bad examples, no personal information).

- **One numbered line per change:** the file under `Add-on Guide/` or `addon-kits/`, what it says now, what happened this cycle, and the suggested edit, in plain words. Same-point items from different sessions merge into one; conflicting ones are listed as a conflict.
- **Every earlier pass's Guide Feedback item is carried in word for word**, so the maintainer triages this one list instead of hunting for the others. Routine data items (Style Guide → GUIDE FEEDBACK) ride along, marked routine.
- **Close with** one Common-Core copy block (Pass Preamble → Copy blocks), headed `Guide Feedback - {Add-on Name}`, whose prompt is the triage line `Triage this Guide Feedback using Add-on Guide/References/Guide Feedback Triage Prompt.md.`, then the stamp `Generated on [Date] after performing the Post Merge Sanity Check on [Add-on Name].` and every item, word for word. The block is mandatory.

**Step 13 ends the cycle.** It offers no next pass, no fix and no follow-up task, only the issues and the Guide Feedback block. Once the issues are created, the reply is their links and nothing follows.
