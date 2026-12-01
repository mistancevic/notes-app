---
name: pr-review
description: Run a quick review checklist on a pull request or a set of changes - summarize the diff, flag files with more than 200 changed lines, and suggest clearer wording for vague commit messages. Use this whenever the user says things like "review this PR", "check what I changed", or "is my commit message clear", or otherwise asks to review a pull request, look over a diff, or check their commits before pushing.
---

# PR review checklist

This skill **reports only and changes nothing**. Do not edit files, stage, commit, amend, rebase, push, or post comments on GitHub. The user decides what to act on, so the output is a report they can read and then choose from.

## 1. Work out what to review

Pick the first that applies:

- **A PR number or link was given** → use `gh pr view <n>` for the title and commits, and `gh pr diff <n>` for the changes.
- **The current branch has commits that `main` doesn't** → compare against main: `git diff --stat main...HEAD`, `git diff --numstat main...HEAD`, and `git log main..HEAD --format='%h %s'`.
- **Otherwise** → review uncommitted work: `git diff --stat HEAD` and `git diff --numstat HEAD`. There are no commits to check in this case. Say so in section 3.

Say in one line which of these you reviewed, so the user knows what the report covers.

## 2. Run the checklist

**Summary.** Read the diff (not just the file list) and describe in 2-4 plain sentences what the change does and why it seems to have been made. Write for someone who hasn't seen the code.

**Large files.** From `--numstat`, add each file's added and removed lines together. Flag every file over **200 changed lines**. Large changes are harder to review and more likely to hide mistakes, so for each flagged file, give the count and a short note: is it a natural candidate for splitting, or is the size expected (for example a generated file or a lock file)?

**Commit messages.** Check each commit subject. Treat a message as vague if it's very short (roughly under 4 words) or generic, for example "stuff", "fix", "wip", "update", "changes", or "misc", or if it doesn't say what changed. For each vague one, suggest a clearer subject based on what that commit's diff actually does (`git show --stat <hash>`). Keep suggestions short (under ~60 characters) and start them with a verb, such as "Add roll-dice skill". Only suggest the new wording. Don't run the command to apply it.

## 3. Report format

Use this structure:

```
Reviewed: <what was compared>

## Summary
<2-4 sentences>

## Large files
<file — N lines changed — note>, or "Nothing to flag."

## Commit messages
<hash "old message" → suggested: "new message">, or "Nothing to flag."
```

Keep it short. If a section has nothing to flag, say so in one line rather than omitting it, so the user can see it was checked.
