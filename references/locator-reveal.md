## Example: Single Pull Request With a Finding

```markdown
## Checkpoint: one blocker; nothing written

This PR fixes discussions that arrive after their diff is already visible. Previously, a late locator could remain uninitialized, so the diff viewer could not reveal its mapped line and mounted the discussion at the file's line-zero fallback.

The change now initializes a visible locator to `0` and a hidden locator to `-1`. The visible path works: the viewer can reveal the mapped region before linking the discussion.

For a hidden locator, though, `updateDiscussions()` still creates the group while its real region is collapsed, so it mounts under line zero. Revealing the locator expands the right region, but the existing group is updated in place and never reparented.

**Finding — blocking: a hidden late discussion stays at line zero after reveal.**

I reproduced this with the actual locator observer and diff-viewer methods: after reveal the mapped region was visible, but the group remained under `right-0` and the real line had no child.

Proposed new thread — `src/model/reviews/discussions/reviews.$reviewKey.discussions.top.locators.$discussionKey.js`, r2, line 94:

> This leaves a late hidden discussion at the line-zero fallback after it is revealed. When the mapped region is collapsed, the initial update mounts the group under line zero; revealing it expands the real region, but the existing group is only updated and never reattached. I reproduced the transition with the actual locator observer and diff-viewer methods. Could we reattach an existing group when its real target appears and cover this reveal path?

The new focused test checks only the initial `-1` getter value, so it does not exercise mounting, reveal, or reparenting. The visible-arrival path and cleanup behavior otherwise look sound.

### Verification and proposed publication

- Focused tests: 2/2 passed; full tests: 151/151 passed.
- ESLint and `git diff --check` passed.
- Browser verification was not completed; the lifecycle reproduction used the exact model and viewer methods.
- Proposed review marks at r2: `-- commits`, `src/model/reviews/discussions/reviews.$reviewKey.discussions.top.locators.$discussionKey.js`, and `tests/locator-visibility.test.js`.
- Acknowledgements, dismissals, and disposition-only changes: none.
- Replies and top-level comment: none.
- Publishing this would leave one blocking thread and would not approve or complete the review.

Reviewable still has zero drafts or marks and no publication is queued. Please approve, edit, or reject this publication snapshot.
```
