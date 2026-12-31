# Post Merge Sanity Check

**Read `References/Pass Preamble.md` first; it governs everything below.** Pass Name: `the Post Merge Sanity Check`. Write scope: **GitHub issues only** — closing the release's Fixed issues and creating the issues you approve. No code, no file edits, no commits, no push, no PR, unless the maintainer asks to fix tickets now (Step 13 closes out the cycle, below).

Run once step 12's PR is merged into `main`: clean up, document, close out for the day. It closes the release's Fixed issues, writes down what's still open as issues for the next cycle, and hands over the Guide Feedback block. Whatever it finds is an issue for the next cycle, unless the maintainer asks to fix it now.

**Identity.** `Development/12 - Create Release Notes & PR.md` → Identity binds this pass: `gh api user --jq .login`, run bare, must print `Gogo1951` before any GitHub write, and its PII sweep covers every issue title, body, label and comment this pass writes. Nothing from a session transcript is quoted into an issue: issues are written fresh, in plain words.

## Workflow — four phases (0–3), all required

0. **Identity check** above, plus permissions per the preamble.
1. **Confirm the merge.** `git fetch -q origin --tags` (`upstream` for someone else's add-on, per step 12 → Always Start From the Latest `main`). Find the release PR: the one the maintainer names, else the newest merged `release/…` PR (`gh pr list --repo {Owner}/{Repo} --state merged --limit 5 --json number,title,headRefName,mergedAt,mergeCommit`). Not merged yet: stop and say so in one line. Untagged (`git tag --contains {merge commit}`) is a one-line reminder: tagging stays manual.
2. **Gather what's still open.**
    - **Fixed issues.** `gh pr view {PR} --repo {Owner}/{Repo} --json closingIssuesReferences`, then `gh issue view {N} --json state` for each. Close any still open with `gh issue close {N} --repo {Owner}/{Repo} --comment "Fixed in #{PR}."`. On someone else's repo, closing is the owner's: report any still open instead.
    - **The cycle's sessions.** This pass's one sanctioned read outside the launch folder: the Claude Code transcripts for this folder, in `~/.claude/projects/`, under the folder named for the launch folder's path with every character other than a letter or digit turned into `-`. Read only the `.jsonl` files changed since the last release tag's date (`git log -1 --format=%cI {previous tag}`). Read them in place (jq, grep); never copy them or their text out of that folder. The one exception: a pasted screenshot may be saved to the session's scratchpad to open it, and is deleted before the pass reports. If there are none, say so in one line and work from this session's checks alone.
    - **From those, collect:** fix or feature prompts that never ran (never one the maintainer turned down or tabled); defects or questions a pass raised and the cycle never settled; anything a pass said it couldn't check or finish; every Guide Feedback section; and every `## Tabled` line in `README-Notes.md` with no issue link.
    - **Leave out** any issue already open (`gh issue list --repo {Owner}/{Repo} --state open --limit 100 --json number,title,body`; judge by what it reports, not its title), and every guide or kit item Common-Core `main` already reflects (fetch the file it names and check).
3. **Report, then file on the maintainer's word.** The report (below) lists every ticket in full, as the UX and Code Reviews list their prompts, and asks no question. `go`, `yes`, `fix them` or `batch fix it` runs every ticket's prompt now, by the Batch rules (Step 13 closes out the cycle, below); `file them` files every ticket; ticket numbers (`2 and 4`) file only those; `none` files nothing. Create each with `gh issue create --repo {Owner}/{Repo} --title "…" --body "…" --label "…"` as bare calls, one quoted argument each, never through `$(...)` or a heredoc. Every issue carries one Area, one Priority and one Type label from Common-Core's `scripts/sync-labels.sh`; items are `Priority: 2 Normal`. Reply with each issue's link in one line. On someone else's repo, never create issues: give each as a title and body to file by hand.

## Report format

1. **Verdict**, one line: `🟢 Everything You Asked for This Cycle Shipped.`, or `🟡 N Things You Asked for Didn't Ship:` with one line each.
2. **Release**, one line: the PR link, plus the tag reminder if untagged.
3. **Fixed issues**, one line each with its final state, or `No linked issues.`
4. **Tickets to file**, each as `Ticket N: {issue title}` on its own line with the issue body under it in one or two plain sentences, exactly as it would be filed, in two groups: **Loose ends** (a defect or question the cycle never settled, something a pass couldn't check or finish, a tabled feature with no issue yet) and **Suggestions you didn't take** (review prompts that never ran; these are not misses). Labels are chosen when a ticket is created, never printed. Left out when there are none, and so is the closing line.
5. **Guide & Kit Changes**: one line saying how many, then the Guide Feedback copy box. The items are never also listed outside the box.
6. **One closing line**, after the box and before the step 14 card: `Say go to run all N prompts now, say file them to file them all, or name the numbers to file only those.`

Each ticket's plain line is followed by a self-contained fix prompt in its own `markdown` copy box, with `Ticket N: short title` on its first line (Pass Preamble → Report format — fix prompts), and the last one is followed by the Batch prompt (Pass Preamble → Batch apply). `go` runs the prompts by the Batch rules; `file them` or ticket numbers file the tickets. A `## Tabled` line's ticket is the exception: it gets no prompt and is only filed, since a tabled feature stays out until the maintainer asks for it by name (Pass Preamble → Standing scope).

## Guide & Kit Changes

**This gathers the cycle's Guide Feedback into one list.** Style Guide → GUIDE FEEDBACK binds every item, its bar included; the two-item cap counts only items step 13 adds itself, since each carried-in pass already met its own. Triage's four never-items apply too (no dates, no add-on's current state, no bad examples, no personal information).

- **One numbered item per change, inside the box:** the file under `Add-on Guide/` or `addon-kits/`, what it says now, what happened this cycle, and the suggested edit, in plain words. Same-point items from different sessions merge into one; conflicting ones are listed as a conflict.
- **Every earlier pass's Guide Feedback item is carried in word for word**, so the maintainer triages this one list instead of hunting for the others. Routine data items (Style Guide → GUIDE FEEDBACK) ride along, marked routine.
- **Close with** the Guide Feedback copy box (Style Guide → GUIDE FEEDBACK → Format) holding every item, word for word. It is mandatory.

**Step 13 closes out the cycle.** It offers no follow-up task, only the tickets, their prompts, the Guide Feedback block and, last, the card for `Development/14 - Reset for CurseForge.md` (Pass Preamble → Next Pass). If the maintainer asks to fix tickets now, fix them in this session and ship them in the release's one follow-up PR, by step 12's Identity rules, with the fixed issues in its Linked Issues block. Run `gh pr list --repo {Owner}/{Repo} --state open` first: if a Gogo1951 follow-up PR for the same untagged release is already open, even from another session, fetch its branch, add the fixes there, and update its title and notes; never open a second. If there is none, open it by step 12's Always Start From the Latest `main` rules. When no fixes were asked for, once the issues are created, the reply is their links and the step 14 card.
