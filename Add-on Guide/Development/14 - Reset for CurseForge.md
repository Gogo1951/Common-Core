# Reset for CurseForge

**Read `References/Pass Preamble.md` first; it governs everything below.** Pass Name: `the Reset for CurseForge`. Write scope: **nothing itself**. It gives one command, which the maintainer runs.

Run once step 13 is done and the release is live on CurseForge. The cycle left git and Claude files in every installed copy of the add-on, so the CurseForge app marks it **Working Copy** and never updates it. This step strips them, so CurseForge overwrites the folder with the same release every player has, and the maintainer sees the same bugs they do. The next cycle's step 1 builds the folder back up from scratch.

## Workflow

0. **No Session Prep, not even Prep 0**: it would put back the files this step removes.
1. **Check the folder first:** run `git status -sb` in the launch folder. If it shows uncommitted changes outside `Includes/Libraries/` (step 1 refreshes those and step 12 never commits them) or a branch ahead of its remote, say so in one line above the command so the maintainer can save them first.
2. **Give the command** below in a fenced block tagged `bash`, so the app shows a Run button, with one line above it: it removes every hidden file and folder (`.git`, `.github`, `.claude` and the rest) and `CLAUDE.local.md` from the top of this add-on's folder in every installed client it has a TOC for, and touches nothing else. Fill in the launch folder's client folder for `{Client}` and the add-on's folder for `{Folder}`. **Claude never runs it.**

   ```bash
   src="/Applications/World of Warcraft/{Client}/Interface/AddOns/{Folder}"; for t in "$src"/{Folder}_*.toc; do case "${t##*_}" in Vanilla.toc) c=_classic_era_;; TBC.toc) c=_anniversary_;; Camelot.toc) c=_forever_;; Mists.toc) c=_classic_;; Mainline.toc) c=_retail_;; *) continue;; esac; d="/Applications/World of Warcraft/$c/Interface/AddOns/{Folder}"; [ -d "$d" ] && find "$d" -mindepth 1 -maxdepth 1 \( -name ".*" -o -name CLAUDE.local.md \) -exec rm -rf {} + && echo "Reset $c"; done
   ```

3. **Then one line:** in the CurseForge app, update the add-on in each client; if it offers no update, use Reinstall from the add-on's menu.

No report and no next pass, only the Guide Feedback box (Pass Preamble → Guide Feedback): step 14 ends the cycle.
