---
name: setup-obsidian
description: "Install and configure Obsidian for a GM vault on this computer, create or clone the vault, and set up cloud sync through a private GitHub repo. Use for first-time setup, a new computer, onboarding another GM, or when vault sync isn't working."
allowed-tools: Bash("${CLAUDE_PLUGIN_ROOT}/scripts/gm.py" where)
---
Two ways to take part. Ask which the GM wants if they haven't said:
- **Local install** (this skill): Obsidian on their computer, works offline, best for heavy editing.
- **Web**: nothing to install. Today that is only the read-only table library, opened from the link the site owner sends. Web editing isn't available yet; say so.

Do the steps in order, skip what's already done, and say what you're about to install before installing it.

## 1. Check the computer
Run `"${CLAUDE_PLUGIN_ROOT}/scripts/gm.py" where`, and check for `git`, `gh` and Obsidian (macOS: `/Applications/Obsidian.app`).

## 2. Install what's missing
- macOS: `brew install --cask obsidian`, `brew install git gh`. Without Homebrew, point to https://obsidian.md/download and https://cli.github.com instead of installing Homebrew unasked.
- Windows: `winget install Obsidian.Obsidian`, `Git.Git`, `GitHub.cli`.
- Linux: Flatpak `md.obsidian.Obsidian`, and git and gh from the package manager.

## 3. Sign in to GitHub
If `gh auth status` fails, ask the GM to run `gh auth login` themselves (in Claude Code: `! gh auth login`), then run `gh auth setup-git`. Never ask for a password or token in chat.

## 4. Get the vault
Keep it out of iCloud, Dropbox, OneDrive and Google Drive folders: two sync systems on one git folder corrupt it.
- **Existing vault:** `gh repo clone <owner>/<repo> <folder>`.
- **New vault:** `"${CLAUDE_PLUGIN_ROOT}/scripts/gm.py" new-vault <folder>`, then commit it. With the GM's OK, run `gh repo create <name> --private --source <folder> --remote origin --push`.
- **Another GM joining:** they get their own vault. Never give them access to someone else's: a GitHub repo can't be shared one folder at a time.

Confirm the repo is private: `gh repo view <owner>/<repo> --json visibility`. Then run `"${CLAUDE_PLUGIN_ROOT}/scripts/gm.py" use <folder>` so the skills work from any folder.

## 5. Configure Obsidian and sync
1. Have the GM close Obsidian, because it can overwrite settings while open.
2. Explain that sync commits and pushes every change about 5 minutes after the last edit, and get their OK. Check `git status` for anything they wouldn't want uploaded.
3. Run `"${CLAUDE_PLUGIN_ROOT}/scripts/gm.py" obsidian --git-sync --vault <folder>`. For no sync, leave out `--git-sync`.
4. Commit and push the changed settings.

## 6. The GM finishes in Obsidian
They choose **Open folder as vault**, pick the folder, then **Trust author and enable plugins**. You can't do this for them.

## 7. Check that it works
Ask them to edit a note and wait about 5 minutes. Then run `git fetch` and `git log origin/main -1` in the vault. Don't call sync working until that commit shows up.

## If two computers edited the same note
Git merges most edits. For a conflict, show the GM both versions and let them choose. Never force-push, reset or discard changes to clear one.
