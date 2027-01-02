# Create Release Notes & PR

**Read `References/Pass Preamble.md` first; it governs everything below.** Pass Name: `the Release Notes & PR step`. Write scope: **git and GitHub only** — a branch, commits of the session's existing changes, and the PR. No add-on file edits, except README image tags the maintainer pastes (phase 2) and a Blocker's smallest fix (phase 4): the code is tested and frozen when this pass runs (Pass Preamble → Standing scope).

Run after the Prelaunch Review passes — this is how a release leaves the machine. It drafts the release notes, and once you approve them they become the PR body and the text for the GitHub release you write when tagging.

## Identity — paramount; gate everything on it

**No PII from this computer ever reaches git or GitHub, and the only GitHub identity ever used is `Gogo1951`.** The maintainer's other GitHub accounts are never used, named, or hinted at; nothing may link a personal identity with gaming. This outranks every other instruction, including finishing the pass.

Phase 0, before anything else:

1. **Repo-local author identity, set every run:** as bare calls from the repo folder (no `cd`, pipe or redirect): `git config user.name "Gogo1951"` and `git config user.email "Gogo1951@users.noreply.github.com"`. Repo-local only — never read out, print, or modify the global git config; the repo-local value shadows it.
2. **Acting account:** `gh api user --jq .login`, run bare, must print `Gogo1951`. Any other account: stop the pass and tell the maintainer to switch (`gh auth switch`). Never proceed with the wrong account, never "just this once."
3. **Verify after every commit:** `git log -1 --format='%an %ae / %cn %ce'` shows Gogo1951 with the noreply address as both author and committer. Anything else is amended before push.

**PII sweep on everything that leaves the machine** — branch name, commit messages, PR title and body, release notes: no real names; no email address other than the Gogo1951 noreply; no absolute local paths (`/Users/...`, `C:\Users\...` — repo-relative paths only); no machine or host names; no other account handles except the Special Thanks credits the maintainer approved. Commits carry no trailers, co-author lines included.

## GitHub status: warn, never block

In Phase 0, `WebFetch` `https://www.githubstatus.com/api/v2/summary.json`. If any unresolved incident, in-progress maintenance, or non-`operational` status touches Git Operations, API Requests, Pull Requests, or Actions (the packager runs on Actions when the tag is pushed), open the Phase 2 message with a one-line warning: the affected components, the incident title, and a link to https://www.githubstatus.com/. Then carry on; whether to wait is the maintainer's call. All clear: say nothing. Fetch failed: say in one line that GitHub's status couldn't be checked.

## Always Start From the Latest `main`

**A PR is built on what is on GitHub right now, never on a branch or fork left over from earlier.** Building on a stale base is how a PR ends up rebuilt from scratch.

- **Gogo1951's own add-on:** `git fetch -q origin --tags`, then branch from `origin/main`. Open the PR with `gh pr create --repo Gogo1951/{Repo} --base main`, since `gh` aims a fork's PR at its parent by default.
- **Someone else's add-on** (it has no row in `References/Gogo Add-ons Complete List.md`): the PR goes to the original repo, and its base is that repo's latest default branch, never Gogo1951's fork.
    1. `gh repo fork {Owner}/{Repo} --clone=false` (it does nothing when the fork exists), then `gh repo sync Gogo1951/{Repo}` to bring the fork's default branch level with the original. If the sync refuses because the fork has diverged, stop and tell the maintainer; never force it.
    2. Add the original as `upstream` if it's missing (`git remote add upstream https://github.com/{Owner}/{Repo}.git`), `git fetch -q upstream --tags`, and branch from `upstream/{default branch}`.
    3. Push the branch to the fork (`git push -u https://github.com/Gogo1951/{Repo}.git release/<slug>`) and open the PR with `gh pr create --repo {Owner}/{Repo} --head Gogo1951:release/<slug>`.

## Workflow — six phases (0–5), all required

0. **Identity gate** above, the GitHub status check, plus permissions per the preamble.
1. **Gather the changes: everything since the last release, never just this session.** The notes cover every change a player gets between the previous release and this one, including work merged in earlier sessions or edited on GitHub and never tagged. Fetch the base per Always Start From the Latest `main`, then `git describe --tags --abbrev=0 {base}` for the last release tag (no tag means a first release: everything counts). Sources, all of them: `git log --oneline <tag>..{base}` and `git diff <tag> {base}` for what already landed since that tag; the working-copy diff for what this pass commits. Build the change list from what the player experiences, never from the code's shape.
   **Then match the change list to GitHub issues, every time, unasked.** Run `gh issue list --repo {Owner}/{Repo} --state open --limit 100 --json number,title,body` against the repo the PR goes to, and also take every `#N` named in the commits since the tag, and every `#N` a session this cycle started from or worked on, read from the cycle's sessions (below), and every player named in those transcripts, in the maintainer's words or in a screenshot they pasted, as reporting, suggesting or testing something this release ships. Open every pasted screenshot: a relayed Discord report often shows the name only in the picture. Match each name to what it reported before asking about Special Thanks. Also take every issue closed as completed since the last release tag (`gh issue list --repo {Owner}/{Repo} --state closed --search "closed:>{tag date} reason:completed"`) as Fixed, unless its closing comment, or the last release PR's Linked Issues block, shows it shipped in an earlier release, so it is still listed in the PR's Linked Issues. Each open issue the release fully fixes is **Fixed**; one it only partly addresses is **Related**. Judge by what the issue reports, not by its title alone.
   **The cycle's sessions.** The one sanctioned read outside the launch folder: the Claude Code transcripts for this folder, in `~/.claude/projects/`, under the folder named for the launch folder's path with every character other than a letter or digit turned into `-`. Read only the `.jsonl` files changed since the last release tag's date (`git log -1 --format=%cI {previous tag}`), in place (jq, grep); never copy them or their text out of that folder, and never quote one on GitHub. The one exception: a pasted screenshot may be saved to the session's scratchpad to open it, and is deleted before the pass reports. If there are none, say so in one line.
   **Then look for leftovers, so they are settled before the PR and step 13 has none to find.** A leftover is anything the cycle opened and never closed: something the maintainer asked for, or picked from a review, that isn't in the add-on yet; a problem a session saw and left with no prompt or card for it, or whose prompt ran and failed; something a session said it would do, or couldn't check or finish, that is still not done; or something waiting on the maintainer, such as a question or a picture to upload. Check the working copy and GitHub `main` first, since it may be done already. Only the maintainer's own decision closes one without the work: what they turned down or tabled, and any prompt they were given and chose not to run. An in-game test is theirs to run and is never one. Never drop a leftover because it looks small: leftovers get fewer when earlier steps close what they open, never when this look counts less.
2. **Draft and confirm — one gate for everything.** Draft the release notes (format below), the PR title and the branch slug. Print the full draft as a fenced `markdown` block in the reply first. Then ask which version ships, offering 2 drafts that take different angles (for example, leading with the release's biggest change versus a flat list), each option carrying its full release notes as the option's preview, so the maintainer compares real text, never a bare Approve. Present them together per Style Guide → ASKING THE MAINTAINER, naming the last release tag the notes run from, the version line, which base the branch comes from (own repo or someone else's), and the Fixed and Related issues by number and title (or `No linked issues.`); settle each issue from the record first: closed since the last tag means Fixed; ask one multi-select question, "Which of these are done with this release?", about every open issue the record can't settle as Fixed, Related ones first, and each one the maintainer picks becomes Fixed; leave the question out when there are none; ask one question about the leftovers, when phase 1 found any, `Ship without them (Recommended)` first, which files one GitHub issue each for the next cycle (Rules) and changes nothing else, and say on any option that changes a file the game loads that it means testing again; one the maintainer says to drop is never raised again, and a feature among those goes under `## Rejected Ideas`; ask for Special Thanks, and **wait for the yes**. A modification is an approval of the modified version. Nothing is pushed or created on GitHub before approval.
3. **Execute.** Re-read the working-copy diff right before committing. If a player-facing change came or went since the notes were approved, update the notes to match and ask again before pushing. Then run `git log --oneline {base}..HEAD`. For each unpushed local commit, save a copy of every file it adds or changes and copy them back after the switch, so they ship in the release commit under the Gogo1951 identity. Never cherry-pick or push those commits. Then branch from the freshly fetched base (`git switch --no-track -c release/<slug> {base}`); commit everything the cycle changed, new files included, so `git status --short` then lists only what Rules keeps out of a release — developer-level detail belongs in commit messages, concisely. **Before pushing, run `git grep -n '^## Interface:' HEAD -- '*.toc'` and confirm every target TOC in `Development/01 - Local Setup.md` is there with its number. If one is missing, stop: commit it if the working copy has it, otherwise report it as a Blocker. Never push or hand off for tagging otherwise.** Session Prep edits only the working copy, so this checks what actually ships. Then push, and open the PR with `gh pr create`, the approved title, and as the body the approved release notes followed by the Linked Issues block (below), passed as one quoted `--body` argument, never through `$(...)` or a heredoc. **The first reply after the PR opens gives its link and the final approved notes in one fenced `markdown` block, ready for the GitHub release: Special Thanks and every other change included, the Linked Issues block left out, even when checks are still running.** If the notes change after that, update the PR body and give the full block again in the same reply. If a bare `git config` or `gh` call still fails in the sandbox, stop and hand the maintainer the exact command to run in Terminal.
4. **Verify the links, then report.** Run `gh pr view {PR} --repo {Owner}/{Repo} --json closingIssuesReferences` and confirm every Fixed issue that is still open is listed. One closed before the PR opened is never listed, and its line in the body is enough. If an open one is missing, fix the PR body with `gh pr edit --body` and check again. Then run `gh pr checks {PR} --repo {Owner}/{Repo}`, bare. A failed check is a Blocker: fix it here, on the release branch, with the smallest change that passes it, pushed as a new commit and reported in one line, naming the one thing to retest if it changed a file the game loads. Checks still running: say so in one line. If the session can't wait on them (the desktop app forbids polling), end the turn there. When the maintainer comes back to the session, or the app wakes it for a failed check or the review bot's comments, finish phase 4 from that point. Once the checks pass, wait for any review bot's comments (CodeRabbit posts its review after its own check passes). A Skipped CodeRabbit check does not mean no review: finish phase 4 without it only once CodeRabbit's skip comment is the last word from it and the other checks have passed. Sort its findings into the add-on's own files and the kit copies. A finding that breaks the add-on for players is a Blocker: ask one question, fix it now (naming the one thing to retest) or ship and file it. File every other finding in the add-on's files as a next-cycle issue, without asking, and leave the code alone. Kit findings always go to Guide Feedback with full detail: file, function, what's wrong, the fix, and whether it was confirmed in code. Reply in each thread that was fixed. Report the PR link, the base it was built on, the Phase 0/3 identity verification plus each committed TOC's `## Interface:` value in one line, and the Fixed issues as links, saying they close when the PR merges.
5. **Offer the close-out.** Offer `Development/13 - Post Merge Sanity Check.md` as a card (Pass Preamble → Next Pass), to start once the PR is merged. It tests that the release landed and the cycle left nothing open.

## Release Notes format

Exact skeleton. Include only sections that have items — an empty section is dropped outright, never left as a bare heading. The version line and Downloads are always present:

```
# Release Notes

## YYYY.MM.DD.A

What changed, as a player would notice it.

### New Features

* One line per item.

### Improvements

* One line per item.

### Defect Fixes

* One line per item.

### Special Thanks

* **{Name}** // {What they helped with, e.g. Coming up with the idea behind X.}

### Downloads

* [CurseForge]({CurseForge URL})
* [Wago]({Wago URL})
```

The version line is the tag the maintainer will push, in the house `YYYY.MM.DD.A` form (the letter advances for a second release on the same day) — confirm it in Phase 2. **Special Thanks is optional, but ask for it every time**: in Phase 2, ask who helped with this release (testers, idea sources, defect reporters) as a multiple-choice question: offer the GitHub handles of this release's issue reporters, leaving out Gogo1951, every name a Fixed issue's body credits on a `Special Thanks:` line (filed for a player outside GitHub), and every player phase 1 found named in the cycle's transcripts, plus `Nobody this time`, and the maintainer can type others. Drop the section only when the answer is nobody. Downloads always closes the notes, both links taken from the add-on's master-list entry.

When the last tag is from the same day (the letter advances), start from that release's notes (`gh release view <tag>`) and fold this release's changes into them, so the notes cover the whole day; update any earlier bullet the new work changes.

**Written for players, not developers.** Every bullet says what the user will notice, in plain language — never function names, file names, APIs, or internals. Developer detail goes in commit messages, not release notes. Keep it short and human: one line per bullet, the whole thing readable at a glance. The no-em-dash and straight-quotes rules bind this copy (Style Guide → TONE AND COPY → In-Game Rendering Rules).

**README changes never appear in the release notes. Never.** Leave out every change to any `README*` file (`README.md`, `README-Notes.md`, `README-Technical.md`, `README-Testing.md`, or any other): no bullet, no mention in the summary, not folded into another item, and not reworded as a documentation or description update.

## Linked Issues block

Every Fixed and Related issue goes in the PR body, after the release notes, so GitHub links them to the PR and closes the Fixed ones when it merges into `main`. One closing keyword per issue, never a comma list (GitHub reads only the first number). Drop the block only when there are no linked issues; drop either line group when it is empty:

```
### Linked Issues

* Fixes #{N} // {Issue title}
* Related to #{N} // {Issue title}
```

For a PR to someone else's repo, the numbers are that repo's issues. The block stays out of the GitHub release text.

## Rules

- **Not a git repo means Session Prep didn't finish.** Run only the first line of `Development/01 - Local Setup.md` → Session Prep's Prep 1 (the git wiring), never its checkout line, since the working copy now holds this release's edits; if the remote can't be wired, stop and say so.
- **Never commit a deletion of a scaffolding file** (`.pkgmeta`, `.luacheckrc`, `LICENSE`, `.github/`, `.gitattributes`, `.gitignore`), **or a hand edit to a shared one** (`.github/workflows/`, the issue forms, `.gitattributes`, `.gitignore`), which changes only in Common-Core (Style Guide → COMMON-CORE). A shared file or kit copy that matches Common-Core's current one is committed with the release, as CI's checks need (`Development/01 - Local Setup.md` → Session Prep's Prep 0). A staged deletion of one is always a mistake.
- **Compare the kits before pushing.** Steps 8 to 13 skip Prep 0's kits call, and CI fails a copy that isn't current. Once the release is committed, check the blob hashes from `git ls-tree -r HEAD` against Common-Core's from `gh api "repos/Gogo1951/Common-Core/git/trees/main?recursive=1"`: every file under `addon-files/`, and every file of each kit under `addon-kits/{Kit}/` whose Lua file the add-on has, at the same path in the add-on. All match: carry on. Any missing or different: run Prep 0's kits call (blocked: have the maintainer run it in Terminal from the add-on folder), then commit the refreshed copies. A shared file needs no retest; a kit that changed since testing does, so name it and the one thing to retest before pushing.
- **Never commit a library update under `Includes/Libraries/`.** Common-Core's release workflow refreshes those folders from `.pkgmeta` and commits them itself, so a local edit there is overwritten. The one exception is adding or removing a library: its `.pkgmeta` external and its folder land, or leave, in the same commit, since CI fails either without the other (Style Guide → COMMON-CORE → What CI Enforces). Session Prep's Prep 3 refreshes these folders at step 1, so local differences from `main` there are expected and never committed. Any other staged change under `Includes/Libraries/` is a mistake — revert it before pushing.
- **`README-Notes.md` is committed with the release** whenever it differs from the base, even if only earlier sessions changed it (Pass Preamble → Permissions). It is never printed or handed over to paste. Before committing it, file an issue for any `## Tabled` line without a link and add the link.
- **Issues this pass files** go through bare `gh issue create --repo {Owner}/{Repo} --title "…" --body "…" --label "…"` calls, one quoted argument each, never through `$(...)` or a heredoc, written fresh in plain words, with one Area, one Priority (`Priority: 2 Normal`) and one Type label from Common-Core's `scripts/sync-labels.sh`. On someone else's repo, never create one: give its title and body to file by hand.
- **Never tag the release.** Tagging is the maintainer's manual act; the tag push is what triggers Common-Core's release workflow.
- No force-push, and no history rewrites beyond amending an unpushed commit's authorship.
