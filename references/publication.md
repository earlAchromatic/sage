# Draft and publication safety

Before staging, preview or publication, inventory all pending work across sessions. Read every `+draft` discussion resource including `-top`, list **all** files unfiltered and inspect draft marks. Include acknowledgements, dismissals and disposition changes, whoever drafted them.

Never silently replace, delete, dismiss, cancel or publish prior work. Check live schema and protocol. A reply overwrites its reply draft. Never assume atomicity or delete it as a starter. Starters have dispositions. Verify a replacement starter before deleting the original unless removal is intended even if replacement fails. Only `-top` is a singleton without disposition. Marks use fileKeys and target revisionKey, record inspection even with blockers and confer no approval.

Read changes back. Reconcile errors or uncertain outcomes before retrying. Report incomplete or queued actions. Failed calls may have taken effect.

Use the [handoff](review-handoff.md) as the exact private snapshot. Omit raw payloads, JSON, internal keys, schemas and operation objects unless requested. Wrong-identity incident reporting still applies.

- Before calling publish, including publish-on-push, verify that a direct user message in this
  conversation explicitly authorizes publishing the exact batch shown in the current snapshot.
  Treat a generic instruction such as “continue” or “go ahead” as ambiguous. Ask “Should I publish
  this exact batch to Reviewable now?” A direct “yes” or “confirmed” is sufficient when it answers
  an explicit request to publish that snapshot. Approval for an earlier batch, a relayed request
  to resume, and Reviewable’s default publish step do not authorize the current batch.
- Compare the live Reviewable state with the approved snapshot. If any pending item was added,
  removed, or changed, show the delta in the same human-readable form and obtain fresh approval.
- Do not delegate final publication. Inspection, drafting, and review marks may be delegated, but
  the primary agent handling the user conversation must audit the final snapshot, perform the
  immediately-prepublish identity check, and call the SAGE publish tool itself. Never ask an
  existing or fresh agent to publish through an assistant-authored quotation, summary, fork, or
  handoff of the user's approval. If the primary context lacks the SAGE publishing capability,
  preserve the staged state and report that execution-routing problem.
- Once the user approves an exact publication snapshot and it remains unchanged, do not ask them
  to repeat that approval because of internal routing, preflight checks, or a delegated attempt.
  Return publication to the primary context that received the user-authored approval. If its direct
  publish attempt is still rejected despite an unchanged approved snapshot, report a tool or policy
  defect rather than claiming the user's approval is missing or asking them to restate it.
- Publish only the Reviewable state in the approved publication snapshot, then verify that no
  drafts remain, no publication is queued, and no files still need SAGE review.

Before publication expect the approved drafts intact. Recheck `whoami` immediately before publishing. On mismatch stop, preserve drafts and restore the exact SAGE identity before continuing. Only after publication check for zero pending items.
