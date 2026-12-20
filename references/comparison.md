## Reviewable and Git

- Let Reviewable choose the target revision, files needing review, and each file's left and right comparison commits. Do not default to `origin/master...HEAD`, a locally inferred merge base, GitHub's current head, or a working-tree diff.
- Use the latest Reviewable revision as the right bound. Use the file's last direct review-mark commit as the left bound, or the target revision's base commit when no mark exists.
- Fetch missing comparison commits, then use local Git to inspect every normal file between its Reviewable-provided bounds.
- Detect renames across the unrestricted comparison before filtering paths. For a rename, retain both old and new paths in the file diff.
- Read virtual files, including `-- commits`, at exact Reviewable revisions and diff their returned content locally.
- Treat discussion lines as coordinates in the recorded file path at the recorded commit. Inspect them with `git show commit:path`; use checkout line numbers only when the checkout is clean and `HEAD` equals that commit.
- Inspect existing discussions before drafting feedback. Prefer replying with new evidence over creating a duplicate thread.

Run `git diff --find-renames --name-status --diff-filter=R LEFT RIGHT` once per distinct pair before filtering paths. If one file was marked at C and another is unmarked, scan both C→head and base→head. Read renamed file history once. For unmarked virtual files compare against empty content. Link returned discussion URLs. For a single-thread check, stay in that thread. No unrelated marks, recap or PR approval.
