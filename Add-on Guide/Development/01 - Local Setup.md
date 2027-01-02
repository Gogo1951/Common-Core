# Local Setup (Permissions + Session Prep)

**Step 1 of every cycle, and its Prep 0 opens every code session but step 14's.** It scopes the session's permissions to this add-on, pre-approves every data source the guide uses, pulls the latest `main` and libraries down, and opens the folder in Sublime Text.

**Access is scoped to the add-ons.** A session writes silently in any add-on's folder in any client, reads without a prompt, and reaches the open web; the guide and `WTF` are deny-listed for writes, and no write grant is ever machine-wide (What the template grants). **Access is not a reason to look:** a session never reads outside its launch folder unasked (Pass Preamble → Standing scope).

**The template is dynamic.** `References/Permission Template.json` carries a `{{ADDON}}` placeholder; the seed/launch step below renders it with **the name of the folder it's run from**, so the same template file produces a MagicEraser-scoped grant in the MagicEraser folder and a TrackingEye-scoped grant in the TrackingEye folder. Nothing is ever filled in by hand.

This file is safe to paste whole into a session: the launcher setup is human-only, and **Session Prep** at the bottom is the part Claude runs.

## Which app runs what — read this first

- **Claude Code** (Terminal, or the desktop app's Claude Code) is where **code sessions** run — every prompt in `Development/` and `Project/`, each launched **in the add-on's installed folder** (e.g. `/Applications/World of Warcraft/_classic_era_/Interface/AddOns/MagicEraser`). Claude Code is the only app that reads the permission template. With the template loaded (either path below), these sessions never prompt for a read, and prompt for a write only outside the add-on folder.
- **Guide maintenance** — the Feedback Triage and Guide Alignment passes — runs in a session launched in `~/Common-Core`, the guide's local clone: Claude Code started there with no template, or Cowork with the folder connected. **Neither reads the add-on permission template; the clone's own checked-in `.claude/settings.json` pre-approves guide work** (Cowork's Allow dialogs are the app's own layer, which no settings file suppresses), so never run permission setup there, and never judge the template by prompts seen there.

## How the template loads — two scoped paths

- **Terminal launch — session-only (cleanest).** One-time, human step: add this launcher to `~/.zshrc`:

  ```
  wowclaude() {
    local rendered
    rendered=$(mktemp -t wowclaude)
    curl -fsSL "https://raw.githubusercontent.com/Gogo1951/Common-Core/main/Add-on%20Guide/References/Permission%20Template.json" \
      | sed "s|{{ADDON}}|$(basename "$PWD")|g" > "$rendered"
    claude --settings "$rendered" "$@"
  }
  ```

  Then working on an add-on is: `cd` into its folder, run `wowclaude`. The launcher fetches the live template from GitHub, renders it for that folder and loads it via `--settings` **for that session only** — nothing is installed or copied into any add-on folder, and the grants evaporate when the session ends.

- **Desktop-app launch — folder-scoped.** The desktop app's Claude Code takes no launch flags, so there the rendered template rides in the add-on folder itself: `.claude/settings.local.json`. Session Prep's **Prep 0** below checks it, and when the folder's file is missing or stale, has the maintainer run the seed command below to write it. Current Claude Code hot-reloads settings changes, so the grants apply immediately, no relaunch. The rendered file persists in that one add-on folder only: later sessions there start prompt-free with zero approvals, and deleting the folder's `.claude/` revokes everything. The repo's `.gitignore` covers `.claude/` (Style Guide → COMMON-CORE), so the file never lands in the repo.

  To seed or heal it by hand (no session needed, takes effect in any open session there), run this in Terminal from the add-on folder:

  ```
  mkdir -p .claude && curl -fsSL "https://raw.githubusercontent.com/Gogo1951/Common-Core/main/Add-on%20Guide/References/Permission%20Template.json" | sed "s|{{ADDON}}|$(basename "$PWD")|g" > .claude/settings.local.json
  ```

- **Maintainer notes (human-only, never in-session):** if the WoW install lives somewhere other than `/Applications/World of Warcraft/`, a client folder is renamed, or the guide's clone ever moves from `~/Common-Core`, fix the paths in `References/Permission Template.json`, Pass Preamble → Copy to Other Flavors and `Development/14 - Reset for CurseForge.md`'s command. The `{{ADDON}}` placeholder is rendered by the seed/launch commands and is never edited by hand. Never edit the template itself from inside a session.

- **If auto mode still blocks Prep 0 (human-only, one time, never done by a session).** Auto mode drops the template's blanket `Bash` rule but keeps exact ones, so the template names each Prep 0 command exactly, both sides of the pipe; a Prep 0 command that changes changes there too. If a freshly seeded folder is still blocked, add this to `~/.claude/settings.json`, merging it into any `autoMode` section already there. It covers every add-on.

  ```json
  "autoMode": {
    "allow": [
      "$defaults",
      "In a World of Warcraft add-on folder, running scripts/addon.sh from the user's own repo, raw.githubusercontent.com/Gogo1951/Common-Core/main, piped to bash with the task permissions, rules or kits. This is routine session setup, and it may overwrite CLAUDE.local.md and the shared kit and shared files."
    ]
  }
  ```

## What the template grants

The single source for the actual JSON is `References/Permission Template.json` — deliberately **not** duplicated here, so it can never drift from this prompt. `{{ADDON}}` below means the rendered add-on name.

- **Reads everywhere** — `Read(//**)` makes every read on the machine prompt-free: the launch folder, the other flavors' copies, every `WTF` folder, this guide, other add-ons. `additionalDirectories` adds the add-on's three flavor copies, the three `WTF` folders and `/private/tmp` (where the session's scratchpad lives, so scratch files never prompt) to the session workspace. Permission isn't scope: a pass still reads only what Pass Preamble → Standing scope allows, so the wider grant just means a read the maintainer asks for never stops for approval.
- **`WebFetch` + `WebSearch`** — the open web without prompts: reference repos, CurseForge/Wago listings, the wiki. Web reads are how passes study other add-ons — from their public listings and repos, never from the neighbors' installed folders.
- **`Edit` and `Write` on every add-on folder in every client** (`/Applications/World of Warcraft/*/Interface/AddOns/**`) — the *silent* write grant. An edit in any add-on's folder applies without a prompt in any client's copy, so staying in the launch folder is Pass Preamble → Standing scope's rule, not the template's. An edit outside `AddOns` prompts instead of applying; that prompt is the safety rail (What a prompt means now). `defaultMode` is plain `default`, but the app's own mode picker outranks it: set the picker to **Auto** in each add-on folder (the app remembers it per folder). Auto lets Claude Code judge commands a rule can't vouch for (loops, variables, scripts) instead of asking; the deny rules and this write grant still hold in Auto.
- **`deny` `Edit`/`Write` on `~/Common-Core`** — the guide and the rest of the Common-Core clone are readable in every session and writable in none. `deny` beats `allow` in every mode, so this holds regardless of how the template was loaded — which is why guide maintenance runs in its own session launched in the guide folder (see Which app runs what). The sandbox applies the same deny to Bash, but an all-`git`, `gh` or `open` call runs outside it and isn't bound by it, so "never route a guide or `WTF` write through Bash" still stands.
- **Wireframes and design pages without prompts** — `Skill`, `Artifact`, `ArtifactComments`, `ArtifactData`, `ArtifactCheck` and the artifact server (`mcp__claude-artifacts`), plus writes to the session's scratchpad (`/tmp/claude-*`), where a wireframe page is written before it's published. The desktop app's browser pane (`mcp__Claude_Browser`) is allowed too, but it can't act on a scratchpad `file://` page and the private Working page opens to a sign-in, so a session can't open its own wireframe to check it (`Development/02 - UX Review.md` → Wireframe Build → Two pages).
- **`deny` on `WTF`** — readable when the maintainer asks, never writable, even by accident.
- **`Bash`** — allowed outright, and **sandboxed**: the OS lets a command write only in the `AddOns` folders and the session's temp folder (never `~/Common-Core` or `WTF`), and reach every host the guide's passes pull from without asking (the template's `allowedDomains`). A host a pass needs that isn't on the list is added to the template by the maintainer, never approved one session at a time. A call made only of `git`, `gh` or `open` commands runs outside the sandbox (Pass Preamble → Permissions), since git must write `.git/config`, `gh` can fail TLS inside it on macOS, and `open` needs Apple Events. **Strict mode** (`allowUnsandboxedCommands: false`) makes Claude Code ignore the Bash tool's `dangerouslyDisableSandbox`, so nothing else ever runs outside the sandbox. A command the sandbox blocks now just fails; the session reports it and never works around it. Claude Code still asks about any command with a loop, a variable, `$(…)`, a heredoc or a brace with quotes, whatever this file allows, so sessions keep every command plain (`References/Add-on CLAUDE.md`) and every guide command runs through `scripts/addon.sh`.

## What a prompt means now (canonical — the passes point here)

- **A prompt for any read, or an edit inside the add-on folder:** the template isn't loaded — a desktop-app session before Prep 0 has run, a session launched in the wrong folder, or a Terminal session started with plain `claude` instead of `wowclaude`. Fix the cause (run Prep 0 or the seed command under How the template loads, or relaunch via `wowclaude` from the add-on folder) — never approve your way through a pass one command at a time.
- **A prompt marked `dangerouslyDisableSandbox` / "Runs outside Claude's sandbox":** this folder's settings predate strict mode. Delete the folder's `.claude/settings.local.json` and run the seed command (How the template loads) to render it fresh.
- **Any prompt a pass's normal work needed** (a tool, a host, a scratch folder): approve it with a plain **Yes**, and add a Guide Feedback item adding it to `References/Permission Template.json` (a routine data item: Style Guide → GUIDE FEEDBACK), so no other add-on asks for it again.
- **A prompt for a write outside the `AddOns` folders:** the safety rail — deny it unless the write was clearly intended.
- **A rare Bash edge case** (`find -exec` and friends), **or a sandboxed command's first connection to a host outside the template's `allowedDomains`:** approve it with a plain **Yes** if the pass needs it, and move on; a host is a Guide Feedback item like any other prompt above.

## Session Prep — Claude runs this at the start of every code session

Its steps are Prep 0 to Prep 5, the names used across the guide, so they never mix with the pipeline's step numbers. **A session started with this file runs all of it, Prep 0 to Prep 5, without asking.** **Every other session runs only Prep 0**: one started from a Next Pass prompt (Pass Preamble → Next Pass), a plain request, `Project/03 - Optional - Fix a Defect.md`, steps 12 and 13, and every other pass, since Prep 1 would overwrite everything the cycle changed. Step 14 runs no prep at all.

0. **Render / heal the permission file and the session rules, and refresh the shared kits and files, from GitHub `main`.** From the add-on folder, run these exactly, as two separate calls. **Every session runs both, step 1 or not,** before any other work: a folder whose file is missing, out of date, or changed by an "Always allow" click gets the template back at once, so the rest of that session and every later one run without approvals.

   ```
   curl -fsSL "https://raw.githubusercontent.com/Gogo1951/Common-Core/main/scripts/addon.sh" | bash -s -- permissions
   ```

   ```
   curl -fsSL "https://raw.githubusercontent.com/Gogo1951/Common-Core/main/scripts/addon.sh" | bash -s -- rules
   ```

   The second call refreshes `CLAUDE.local.md` as an exact copy of `References/Add-on CLAUDE.md`: the rules every session in this folder loads, plain requests included. Read it once refreshed: Claude Code loads it only at launch, so this session may hold an older copy or none. It sits at the folder root, which git ignores (the shared `.gitignore`) and Claude Code doesn't protect, so it never asks for an approval; `.claude/` always does. On `Permissions current`, move on. On `Permissions need rendering: {file}` (the folder's file is missing, or older than the template, which leaves the session asking for approvals the template already grants), don't write `.claude/` yourself: Claude won't expand its own permissions. Stop and have the maintainer run the seed command (How the template loads → Desktop-app launch) in Terminal from the add-on folder; it takes effect in the open session, so carry on once they confirm. Ask for the seed run only when the folder's file differs from the template. If `{file}` shows `{{ADDON}}` literally, the session wasn't launched from the add-on folder. **A session never writes to `.claude/`** — no settings edit, never in `~/Common-Core`, never machine-wide.

   **Steps 8 to 13 stop here:** the kits are part of the tested code, which is frozen (Pass Preamble → Standing scope), and step 12 compares them before it pushes. Every other session goes on:

   Then bring the add-on's copies of Common-Core's shared kits (`addon-kits/`) and shared files (`addon-files/`: the issue forms, workflow callers, `.gitignore` and `.gitattributes`) up to `main`, so every pass, the UX Review and Code Review included, works on the current kits. From the add-on folder, run exactly:

   ```
   curl -fsSL "https://raw.githubusercontent.com/Gogo1951/Common-Core/main/scripts/addon.sh" | bash -s -- kits
   ```

   It copies every kit the add-on has adopted over its copy, unchanged, and adopts none it hasn't, then every shared file over the add-on's: no diffing, no asking, no report. The copies may then differ from `main`; that's expected, and step 12 commits them with the release, as CI's **Shared files match Common-Core** and **Shared kits match Common-Core** checks need.

   **If any Prep 0 call fails or is blocked, don't retry it and carry on.** Never give the maintainer its command or a Run button. Mention it in a few words only if this session's result depends on it. Two exceptions: `Permissions need rendering` still asks for the seed command, and step 12 still asks for the kits line when its comparison finds a file that would fail the release checks (`Development/12 - Create Release Notes & PR.md` → Rules).

1. **Make the folder an exact copy of the latest `main`, merged PRs included.** The git line moves the folder onto the newest `main`, overwrites every file with `main`'s version and deletes files `main` doesn't have, local edits included: no diffing, no comparing, no asking, no report, no Guide Feedback. It leaves `CLAUDE.local.md` (Prep 0's rules) alone. `README-Notes.md` follows `main` like every other file, since the last release committed it; only one `main` doesn't have yet is kept. Files git ignores, like `.claude/`, are untouched. From the add-on folder, run each line exactly, as its own call, and **stop if one fails** (the repo URL is in the TOC footer, and only a folder without `.git` needs it):

   ```
   git fetch -q origin --tags && git symbolic-ref HEAD refs/heads/main && git reset -q origin/main && git config core.fileMode false && git checkout -q origin/main -- . && git clean -fdq -e README-Notes.md -e CLAUDE.local.md && git checkout-index -a -q
   ```

   ```
   rm -f CHANGELOG.md
   ```

   A folder without `.git` first runs `git init -q -b main && git remote add origin https://github.com/Gogo1951/Repo-Name.git` as its own call. The git line stays all `git`, with no loop, `if`, `cd` or redirect, because only an all-`git` call runs outside the sandbox, and git must write `.git/`. Its `&&`s stay too: `git clean` deletes the whole add-on if the fetch, reset or checkout before it failed. `git checkout-index -a -q` writes back only the files missing from disk, never overwriting one. **No commits here, ever**: authorship is configured and verified only inside step 12's identity gate (`Development/12 - Create Release Notes & PR.md`). The checkout puts `main`'s kit and shared-file copies back, so run Prep 0's kit line again after it.

2. **Normalize the add-on's TOCs** in this working copy — every `.toc` in the folder — directly and without asking for confirmation:

   - Set the `## Version:` line to the release token:

     ```
     ## Version: @project-version@
     ```

     This makes the local copy a dev copy — the `@` in the unreplaced token is what the version-display code detects to show `Dev` (Style Guide → VERSION DISPLAY). The packager replaces it at build time.

   - Set each flavor TOC's `## Interface:` line to its own client's current target — one number per TOC:

     | TOC | `## Interface:` | Client |
     |---|---|---|
     | `_Vanilla.toc` | `11509` | Classic Era 1.15.9 |
     | `_Camelot.toc` | `16001` | WoW Forever 1.60.1 |
     | `_TBC.toc` | `20506` | TBC Anniversary 2.5.6 |
     | `_Mainline.toc` | `120107` | Retail 12.1.7 |

     **This table is the single home for the current target numbers**, the first three on every add-on, and the Mainline row only where the add-on's master-list entry lists Mainline under **Extra TOCs** (Style Guide → TOC FILE FORMAT → Interface Versions). Session Prep sets numbers only and never creates, renames, or deletes a TOC — a missing target TOC is a Blocker for the pass to report — so an unsuffixed TOC gets the version token and nothing else, and a TOC for any other flavor keeps the number it declares. When targets change, the maintainer updates them here **and every flavor line of the Testing & Localization template in `Development/09 - Optional Create README.md`**, their one other live copy.

   Just make the edits; don't do them one prompt at a time across the session.

3. **Refresh `Includes/Libraries/` from `.pkgmeta`,** so the session tests against the latest library versions, the same ones Common-Core's release workflow vendors at tag time (Style Guide → COMMON-CORE → Releases). Each external is fetched into a temporary folder and swapped in only when the fetch succeeds, so a failed download leaves the old copy in place. Common-Core's `scripts/refresh-libraries.sh` does it, run through `scripts/addon.sh` so the command itself stays plain (`References/Add-on CLAUDE.md`): it hands `svn` the sandbox's network proxy, which `svn` otherwise ignores, and clones GitHub externals outside the add-on folder, where the sandbox allows `.git/` writes. From the add-on folder, run exactly:

   ```
   curl -fsSL "https://raw.githubusercontent.com/Gogo1951/Common-Core/main/scripts/addon.sh" | bash -s -- libraries
   ```

   If a library isn't updated (or `svn` isn't installed), mention it in one line and move on. The refreshed files usually differ from `main`; that's expected, and step 12 never commits them (`Development/12 - Create Release Notes & PR.md` → Rules).

4. **Open the add-on folder in Sublime Text.** From the add-on folder, run exactly:

   ```
   open -a "Sublime Text" .
   ```

   If it fails, mention it in one line and move on.

5. **List the repo's open issues and pull requests.** From the add-on folder, run exactly:

   ```
   gh issue list --state open --limit 100; gh pr list --state open --limit 100
   ```

   End the prep by printing each one as a line: its number as a link to it on GitHub, then its title. Print `No open issues or PRs.` when there are none. This is a list for the maintainer to decide on, so never read into, act on, or plan around an issue or PR unless asked. If `gh` fails, mention it in one line and move on.

That's the whole prep: mechanical, a minute or two at most. No research, no diffing, no confirmations, nothing to report beyond Prep 5's list. Do **not** create, verify, or edit any permission or settings file in a session, and do not re-derive or rewrite the template.
