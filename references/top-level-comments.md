# Top-Level Comments: Historical Basis

Use this evidence when interpreting or revising the top-level comment rule in [feedback.md](feedback.md). It records a bounded historical style study conducted on September 3, 2026 UTC. It is not a template requiring a posted comment.

## What Changes the Decision

Jacob's current direction is to omit a top-level summary when the inline discussion already does the work, while retaining appropriate review-level discussion. The history supports that default and shows several distinct uses of review-level text:

- Answer an overall question or give a decision about the change's premise.
- Explain review scope, phase, or next steps when the author needs that information.
- Supply missing overall verification or final approval.
- Discuss a concern without a useful file anchor in its own review-level thread.

A completed pass, multiple findings, or a successful retest does not itself require a recap. A retest or acceptance of one concern normally belongs in that concern's thread. Occasional short overall assessments appear in the history, so this is not a ban on summaries or conversational comments.

The private handoff has a different purpose: Jacob needs the complete causal explanation and exact publication snapshot to judge the work. Removing a posted recap must not remove that private account, any draft body/location/disposition, file marks, empty categories, verification, limitations, or the approval gate.

## Identity and Classification

For live examples, count a published body as Jacob's only when its author is exactly `earlAchromatic`, `userKey: github:68669571`, `agent: false`, and `bot: false`. Exclude other reviewers, PR-author responses, agent identities, bots, and unpublished drafts. Discovery excluded Jacob-authored PRs; selected PR metadata was also checked.

GitHub's review author can still be `earlAchromatic` when the exported actor is `earlAchromatic+SAGE` or another agent. The recovered older corpus included `+AGT2`; live client #2042, firetruss #41, command #27, and settings #1 show SAGE activity. Their text is not evidence of Jacob's human style. Client #2024 mixes a human inline comment with SAGE top-level posts, which must be classified separately.

Distinguish three locations:

1. The main `-top` discussion contains top-level comments, including typed approval. It has no comment disposition.
2. A separate discussion without a file location is review-level feedback and still has a discussion disposition.
3. File/line discussions carry anchored concerns, replies, and scoped retests.

A GitHub issue comment or review submission may bundle exported inline threads. Generated review counts, `shipit` status, and those inline exports are not human top-level prose. An empty main top thread does not mean there were no separate review-level discussions.

## Representative Context and Counterexamples

Dates below are publication dates in UTC. Links identify published historical discussions, not drafts.

| Purpose | Historical context | Implication |
| --- | --- | --- |
| No recap needed | [Firetruss #4](https://reviewable.io/reviews/reviewable/firetruss/4#-N7vat7w11Jfe2XTJRxN), July 27, 2022: Jacob questioned generated/source code handling and followed up in that inline thread. Another inline question covered build output. The main top thread is empty. | Substantive review and follow-up can stand on their own. |
| Acceptance stays inline | [Client #1894](https://reviewable.io/reviews/reviewable/reviewable-client/1894#-Osm0TsR1mzBVNVOiv5W), May 16, 2026: a DOM-parser question received the author's tradeoff explanation; Jacob replied `Sounds good to me. 👍` in the same thread. No Jacob main-top comment. | Accepting an explanation does not require a resolution summary. |
| Verification stays inline | [Client #1816](https://reviewable.io/reviews/reviewable/reviewable-client/1816#-OpyLcRA4pN54bk0SVLC), April 14–21, 2026: after reporting settings loss and the author's rewrite, Jacob replied `This seems much cleaner to me. Tested the signout/in and works as expected.` inline. No Jacob main-top comment. | Testing alone does not justify moving or duplicating a result at the top. |
| Overall design decision | [Client #1893](https://reviewable.io/reviews/reviewable/reviewable-client/1893#-top), May 20, 2026: the author asked whether Jacob supported a custom router. Jacob answered `+1 for our own router. I think that's the right call and I am fully onboard.` Separate concern threads carried the implementation detail. | The top comment answers the overall decision, rather than listing findings. |
| Missing overall verification | [Client #1940](https://reviewable.io/reviews/reviewable/reviewable-client/1940#-top), June 17, 2026: Jacob initially posted only an inline question. Later he answered the author's statement that the fix was speculative with `BTW I did have a repro and confirmed this fix is correct.` and `:lgtm:`. | New verification resolves review-level uncertainty. |
| Review phase and next step | [Client #968](https://reviewable.io/reviews/reviewable/reviewable-client/968#-top), January 9–25, 2024: the author requested UX before code review. Jacob identified his first UX pass, later said `I'm still in the thick of it, but here is a wave of comments to get you started. Will continue tomorrow.`, and eventually said `I think we're done here 🎉`. Many intermediate replies and findings remained in their threads. | Useful phase/availability information is different from an automatic revision recap. |
| Review-level question | [Client #966](https://reviewable.io/reviews/reviewable/reviewable-client/966#-top), January 2, 2024: Jacob asked why some old images still loaded, challenging the explanation of the problem. A separate unanchored discussion asked about tracking the workaround. Approval came later. | A question about the overall diagnosis can belong at review level. |
| Separate unanchored concern | [Home #62](https://reviewable.io/reviews/reviewable/home/62#-OtjmKlB2FnSX0aMAIuD), May 28, 2026: Jacob proposed reorganizing the features page around benefits and a prominent feature list. That feedback occupies its own review-level thread; the main top contains later July approvals. [Docs #1253](https://reviewable.io/reviews/reviewable/reviewable/1253#-OZpgMH224q0qXayGo3w), October 2, 2025, similarly clarifies scope and defers an idea in a separate discussion, with no main-top prose. | Do not suppress unanchored substantive discussion or mistake it for a summary. |
| Approval without recap | [Firecrypt #24](https://reviewable.io/reviews/reviewable/firecrypt/24#-top), August 30, 2022: an API question was inline; `:lgtm:` followed later. Client #356, #1726, #1737, and #1743 also have human approvals without narrative recaps. | Final approval is its own communication. It does not require a findings inventory. |
| Counterexample to an absolute ban | [Client #514](https://reviewable.io/reviews/reviewable/reviewable-client/514#-top), January 24, 2023: `Wow, this is quite a bit simpler! Seems to work great across browsers with a couple of minor exceptions.` accompanied detailed Safari/selection concerns. A later author question received LGTM. [Client #345](https://reviewable.io/reviews/reviewable/reviewable-client/345#-top), May 16, 2022, likewise gives a broader build/visual assessment alongside inline thoughts. | Jacob sometimes gives a concise overall assessment. The evidence supports judgment, not a prohibition. |
| Cross-repository scope context | [Firetruss-worker #1](https://reviewable.io/reviews/reviewable/firetruss-worker/1#-top), August 30, 2022: `This one looks good to me. I just left one question. Still working through the others.` accompanies an inline initialization question. | A short assessment can tell the author what remains in a wider review effort; it is not a model for routine recaps. |
| Further negative controls | [Server #929](https://reviewable.io/reviews/reviewable/reviewable-server/929#-top), April–May 2026, has Jacob's architecture questions inline and no Jacob top comment. [Docs #1313](https://reviewable.io/reviews/reviewable/reviewable/1313#-top), July 2026, has an inline wording suggestion and no top comment. Client #1015 has Jacob's UI feedback but only another reviewer's top approval. | Neither architectural detail, a small edit, nor another reviewer's summary makes a Jacob top comment necessary. |

Other observed forms are not interchangeable with summaries. Experiments #11's October 9, 2024 top reply accepts the author's proposed deployment approach while an inline naming question remains. Docs #1185 includes a warm reaction, a separate review-level product question, inline build/SSR feedback, and later LGTM. Riley0000/portfolio-website #12 has a native-GitHub social/context introduction before a single inline finding; it is not representative evidence for mandatory Reviewable summaries. Tribute #17 and client #1908 have recorded review activity without human prose, so an empty comment body must not be relabeled as a summary.

The redundant #2047 recap supplied by Jacob is the motivating process failure, not an additional historical review performed in this study. Its detailed inline follow-up already communicates the concern and reproduction. No #2047 discussion, draft, mark, or code was inspected or changed.

For sampling, limitations and the maintenance decision, read [study coverage](study-coverage.md).
