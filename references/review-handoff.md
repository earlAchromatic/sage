# Review Handoff

Use this guide alone for formatting. Skip both archived cases when preparing a handoff. For initial reviews, revised findings and approval checkpoints, even read-only, verify `review_discussions_list(query="+draft")`, every returned resource and unfiltered `review_files_list()` on the same PR. If incomplete, say so. Never infer zero drafts from review_state or +needs:me or seek approval without the audit.

Keep the full story, exact drafts, actions, verification, limits and approval gate private for Jacob. Decide separately whether any [top-level text](feedback.md) belongs on Reviewable.

## Shape the Narrative

Lead with the outcome and current write state. Then tell one causal story in the order the code or user workflow operates:

1. State the intent or user problem.
2. Explain the root cause or old behavior.
3. Walk through the implementation mechanism and its downstream effect.
4. Immediately after any affected mechanism, insert the finding, evidence, disposition, human-readable location, and exact proposed comment.
5. Continue the story after the comment instead of restarting it in a separate findings inventory.

For coupled reviews, name each PR and its relationship, then group by repository or subsystem in dependency order. On re-review, explain each file from its direct mark (otherwise the target base) to the target head. Place replies beside the changed behavior.

Make the distinction between analysis and publication unmistakable:

- Use `Finding — <disposition>: <short title>` for the reviewer explanation.
- Use `Proposed new thread`, `Proposed reply to <descriptive discussion title>`, or `Proposed top-level comment` before the exact text.
- No existing discussions means **new threads only**. Reply only to a matching thread, linking its title to its URL when available (otherwise title alone). Give each concern once, with disposition and location. For a changed line require path, revision and exact line number. Apply [anchor exceptions](feedback.md) only when needed.
- Put exact Reviewable text in a blockquote and do not paraphrase it elsewhere.
- State whether the text is chat-only, drafted, or published.

This is the publication snapshot. Never repeat bodies or dump raw payloads. Close with just the decision details.

- Personally performed verification and honest limitations.
- List each pending or proposed mark as `path — rN`. Omit internal file and discussion keys unless explicitly requested.
- Acknowledgements, dismissals, and disposition-only changes, by affected discussion and changed disposition, with explicit `none` for empty categories.
- The exact top-level comment or LGTM, if proposed; otherwise state `Top-level comment: none`. Do not attach a disposition to the top-level comment or `-top` discussion; other discussions still require one.
- The consequence of publishing: what would remain blocking or discussing and whether an approval plus marks would make the review merge-enabling.
- Draft and publication state, followed by a request to approve, edit, or reject when required.

Skip narrative headings that add no information, while still stating empty publication categories explicitly. A clean review should be shorter than a review with findings.

Match the finding, action and publishing consequence. A blocker prevents approval.

**Finding — blocking: hidden discussions stay at line zero.** Reveal expands the target but leaves the group under its original parent.

Proposed new thread — blocking — `viewer.js`, r2, line 94 (chat-only)

> I reproduced this after revealing a late discussion. Could we reattach the group when its target appears?
