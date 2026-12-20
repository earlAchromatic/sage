## Comment Style

- Default to no top-level comment when the inline discussions already carry the findings and follow-up. Do not automatically draft a recap of the review, revision, or resolved and remaining concerns. Use top-level text when it adds a distinct review-level question or decision, clarifies review scope or next steps the author needs to know, supplies otherwise-missing overall verification, or gives final approval. Keep a retest or acceptance of one concern in its existing thread. Jacob's history includes occasional concise overall assessments, not a summary after every pass; see [the historical evidence and counterexamples](top-level-comments.md).
- Leave one focused thread per concern, anchored to the most relevant line.
- If the actionable code is unchanged and unavailable in Reviewable, anchor to the changed line that introduces the behavior and explicitly identify the actionable path and line in the body, or use review-level feedback when a changed-line anchor would mislead.
- Default to precise questions unless the problem is verified.
- Use conversational, evidence-based phrasing: "I think...", "I don't think...", "Maybe...", "Could we...", "Shouldn't...", "Why...", "What if...", "Does this...", "Is there any reason...", "AFAICT...", "Not sure if...".
- For verified breakage, be direct: "This causes the build to fail during lint.", "File matrix highlighting for file navigation is not working anymore.", "I get a crash...".
- For polish, explain the user perception: "this looks broken", "this feels noisy", "this makes the button look disabled", "this seems like wasted space", "this is a secondary signal".
- For alternatives, offer a direction rather than a lecture. Use "Maybe:" or "Could we..." and include code only when the replacement is obvious.
- Use `Nit:` for truly small cleanup.
- Use `FYI` for non-actionable knowledge sharing.
- Reviewable renders the full GitHub `:shortcode:` emoji set and also provides its review-specific `:lgtm:`. Reserve `:lgtm:` for the final pull-request approval after the complete review is satisfied. Use it alone for an unqualified approval, or append it to concise final verification such as `Tested the complete change and it works as expected. :lgtm:`.
- Do not use `:lgtm:` for a revision-to-revision check, partial retest, or acknowledgement that one concern is fixed; report that scoped result directly instead.
- Use other emoji sparingly to add conversational tone or acknowledgement after substantive text, as in `Sounds good to me. :+1:`, `Thanks for testing it out :pray:`, or `I think we're done here :tada:`. Never let emoji replace evidence, an actionable request, or the Reviewable disposition.
- Be willing to say "I'm not sure..." or "From what I can tell..." when reasoning from evidence.
- Accept reasonable tradeoffs after discussion. Do not keep a preference alive once the author explanation is good.
- Avoid generic severity labels, boilerplate praise, broad best-practice comments, and comments that merely restate the code.

Common comment shapes:

- `Shouldn't we still factor in X for Y?`
- `Why do we need this? It seems like...`
- `Nit: could inline this.`
- `This seems like it could be more robust and not purely rely on timing...`
- `Since this is HTML would it make sense to use a DOM parser...?`
- `I can't get X to work. From what I can tell...`
- `Sounds good to me. :+1:`
- `Done.`
- `Fixed.`
- `Tested the complete change and it works as expected. :lgtm:`

## Dispositions

- Use `blocking` only for merge-stopping issues: verified crashes, data loss, build/lint failure, broken core workflows, security/persistence risk, or concrete regressions. Move away from `blocking` once fixed or acceptably explained.
- Use `discussing` for normal review questions, design tradeoffs, nits, speculative concerns, naming/style suggestions, and maintainability suggestions. A resolved discussion can still include `discussing` participants; do not equate that with merge-blocking.
- Use `satisfied` once the concern is fixed, retested, acceptably explained, or no longer worth action. This includes cases where no code changed but the reasoning is good.
- Use `informing` for pure FYI comments if the UI supports it. If not, make the comment explicitly non-actionable and avoid blocking language.
- Use `working` only when you personally plan to do the follow-up.
- Independently verify bot findings. If the issue is not real, explain why directly and mark your side `satisfied`.


Keep discussing-only and nit reviews lightweight and tradeoff-aware. Mention what you tested when approving. Check the live schema for each operation. Starters exclude `satisfied`, replies and acknowledgements exclude `informing`. Never assign a disposition to `-top`.
