## Example: Coupled Pull Requests

```markdown
## Checkpoint: two blockers and one discussion; nothing written

This review covers client #2003, server #1025, and docs #1322 as one companion change.

The feature keeps self-review as an ordinary file mark owned by the author identity. Client, server, and documentation changes then decide how that mark is displayed and whether it counts toward completion.

### Client: choosing the author's diff and controls

The client separates personal author marks from aggregate reviewer marks. Automatic diffing should therefore start after the author's own mark, or at the latest provisional revision when the author has never marked the file.

An empty mounted marks model is still truthy, so a first-time author enters the previously-reviewed branch and sees the whole pull request.

**Finding — blocking: first-time authors get the wrong Automatic range.**

Proposed reply to [**First-time Automatic diff**](https://reviewable.io/reviews/Reviewable/reviewable-client/2003#gh-3701995517) — `src/model/reviews/files/reviews.$reviewKey.files.$fileKey.diff.js`, r8, line 324:

> This is still reproducible with an empty mounted marks model: there are no author marks, but the model unwraps to a truthy `{}`, so Automatic returns the full base-to-latest range instead of provisional changes. Could we wait for review state and test whether the marks collection is nonempty before taking the previously-reviewed branch?

The same component maps review levels into button states. During sign-in or reconnect the level can remain unknown, but the new getter immediately dereferences the missing state.

**Finding — blocking: review controls can throw while state loads.**

Proposed new thread — `src/view/reviews/files/toggle-review-mark-button.vue`, r8, line 41:

> `reviewLevel` can remain `undefined` while user state and review marks settle. This lookup then returns no button state, but the component immediately reads its style fields. Could we preserve the unknown state or map it to the disabled state so sign-in and reconnect transitions cannot make every file control throw?

### Server: deciding whether a mark counts

The server annotates author identities and excludes their marks from default independent-review totals while leaving custom completion conditions free to include them. That model is sound for current users and author agents.

I found no server-specific defect. The release must still put the server change before policies that depend on its author annotation.

### Documentation: showing the same semantics

The docs reproduce the self-review pupil with separate markup. Its pupil is absolutely positioned, but the advertised wrapper is not positioned, so the dot can use an unrelated ancestor as its containing block.

**Finding — discussing: the documented pupil lacks an anchor.**

Proposed reply to [**Anchor the self-review pupil**](https://reviewable.io/reviews/Reviewable/Reviewable/1322#gh-3701367867) — `docs/.vitepress/theme/custom.css`, r10, line 285:

> The pupil is still absolutely positioned while the wrapper used in the example has no positioning rule. Since the positioned icon is a sibling, it cannot establish the pupil's containing block. Could we add `position: relative` to the wrapper or move the pupil inside the positioned element?

### Verification and proposed publication

- Client focused tests: 38/38 passed; full tests: 111/111 passed.
- Server focused tests: 18/18 passed.
- Documentation build and example parsing passed.
- Proposed review marks: client r8 — `-- commits`, `src/model/reviews/files/reviews.$reviewKey.files.$fileKey.diff.js`, and `src/view/reviews/files/toggle-review-mark-button.vue`; server r5 — `-- commits` and `src/coherence.ts`; docs r10 — `-- commits` and `docs/.vitepress/theme/custom.css`.
- Acknowledgements, dismissals, and disposition-only changes: none.
- Top-level comment: none.
- No LGTM while the two blocking findings remain.
- Publishing this would leave the two client threads blocking, so it would not approve or complete the coupled review.

Nothing has been added to Reviewable and no publication is queued. Please approve, edit, or reject the three comments and proposed marks above.
```
